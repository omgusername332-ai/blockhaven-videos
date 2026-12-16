# usage: python3 rbx/anim.py   -> rbx/assets/anims.json
# Downloads Roblox's own default R6 animations (KeyframeSequence assets made by Roblox) and bakes them at 30 fps
# into the engine's rig: for each joint a quaternion + pivot position, in engine space (character faces +Z).
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rbxm
from fetch import get, A

ANIMS = {  # Roblox default R6 "Animate" script ids
    'idle': 180435571, 'idle2': 180435792, 'walk': 180426354, 'jump': 125750702, 'fall': 180436148,
    'climb': 180436334, 'sit': 178130996, 'wave': 128777973, 'point': 128853357, 'cheer': 129423030,
    'laugh': 129423131, 'dance': 182435998, 'dance2': 182436842, 'dance3': 182436935,
}


def cf(t):  # Roblox CFrame tuple -> 4x4
    m = np.eye(4); m[:3, 3] = t[:3]; m[:3, :3] = np.array(t[3:12]).reshape(3, 3); return m


def C(x, y, z, *r): return cf((x, y, z) + r)


RY = (0, 0, 1, 0, 1, 0, -1, 0, 0); LY = (0, 0, -1, 0, 1, 0, 1, 0, 0); RT = (-1, 0, 0, 0, 0, 1, 0, 1, 0)
JOINTS = {  # pose name: (C0, C1) on Torso
    'Head': (C(0, 1, 0, *RT), C(0, -.5, 0, *RT)),
    'Right Arm': (C(1, .5, 0, *RY), C(-.5, .5, 0, *RY)), 'Left Arm': (C(-1, .5, 0, *LY), C(.5, .5, 0, *LY)),
    'Right Leg': (C(1, -1, 0, *RY), C(.5, 1, 0, *RY)), 'Left Leg': (C(-1, -1, 0, *LY), C(-.5, 1, 0, *LY)),
}
ROOT = (C(0, 0, 0, *RT), C(0, 0, 0, *RT))
F = np.diag([-1, 1, -1, 1.0])  # Roblox faces -Z, the engine +Z


def quat(R):
    w = np.sqrt(max(0, 1 + R[0, 0] + R[1, 1] + R[2, 2])) / 2; x = np.sqrt(max(0, 1 + R[0, 0] - R[1, 1] - R[2, 2])) / 2
    y = np.sqrt(max(0, 1 - R[0, 0] + R[1, 1] - R[2, 2])) / 2; z = np.sqrt(max(0, 1 - R[0, 0] - R[1, 1] + R[2, 2])) / 2
    x = np.copysign(x, R[2, 1] - R[1, 2]); y = np.copysign(y, R[0, 2] - R[2, 0]); z = np.copysign(z, R[1, 0] - R[0, 1])
    q = np.array([x, y, z, w]); return q / np.linalg.norm(q)


def mat(q):
    x, y, z, w = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def slerp(a, b, t):
    d = a @ b
    if d < 0: b, d = -b, -d
    if d > .9995: q = a + t * (b - a); return q / np.linalg.norm(q)
    th = np.arccos(d); return (np.sin((1 - t) * th) * a + np.sin(t * th) * b) / np.sin(th)


def ease(style, direction, t):
    s = str(style)
    if s in ('Constant', '1'): return 0.0
    if s in ('Cubic', '2'):
        d = str(direction)
        if d in ('In', '0'): return t ** 3
        if d in ('Out', '1'): return 1 - (1 - t) ** 3
        return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2
    return t


def bake(aid):
    I = rbxm.read_model(get(aid))
    seq = [v for v in I.values() if v['class'] == 'KeyframeSequence'][0]
    loop = bool(seq['props'].get('Loop', True))
    kfs = sorted([I[c] for c in seq['children'] if I[c]['class'] == 'Keyframe'], key=lambda k: k['props'].get('Time', 0))
    tracks = {}  # name -> [(time, 4x4 transform, style, dir)]
    def walk(n, t):
        for c in n['children']:
            p = I[c]
            if p['class'] != 'Pose': continue
            nm = p['props'].get('Name')
            if nm != 'HumanoidRootPart':
                tracks.setdefault(nm, []).append((t, cf(p['props'].get('CFrame', (0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1))), p['props'].get('EasingStyle', 0), p['props'].get('EasingDirection', 0)))
            walk(p, t)
    for k in kfs: walk(k, k['props'].get('Time', 0))
    length = max(k['props'].get('Time', 0) for k in kfs) or 1 / 30

    def sample(nm, t):
        tr = tracks.get(nm)
        if not tr: return np.eye(4)
        if t <= tr[0][0]: return tr[0][1]
        if t >= tr[-1][0]: return tr[-1][1]
        for i in range(len(tr) - 1):
            if tr[i][0] <= t <= tr[i + 1][0]:
                a, b = tr[i], tr[i + 1]; u = (t - a[0]) / max(1e-6, b[0] - a[0]); u = ease(a[2], a[3], u)
                m = np.eye(4); m[:3, :3] = mat(slerp(quat(a[1][:3, :3]), quat(b[1][:3, :3]), u)); m[:3, 3] = a[1][:3, 3] * (1 - u) + b[1][:3, 3] * u
                return m
        return tr[-1][1]

    inv = np.linalg.inv
    frames = []; n = max(1, int(round(length * 30)))
    for f in range(n + (0 if loop else 1)):
        t = f / 30
        torso = ROOT[0] @ sample('Torso', t) @ inv(ROOT[1])  # torso relative to root (root = torso rest centre)
        out = {}
        Rt = F @ torso @ F
        # body group: holds torso centre at (0,3,0); body = T(0,3,0)*Rt*T(0,-3,0)
        out['body'] = (quat(Rt[:3, :3]), (Rt[:3, 3] + np.array([0, 3, 0]) - Rt[:3, :3] @ np.array([0, 3, 0])))
        for nm, key, off, parent in (('Head', 'neck', (0, .5, 0), 'body'), ('Right Arm', 'armR', (0, -.92, 0), 'body'), ('Left Arm', 'armL', (0, -.92, 0), 'body'),
                                      ('Right Leg', 'legR', (0, -1, 0), 'root'), ('Left Leg', 'legL', (0, -1, 0), 'root')):
            c0, c1 = JOINTS[nm]; rel = c0 @ sample(nm, t) @ inv(c1)  # limb relative to torso
            if parent == 'root': rel = torso @ rel
            M = F @ rel @ F; R = M[:3, :3]; c = M[:3, 3] + np.array([0, 3, 0])
            out[key] = (quat(R), c - R @ np.array(off))
        frames.append([[round(float(x), 4) for x in list(q) + list(p)] for q, p in (out[k] for k in ('body', 'neck', 'armR', 'armL', 'legR', 'legL'))])
    return {'len': length, 'loop': loop, 'f': frames}


if __name__ == '__main__':
    res = {}
    for name, aid in ANIMS.items():
        try: res[name] = bake(aid); print(name, len(res[name]['f']), 'frames', round(res[name]['len'], 2), 's', 'loop' if res[name]['loop'] else '')
        except Exception as e: print('skip', name, e)
    json.dump(res, open(os.path.join(A, 'anims.json'), 'w'), separators=(',', ':'))
