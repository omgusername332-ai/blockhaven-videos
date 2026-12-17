"""Static camera sanity check for a story JSON (no rendering).
usage: python3 check_cams.py <story-name>
For every shot it lists each actor's horizontal angle off the camera axis, distance, whether its face is
visible (facing the camera) and flags: TOO_CLOSE (camera inside/at a body), BLOCKS (an actor sits between the
camera and the shot's subject), BACK (subject seen from behind), CUT (subject at the frame edge).
Positions are the authored ones (start, and end for walkers), before the engine's anti-clip nudge."""
import json, math, sys

d = json.load(open(f'stories/{sys.argv[1]}.json'))
ASPECT = 9 / 16


def hfov(fov):
    return math.degrees(math.atan(math.tan(math.radians(fov / 2)) * ASPECT))


def check(cam, actors, label):
    out = []
    for key in ('from', 'to'):
        if key == 'to' and 'to' not in cam: continue
        c = cam[key]; lk = cam['lookTo' if key == 'to' and 'lookTo' in cam else 'look']
        ax = math.atan2(lk[0] - c[0], lk[2] - c[2]); hf = hfov(cam.get('fov', 42))
        # subject = actor nearest the look point
        subj = min(actors, key=lambda a: math.hypot(a['p'][0] - lk[0], a['p'][1] - lk[2])) if actors else None
        if subj and math.hypot(subj['p'][0] - lk[0], subj['p'][1] - lk[2]) > 3.5: subj = None
        for a in actors:
            dx, dz = a['p'][0] - c[0], a['p'][1] - c[2]; dist = math.hypot(dx, dz)
            off = math.degrees((math.atan2(dx, dz) - ax + math.pi) % (2 * math.pi) - math.pi)
            facing = math.cos(a['ry']) * -dz / max(dist, 1e-6) + math.sin(a['ry']) * -dx / max(dist, 1e-6)
            flags = []
            inframe = abs(off) < hf + math.degrees(math.atan(1.1 / max(dist, .1)))
            if dist < 3.2 and inframe: flags.append('TOO_CLOSE')
            if a is subj:
                if facing < -0.2: flags.append('BACK')
                if abs(off) > hf - 2: flags.append('CUT')
            elif subj and inframe:
                sdx, sdz = subj['p'][0] - c[0], subj['p'][1] - c[2]; sd = math.hypot(sdx, sdz)
                if dist < sd - .8:
                    lat = abs(dx * sdz - dz * sdx) / sd
                    if lat < 1.6: flags.append('BLOCKS')
            if flags or a is subj:
                out.append(f"   {key:4} {a['id']:8} off={off:6.1f} (hf {hf:4.1f}) d={dist:5.1f} face={facing:5.2f} {'SUBJ ' if a is subj else ''}{' '.join(flags)}")
    if out: print(label); print('\n'.join(out))


for i, s in enumerate(d['scenes']):
    acts = []
    for a in s.get('actors', []):
        acts.append({'id': a.get('id', a.get('char')), 'p': (a['pos'][0], a['pos'][2]), 'ry': a.get('ry', 0)})
        if a.get('to'): acts.append({'id': a.get('id', a.get('char')) + '>', 'p': (a['to'][0], a['to'][2]), 'ry': a.get('ryEnd', a.get('ry', 0))})
    shots = s.get('shots') or ([{'at': 0, 'cam': s['cam']}] if s.get('cam') else [])
    for sh in shots:
        check(sh['cam'], acts, f"scene {i} shot@{sh['at']}  {s['text'][:50]}")
