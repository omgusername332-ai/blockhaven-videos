# sb.py - compact builder for long (v3) Blockhaven stories.
# A story file in story_src/ builds scenes with these helpers and calls st.save().
import json, os, copy, re
ROOT = os.path.dirname(os.path.abspath(__file__))
FRONT, RIGHT, LEFT, BACK = 0, 1.57, -1.57, 3.14
HALFR, HALFL = 0.75, -0.75


def A(char, x=0, z=0, anim='idle', face=None, ry=0, y=0, to=None, id=None, at=None, talk=None, scale=None, look=None, **kw):
    """An actor. face: expression name or dict. at: [[t, anim, expr], ...] (t in seconds)."""
    a = {'char': char, 'pos': [x, y, z], 'anim': anim}
    if ry: a['ry'] = ry
    if face: a['face'] = {'expr': face} if isinstance(face, str) else face
    if to is not None: a['to'] = [to[0], to[1] if len(to) == 3 else y, to[-1]]
    if id: a['id'] = id
    if at: a['animAt'] = [[t, an, ({'expr': r[0]} if isinstance(r[0], str) else r[0]) if r and r[0] else None] for t, an, *r in at]
    if talk: a['talk'] = talk
    if scale: a['scale'] = scale
    if look: a['look'] = look
    a.update(kw)
    return a


def P(type, x=0, y=0, z=0, **kw):
    p = {'type': type, 'pos': [x, y, z]}
    p.update(kw)
    return p


def I(icon, x, y, z, at=0.1, s=None):
    p = {'type': 'icon', 'icon': icon, 'pos': [x, y, z], 'at': at}
    if s: p['s'] = s
    return p


def CR(n, area, anim='idle', **kw):
    c = {'n': n, 'area': area, 'anim': anim}
    c.update(kw)
    return c


def H(text, val=None, bg='#ff3b6b', at=0, frm=None, to=None, **kw):
    h = {'text': text, 'at': at, 'bg': bg}
    if val is not None: h['val'] = val
    if frm is not None: h['from'] = frm; h['to'] = to
    h.update(kw)
    return h


def CARD(text, at=0, sub=None, dur=1.6, **kw):
    c = {'text': text, 'at': at, 'dur': dur}
    if sub: c['sub'] = sub
    c.update(kw)
    return c


def FX(type, at=0, dur=None, **kw):
    f = {'type': type, 'at': at}
    if dur is not None: f['dur'] = dur
    f.update(kw)
    return f


SHOPS = ['BAKERY', 'ICE CREAM', 'POST OFFICE', 'TOY SHOP', 'PIZZA', 'BOOKS', 'FLOWERS', 'ARCADE', 'CAFE']


def shops(center):
    """Shop name list with `center` in front of x=0 (others at x=+-9, +-18...)."""
    rest = [n for n in SHOPS if n != center]
    return rest[:4] + [center] + rest[4:]


def cam(frm, look, to=None, lookTo=None, fov=42, **kw):
    c = {'from': list(frm), 'look': list(look), 'fov': fov}
    if to: c['to'] = list(to)
    if lookTo: c['lookTo'] = list(lookTo)
    c.update(kw)
    return c


class Story:
    def __init__(self, num, slug, title, mood, genre, yt_title, desc, tags, voice='am_michael', speed=1.16):
        self.num, self.slug, self.title, self.mood, self.genre = num, slug, title, mood, genre
        self.meta = {'t': yt_title, 'd': desc, 'h': tags, 'g': genre}
        self.voice, self.speed = voice, speed
        self.scenes = []
        self.hud = {}  # slot -> badge carried between scenes

    def sc(self, set, text, *actors, o=None, props=(), crowd=None, crowds=None, hud=None, fx=(), cards=(), cam=None, shots=None, **kw):
        # <<voice|line>> = a character line in its own voice (caption shows the line, no markers)
        if '<<' in text:
            parts, pos = [], 0
            for m in re.finditer(r'<<([^|>]+)\|(.+?)>>', text):
                if text[pos:m.start()].strip(): parts.append([None, text[pos:m.start()].strip()])
                parts.append([m.group(1).strip(), m.group(2).strip()]); pos = m.end()
            if text[pos:].strip(): parts.append([None, text[pos:].strip()])
            text = ' '.join(p[1] for p in parts); kw['vparts'] = parts
        extra = [a for a in actors if 'type' in a]
        s = {'set': set, 'text': text, 'actors': [a for a in actors if 'type' not in a]}
        if o: s['setOpts'] = o
        props = list(props) + extra
        if props: s['props'] = props
        if crowd: s['crowd'] = crowd
        if crowds: s['crowds'] = crowds
        if fx: s['fx'] = list(fx)
        if cards: s['cards'] = list(cards)
        if cam: s['cam'] = cam
        if shots: s['shots'] = shots
        s.update(kw)
        items = []
        hud = hud or {}
        for slot, h in self.hud.items():
            if slot in hud: continue
            items.append(h)
        for slot, h in hud.items():
            if h is None:
                self.hud.pop(slot, None); continue
            h = dict(h); h['slot'] = slot
            items.append(h)
            c = dict(h); c['carry'] = True; c['at'] = 0
            if 'from' in c:
                for k in ('text', 'val'):
                    if k in c and isinstance(c[k], str): c[k] = c[k].replace('{n}', str(c['to']))
                c.pop('from'); c.pop('to')
            self.hud[slot] = c
        items += s.pop('extraHud', [])
        if items: s['hud'] = items
        self.scenes.append(s)
        return s

    def save(self):
        name = f'{self.num}-{self.slug}'
        path = os.path.join(ROOT, 'stories', name + '.json')
        st = {'title': self.title, 'mood': self.mood, 'v': getattr(self, 'v', 3), 'voice': self.voice, 'speed': self.speed, 'scenes': self.scenes}
        # keep tts timing if the text did not change
        if os.path.exists(path):
            old = json.load(open(path))
            for a, b in zip(st['scenes'], old.get('scenes', [])):
                if a['text'] == b['text'] and a.get('vparts') == b.get('vparts') and 'vo' in b: a['vo'] = b['vo']; a['dur'] = b['dur']; a['speech'] = b.get('speech', [])
        json.dump(st, open(path, 'w'), indent=1)
        mp = os.path.join(ROOT, 'meta.json')
        m = json.load(open(mp)); m[self.num] = self.meta
        json.dump(m, open(mp, 'w'), indent=1, ensure_ascii=False)
        words = sum(len(s['text'].split()) for s in self.scenes)
        print(name, len(self.scenes), 'scenes', words, 'words ~', round(words / 2.75 + len(self.scenes) * 0.35), 's')
        return name
