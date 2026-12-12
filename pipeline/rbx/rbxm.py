"""Minimal reader for Roblox binary model files (.rbxm) and mesh files (.mesh v1-v5).
Only what the video pipeline needs: instance tree with string / vector3 / cframe properties,
and mesh geometry (positions, normals, uvs, faces) of the highest LOD."""
import struct, io, re, gzip
import lz4.block

try:
    import zstandard
except ImportError:
    zstandard = None


def _chunks(data):
    assert data[:8] == b'<roblox!', 'not a binary rbxm'
    pos = 32
    while pos < len(data):
        name = data[pos:pos + 4]; clen, ulen, _ = struct.unpack('<III', data[pos + 4:pos + 16]); pos += 16
        if clen == 0:
            body = data[pos:pos + ulen]; pos += ulen
        else:
            raw = data[pos:pos + clen]; pos += clen
            if raw[:4] == b'\x28\xb5\x2f\xfd':
                body = zstandard.ZstdDecompressor().decompress(raw, max_output_size=ulen)
            else:
                body = lz4.block.decompress(raw, uncompressed_size=ulen)
        yield name, body
        if name == b'END\x00': break


def _deinterleave(b, n, width):
    return bytes(b[j * n + i] for i in range(n) for j in range(width))


def _rotint(b, n):  # big-endian zigzag ints, interleaved
    d = _deinterleave(b, n, 4); out = []
    for i in range(n):
        v = struct.unpack('>I', d[i * 4:i * 4 + 4])[0]; out.append((v >> 1) ^ -(v & 1))
    return out


def _rotfloat(b, n):
    d = _deinterleave(b, n, 4); out = []
    for i in range(n):
        v = struct.unpack('>I', d[i * 4:i * 4 + 4])[0]; v = ((v >> 1) | ((v & 1) << 31)) & 0xffffffff
        out.append(struct.unpack('>f', struct.pack('>I', v))[0])
    return out


ROT_IDS = {0x02: (1, 0, 0, 0, 1, 0, 0, 0, 1), 0x03: (1, 0, 0, 0, 0, -1, 0, 1, 0), 0x05: (1, 0, 0, 0, -1, 0, 0, 0, -1), 0x06: (1, 0, 0, 0, 0, 1, 0, -1, 0),
           0x07: (0, 1, 0, 1, 0, 0, 0, 0, -1), 0x09: (0, 0, 1, 1, 0, 0, 0, 1, 0), 0x0a: (0, -1, 0, 1, 0, 0, 0, 0, 1), 0x0c: (0, 0, -1, 1, 0, 0, 0, -1, 0),
           0x0d: (0, 1, 0, 0, 0, 1, 1, 0, 0), 0x0e: (0, 0, -1, 0, 1, 0, 1, 0, 0), 0x10: (0, -1, 0, 0, 0, -1, 1, 0, 0), 0x11: (0, 0, 1, 0, -1, 0, 1, 0, 0),
           0x14: (-1, 0, 0, 0, 1, 0, 0, 0, -1), 0x15: (-1, 0, 0, 0, 0, 1, 0, 1, 0), 0x17: (-1, 0, 0, 0, -1, 0, 0, 0, 1), 0x18: (-1, 0, 0, 0, 0, -1, 0, -1, 0),
           0x19: (0, 1, 0, -1, 0, 0, 0, 0, 1), 0x1b: (0, 0, -1, -1, 0, 0, 0, 1, 0), 0x1c: (0, -1, 0, -1, 0, 0, 0, 0, -1), 0x1e: (0, 0, 1, -1, 0, 0, 0, -1, 0),
           0x1f: (0, 1, 0, 0, 0, -1, -1, 0, 0), 0x20: (0, 0, 1, 0, 1, 0, -1, 0, 0), 0x22: (0, -1, 0, 0, 0, 1, -1, 0, 0), 0x23: (0, 0, -1, 0, -1, 0, -1, 0, 0)}


def read_rbxm(data):
    """-> list of instances: {'class','props':{name:value},'parent':idx or -1,'children':[...]}"""
    classes = {}; inst = {}; sstr = []
    for name, b in _chunks(data):
        f = io.BytesIO(b)
        if name == b'INST':
            cid, = struct.unpack('<i', f.read(4)); ln, = struct.unpack('<I', f.read(4)); cname = f.read(ln).decode()
            f.read(1); n, = struct.unpack('<I', f.read(4)); ids = _rotint(f.read(4 * n), n)
            acc = 0; refs = []
            for d in ids: acc += d; refs.append(acc)
            classes[cid] = (cname, refs)
            for r in refs: inst[r] = {'class': cname, 'props': {}, 'parent': -1, 'children': []}
        elif name == b'SSTR':
            f.read(4); n, = struct.unpack('<I', f.read(4))
            for _ in range(n):
                f.read(16); ln, = struct.unpack('<I', f.read(4)); sstr.append(f.read(ln))
        elif name == b'PROP':
            cid, = struct.unpack('<i', f.read(4)); ln, = struct.unpack('<I', f.read(4)); pname = f.read(ln).decode(); t = f.read(1)[0]
            cname, refs = classes[cid]; n = len(refs); rest = f.read(); vals = None
            try:
                if t == 0x01:  # string
                    g = io.BytesIO(rest); vals = []
                    for _ in range(n):
                        l, = struct.unpack('<I', g.read(4)); vals.append(g.read(l))
                    vals = [v.decode('utf-8', 'replace') for v in vals]
                elif t == 0x02: vals = [bool(x) for x in rest[:n]]
                elif t == 0x04: vals = _rotfloat(rest, n)
                elif t == 0x0E:  # Vector3
                    xs = _rotfloat(rest[:4 * n], n); ys = _rotfloat(rest[4 * n:8 * n], n); zs = _rotfloat(rest[8 * n:12 * n], n); vals = list(zip(xs, ys, zs))
                elif t == 0x0C:  # Color3
                    vals = list(zip(_rotfloat(rest[:4 * n], n), _rotfloat(rest[4 * n:8 * n], n), _rotfloat(rest[8 * n:12 * n], n)))
                elif t == 0x1A:  # Color3uint8
                    vals = [(rest[i], rest[n + i], rest[2 * n + i]) for i in range(n)]
                elif t in (0x10, 0x11):  # CFrame / quaternion CFrame
                    g = io.BytesIO(rest); rots = []
                    for _ in range(n):
                        rid = g.read(1)[0]
                        if rid == 0: rots.append(struct.unpack('<9f', g.read(36)))
                        else: rots.append(ROT_IDS.get(rid, (1, 0, 0, 0, 1, 0, 0, 0, 1)))
                    r2 = g.read(12 * n); xs = _rotfloat(r2[:4 * n], n); ys = _rotfloat(r2[4 * n:8 * n], n); zs = _rotfloat(r2[8 * n:], n)
                    vals = [(xs[i], ys[i], zs[i]) + tuple(rots[i]) for i in range(n)]
                elif t == 0x1D:  # SharedString index
                    idx = _rotint(rest[:4 * n], n); vals = [sstr[i] if 0 <= i < len(sstr) else b'' for i in idx]
                elif t == 0x12:  # enum (u32 interleaved big endian)
                    d = _deinterleave(rest[:4 * n], n, 4); vals = [struct.unpack('>I', d[i * 4:i * 4 + 4])[0] for i in range(n)]
                elif t == 0x1F:  # Content (newer files): [count][type enum], then uris, ids...
                    vals = None
                    m = re.findall(rb'(rbxassetid://\d+|https?://www\.roblox\.com/asset/\?id=\d+|rbxasset://[\w/\.\-]+)', rest)
                    if len(m) == n: vals = [x.decode() for x in m]
            except Exception:
                vals = None
            if vals is not None:
                for r, v in zip(refs, vals): inst[r]['props'][pname] = v
        elif name == b'PRNT':
            f.read(1); n, = struct.unpack('<I', f.read(4)); ch = _rotint(f.read(4 * n), n); pa = _rotint(f.read(4 * n), n)
            a = 0; b2 = 0
            for c, p in zip(ch, pa):
                a += c; b2 += p; inst[a]['parent'] = b2 if b2 >= 0 else -1
                if b2 >= 0 and b2 in inst: inst[b2]['children'].append(a)
    return inst


def asset_id(s):
    m = re.search(r'(\d{3,})', s or '')
    return int(m.group(1)) if m else None


# ---------------- mesh ----------------
def read_mesh(data):
    """-> dict(pos=[...], nrm=[...], uv=[...], idx=[...]) for LOD0"""
    if data[:2] == b'\x1f\x8b': data = gzip.decompress(data)
    head = data[:12]
    if head.startswith(b'version 1.0'):
        lines = data.split(b'\n'); scale = .5 if head.startswith(b'version 1.00') else 1.0
        nums = re.findall(rb'\[([^\]]*)\]', lines[2]); pos, nrm, uv, idx = [], [], [], []
        for i in range(0, len(nums) - 2, 3):
            p = [float(x) * scale for x in nums[i].split(b',')]; nn = [float(x) for x in nums[i + 1].split(b',')]; t = [float(x) for x in nums[i + 2].split(b',')]
            pos += p; nrm += nn; uv += [t[0], 1 - t[1]]; idx.append(len(idx))
        return {'pos': pos, 'nrm': nrm, 'uv': uv, 'idx': idx}
    ver = data[:13].decode('latin1')
    nl = data.index(b'\n') + 1; f = io.BytesIO(data[nl:])
    if ver.startswith('version 2') or ver.startswith('version 3') or ver.startswith('version 4') or ver.startswith('version 5'):
        v = int(ver[8])
        if v in (2, 3):
            hs, vs, fs = struct.unpack('<HBB', f.read(4))
            if v == 3: f.seek(0); hs, vs, fs, lodsz = struct.unpack('<HBBH', f.read(6)); nv, nf, nl2 = struct.unpack('<III', f.read(12)); f.seek(hs)
            else: nv, nf = struct.unpack('<II', f.read(8)); nl2 = 0; f.seek(hs)
            nb = 0
        else:
            hs, = struct.unpack('<H', f.read(2)); f.seek(0)
            if v == 4:
                hs, lt, nv, nf, nl2, nb, nbn, nsub, ft, fc = struct.unpack('<HHIIHHIHBB', f.read(24))
            else:
                hs, lt, nv, nf, nl2, nb, nbn, nsub, ft, fc, fsz, fcsz = struct.unpack('<HHIIHHIHBBII', f.read(32))
            f.seek(hs); vs = 40; fs = 12
        pos, nrm, uv = [], [], []
        for _ in range(nv):
            r = f.read(vs); px, py, pz, nx, ny, nz, u, w = struct.unpack('<8f', r[:32]); pos += [px, py, pz]; nrm += [nx, ny, nz]; uv += [u, 1 - w]
        if v >= 4 and nb > 0: f.read(8 * nv)  # skinning
        faces = list(struct.unpack(f'<{nf * 3}I', f.read(nf * 12)))
        if nl2 >= 2:
            lods = struct.unpack(f'<{nl2}I', f.read(4 * nl2)); faces = faces[lods[0] * 3:lods[1] * 3]
        return {'pos': pos, 'nrm': nrm, 'uv': uv, 'idx': faces}
    raise ValueError('unsupported mesh ' + ver)


def read_rbxmx(data):
    """XML model -> same structure as read_rbxm"""
    import xml.etree.ElementTree as ET
    root = ET.fromstring(data.decode('utf-8', 'replace'))
    inst = {}; n = [0]

    def val(el):
        t = el.tag
        if t in ('string', 'Content', 'ContentId', 'BinaryString', 'ProtectedString'):
            u = el.find('url'); return (u.text if u is not None else el.text) or ''
        if t == 'bool': return el.text == 'true'
        if t in ('float', 'double', 'int', 'token'): return float(el.text) if t in ('float', 'double') else int(el.text)
        if t == 'Vector3': return tuple(float(el.find(k).text) for k in ('X', 'Y', 'Z'))
        if t in ('CoordinateFrame', 'CFrame'):
            return tuple(float(el.find(k).text) for k in ('X', 'Y', 'Z', 'R00', 'R01', 'R02', 'R10', 'R11', 'R12', 'R20', 'R21', 'R22'))
        if t == 'Color3uint8':
            c = int(el.text); return ((c >> 16) & 255, (c >> 8) & 255, c & 255)
        if t == 'Color3': return tuple(float(el.find(k).text) for k in ('R', 'G', 'B'))
        return None

    def walk(el, parent):
        idx = n[0]; n[0] += 1
        it = {'class': el.get('class'), 'props': {}, 'parent': parent, 'children': []}; inst[idx] = it
        if parent >= 0: inst[parent]['children'].append(idx)
        pr = el.find('Properties')
        if pr is not None:
            for p in pr:
                v = val(p)
                if v is not None: it['props'][p.get('name')] = v
        for ch in el.findall('Item'): walk(ch, idx)
    for ch in root.findall('Item'): walk(ch, -1)
    return inst


def read_model(data):
    return read_rbxm(data) if data[:8] == b'<roblox!' else read_rbxmx(data)
