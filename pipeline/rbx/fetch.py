# usage: python3 rbx/fetch.py <assetId> [...]  -> rbx/assets/<id>.json (+ png / mesh json)
# Downloads Roblox catalog items (accessories, hair, faces, shirts, pants, t-shirts) and converts them
# for engine.html: accessory -> {kind:'acc', mesh:'m_<id>.json', tex:'t_<id>.png', cf:[...12], scale, offset, attach}
import sys, os, json, time, urllib.request, urllib.error, gzip
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rbxm
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets'); os.makedirs(A, exist_ok=True)


def get(aid):
    u = f'https://assetdelivery.roblox.com/v1/asset/?id={aid}'
    for k in range(4):
        try:
            r = urllib.request.urlopen(urllib.request.Request(u, headers={'Accept-Encoding': 'gzip'}), timeout=30)
            d = r.read()
            if d[:2] == b'\x1f\x8b': d = gzip.decompress(d)
            return d
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503): time.sleep(2 + 3 * k); continue
            raise
    raise RuntimeError('download failed ' + str(aid))


def save_img(iid):
    fn = f't_{iid}.png'; p = os.path.join(A, fn)
    if not os.path.exists(p):
        d = get(iid)
        if d[:4] == b'<rob':  # a Decal/Image wrapper -> follow Texture
            I = rbxm.read_model(d)
            for v in I.values():
                t = v['props'].get('Texture') or v['props'].get('TextureId')
                if t: return save_img(rbxm.asset_id(t))
        open(p, 'wb').write(d)
    return fn


def save_mesh(mid):
    fn = f'm_{mid}.json'; p = os.path.join(A, fn)
    if not os.path.exists(p):
        m = rbxm.read_mesh(get(mid))
        r = lambda a: [round(x, 4) for x in a]
        json.dump({'pos': r(m['pos']), 'nrm': r(m['nrm']), 'uv': r(m['uv']), 'idx': m['idx']}, open(p, 'w'), separators=(',', ':'))
    return fn


def fetch(aid):
    out = os.path.join(A, f'{aid}.json')
    if os.path.exists(out): return json.load(open(out))
    d = get(aid)
    if not d.startswith(b'<roblox'):
        if d[:4] == b'\x89PNG' or d[:3] == b'\xff\xd8\xff':
            open(os.path.join(A, f't_{aid}.png'), 'wb').write(d); res = {'kind': 'img', 'tex': f't_{aid}.png'}
            json.dump(res, open(out, 'w')); return res
        raise ValueError(f'{aid}: unknown format {d[:16]}')
    I = rbxm.read_model(d); res = None
    byc = lambda c: [v for v in I.values() if v['class'] == c]
    if byc('Shirt'): res = {'kind': 'shirt', 'tex': save_img(rbxm.asset_id(byc('Shirt')[0]['props']['ShirtTemplate']))}
    elif byc('Pants'): res = {'kind': 'pants', 'tex': save_img(rbxm.asset_id(byc('Pants')[0]['props']['PantsTemplate']))}
    elif byc('ShirtGraphic'): res = {'kind': 'tshirt', 'tex': save_img(rbxm.asset_id(byc('ShirtGraphic')[0]['props']['Graphic']))}
    elif byc('Accessory') or byc('Hat'):
        acc = (byc('Accessory') or byc('Hat'))[0]; h = [I[c] for c in acc['children'] if I[c]['props'].get('Name') == 'Handle'][0]
        att = [I[c] for c in h['children'] if I[c]['class'] == 'Attachment']
        mesh = [I[c] for c in h['children'] if I[c]['class'] == 'SpecialMesh']
        res = {'kind': 'acc', 'name': acc['props'].get('Name', ''), 'size': h['props'].get('Size') or h['props'].get('size')}
        if h['class'] == 'MeshPart':
            res['mesh'] = save_mesh(rbxm.asset_id(h['props'].get('MeshId') or h['props'].get('MeshID')))
            tid = rbxm.asset_id(h['props'].get('TextureID') or h['props'].get('TextureId') or '')
            if tid: res['tex'] = save_img(tid)
            res['meshPart'] = True; res['initSize'] = h['props'].get('InitialSize'); res['size'] = h['props'].get('Size') or h['props'].get('size')
        elif mesh:
            mp = mesh[0]['props']; res['mesh'] = save_mesh(rbxm.asset_id(mp['MeshId']))
            if rbxm.asset_id(mp.get('TextureId', '')): res['tex'] = save_img(rbxm.asset_id(mp['TextureId']))
            res['scale'] = mp.get('Scale', (1, 1, 1)); res['offset'] = mp.get('Offset', (0, 0, 0))
            if 'VertexColor' in mp: res['vcol'] = mp['VertexColor']
        if att:
            res['attach'] = att[0]['props'].get('Name'); res['cf'] = att[0]['props'].get('CFrame')
        else:
            res['attach'] = 'HatAttachment'; ap = acc['props'].get('AttachmentPoint') or (0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1); res['cf'] = ap; res['legacy'] = True
        if 'Color' in h['props']: res['color'] = h['props']['Color']
    elif byc('Decal'):  # classic face
        res = {'kind': 'face', 'tex': save_img(rbxm.asset_id(byc('Decal')[0]['props']['Texture']))}
    if res is None: raise ValueError(f'{aid}: nothing usable ({sorted(set(v["class"] for v in I.values()))})')
    json.dump(res, open(out, 'w')); return res


if __name__ == '__main__':
    for a in sys.argv[1:]:
        try: print(a, fetch(int(a)))
        except Exception as e: print(a, 'ERROR', e)
        time.sleep(.3)
