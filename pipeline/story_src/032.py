import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('032', 'trail-signs', 'The Trail That Counted Backwards', 'spooky', 'Scary',
    "Every Trail Sign Said Camp Was FARTHER Away… 🌲😨 #shorts",
    "Four scouts. One trail. The first sign said camp was 1 mile away. The next said 2. Then 5. Their leader kept saying 'almost there'... until the walkie-talkie crackled. 👀\n\nWould you have kept following him?",
    "#shorts #blockhaven #scary #horrorstory #creepy #camping #animation #animatedstory")

RANGER = {'shirt': '#5a7a3a', 'sleeve': '#5a7a3a', 'pants': '#6a5a3a', 'hair': '#5a3a24', 'hairType': 'short', 'cap': '#8a6a3a', 'capLogo': '#ffcd1f'}
def leader(x, z, anim='idle', expr='smile', **kw): return A('dad', x, z, anim, {'expr': expr, 'mustache': '#5a3a24'}, look=RANGER, id='leader', **kw)
def scouts(z=1, anim='walk', face='happy', dx=0, to=None, ry=0, **kw):
    out = []
    for i, (ch, look) in enumerate([('milo', None), ('pia', None), ('kid', None), ('kid', {'shirt': '#22b8a8', 'hair': '#c0392b', 'hairType': 'buns', 'skin': '#f2c094'})]):
        x = -3 + i * 2 + dx
        out.append(A(ch, x, z + (i % 2) * .6, anim, face, look=look, ry=ry, to=(x + to[0], z + (i % 2) * .6 + to[1]) if to else None, **kw))
    return out
def SIGN(text, x=2.6, z=-1.6, **kw): return P('sign', x, 0, z, lines=['CAMP', text], w=1.8, h=1.4, lift=1.8, bg='#6b4a2a', ink='#fff6d6', border='#3a2a1a', frame='#4a3420', **kw)
def DIST(v, bg='#3a6a3a', **kw): return {0: H("CAMP:", v, bg=bg, **kw)}
def SC(n, **kw): return {1: H("SCOUTS:", str(n), bg='#1d1630', pos='top2', **kw)}
FOREST = lambda t='afternoon', **o: {'time': t, **o}

# ---------- ACT 1 ----------
st.sc('forest', "Four scouts. One trail. And one easy rule. Stay with your leader, and you'll reach camp before *dark.*",
      leader(0, 3, 'walk', 'smile', to=(0, 6)), *scouts(-1, 'walk', 'happy', to=(0, 3)), o=FOREST('afternoon'),
      cam=cam((0, 5, 16), (0, 3, 2), to=(0, 4.6, 14)), hud={**DIST('1 MILE'), **SC(4)}, cards=[CARD('SCOUT TRIP', 0, dur=1.4, color='#a6e3a1')])
st.sc('forest', "The first sign said: Camp, one mile. Easy, said their leader, Mr. Pine. Almost *there.*",
      SIGN('1 MILE'), leader(-0.6, 0, 'talk', 'smile', ry=0.4), *scouts(3, 'idle', 'happy'), o=FOREST('afternoon'))
st.sc('forest', "They walked for an hour. And the next sign said: Camp... two *miles.*",
      SIGN('2 MILES'), *scouts(2, 'idle', 'shock'), o=FOREST('golden'), hud=DIST('2 MILES', at=0.55), fx=[FX('zoom', 0.6, 1)],
      cam=cam((4, 3.6, 4), (2.6, 3.4, -1.6), to=(3.6, 3.6, 3), fov=40), cam2=cam((0, 4, 10), (0, 3, 1)))
st.sc('forest', "Must be a typo, Mr. Pine laughed. Keep going. Almost *there.*",
      leader(0, 0.4, 'laugh', 'smile'), o=FOREST('golden'), fx=[FX('bubble', 0.4, on='leader', text='ALMOST THERE!')])
st.sc('forest', "They passed a broken tree with a red mushroom. Then the same broken tree. Same red mushroom. *Again.*",
      P('box', 3, 1.6, -2.4, w=.7, h=3.2, d=.7, color='#5a3a26', rot=[0, 0, 0.5]), *scouts(1.6, 'walk', 'worried', ry=1.57, to=(2, 0)), o=FOREST('golden'),
      fx=[FX('ring', 0.6, 1.2, x=.62, y=.62, color='#ff3b3b')], cards=[CARD('AGAIN.', 0.7, dur=1.4, color='#ff3b3b', band=False)])

# ---------- ACT 2: wrong ----------
st.sc('forest', "Five miles. Then eight. Every sign was *farther* than the last.",
      SIGN('8 MILES'), *scouts(2.4, 'idle', 'scared'), o=FOREST('sunset'), hud=DIST('{n} MILES', frm=5, to=8, count=1.8, delay=.6, bg='#d9364a'),
      fx=[FX('vignette', 0.3)])
st.sc('forest', "Pia noticed something else. Every sign had the *same* scratch on it. They were walking in a circle.",
      A('pia', 1.6, 1, 'point', 'shock', ry=0.4), SIGN('8 MILES', x=3.4), o=FOREST('sunset'),
      cam=cam((4, 3.6, 2), (3.4, 3.2, -1.6), to=(3.8, 3.4, 1.2), fov=38), autoShots=False, fx=[FX('ring', 0.6, 1.2, x=.5, y=.45, color='#ff3b3b')])
st.sc('forest', "The sun went down. Milo looked at Mr. Pine's feet. The moon was behind him. But he had no *shadow.*",
      leader(2, -1, 'idle', 'smile'), *scouts(2.6, 'idle', 'scared', ry=2.6, dx=-5), o=FOREST('dusk', toTime='night'),
      shots=[{'at': 0, 'cam': cam((2, 5, 12), (0, 3, -1), to=(2, 4.6, 10))}, {'at': .55, 'cam': cam((2.4, 5, 3.4), (2, 4.6, -1), to=(2.2, 4.9, 2.4), fov=40)}],
      fx=[FX('vignette', 0)])

# ---------- ACT 3: the walkie ----------
st.sc('forest', "Then the walkie-talkie on Milo's belt *crackled.*",
      A('milo', 0, 1, 'shock', 'shock'), P('phone', 0.7, 2.4, 1.6, screen='#3ecf6e'), o=FOREST('night'), fx=[FX('ring', 0.3, 1.4, x=.62, y=.62, color='#3ecf6e'), FX('vignette', 0)])
st.sc('forest', "Scouts? This is Mr. Pine. Where *are* you? I've been at camp all day. I never *left.*",
      A('milo', 0, 1, 'scared', 'scared'), P('phone', 0.7, 3.2, 1.8, screen='#3ecf6e'), o=FOREST('night'),
      fx=[FX('bubble', 0.15, pos=[0.7, 3.6, 1.8], text="WHERE ARE YOU?\nI NEVER LEFT CAMP.", color='#2a8a4a'), FX('vignette', 0)], cards=[CARD('WHO IS LEADING US?', 0.75, dur=1.8, color='#ff3b3b')])
st.sc('forest', "Slowly, all four scouts turned around. The man in the ranger hat was smiling. Wider. And *wider.*",
      leader(0, -2, 'idle', 'smile', at=[[2.4, 'idle', 'creepy']]), o=FOREST('night'), cam=cam((0, 4.8, 3.6), (0, 4.6, -2), to=(0, 4.8, 2.2), fov=38),
      autoShots=False, fx=[FX('vignette', 0), FX('flash', 0.6, 0.2, color='#ff0030')])
st.sc('forest', "Almost there, it whispered. *RUN!* Pia screamed.",
      *scouts(1, 'run', 'scared', to=(0, 12), ry=0), o=FOREST('night'), fx=[FX('speed', 0.35), FX('glitch', 0.3, 0.4), FX('vignette', 0)],
      cam=cam((0, 4, 16), (0, 3, 4), to=(0, 3.6, 18)), autoShots=False, hud={0: None})

# ---------- ACT 4: escape ----------
st.sc('forest', "They ran through the dark. Branches grabbing at their sleeves. Behind them, footsteps. *Calm.* *Slow.* *Following.*",
      *scouts(4, 'run', 'scared', to=(0, 8), ry=0), leader(0, -6, 'walk', 'creepy', to=(0, -2)), o=FOREST('night', path=True),
      fx=[FX('speed', 0, dir='v', n=30), FX('vignette', 0)], cam=cam((0, 5, 18), (0, 3, 0), to=(0, 4.6, 16)), autoShots=False)
st.sc('forest', "Then, a light. A campfire. The *real* Mr. Pine, waving his flashlight.",
      A('dad', 0, -2, 'wave', 'shock', look=RANGER, id='real'), P('glow', 1.6, 0.6, -1, r=.5, color='#ff9a3a', i=30), P('glow', -0.6, 3, -1.4, r=.2, color='#fff6c8', i=10),
      o=FOREST('night'), fx=[FX('burst', 0.3, 1.6, on='real', dy=3)])
st.sc('forest', "He counted them. One. Two. Three. Four. *Everyone's* here. Then he frowned. And counted again.",
      A('dad', 0, -2, 'point', 'worried', look=RANGER), *scouts(1.6, 'idle', 'cry'), P('glow', 3, 0.6, -1, r=.5, color='#ff9a3a', i=30),
      o=FOREST('night'), hud={1: H("SCOUTS:", "{n}", frm=1, to=4, count=2.4, delay=1.6, bg='#1d1630', pos='top2')})

# ---------- ACT 5: twist ----------
st.sc('forest', "Five, he said. Who's the *fifth* scout?",
      *scouts(1.6, 'idle', 'scared'), A('kid', 5.4, 3.6, 'idle', 'smile', look={'shirt': '#5a7a3a', 'hair': '#5a3a24'}, ry=-0.5, id='fifth'),
      o=FOREST('night'), hud={1: H("SCOUTS:", "5", bg='#d9364a', pos='top2')}, fx=[FX('zoom', 0.3, 1.2), FX('vignette', 0)])
st.sc('forest', "At the edge of the firelight stood a kid in a tiny ranger hat. Smiling. Wider. And wider. *Almost* *there.*",
      A('kid', 0, 0, 'idle', 'smile', look={'shirt': '#5a7a3a', 'hair': '#5a3a24', 'cap': '#8a6a3a', 'capLogo': '#ffcd1f'}, at=[[2.8, 'idle', 'creepy']]), o=FOREST('night'),
      cam=cam((0, 4.6, 5), (0, 4.4, 0), to=(0, 4.6, 3.6), fov=38), autoShots=False, fx=[FX('vignette', 0), FX('glitch', 0.75, 0.5)],
      cards=[CARD('DO NOT FOLLOW', 0.8, sub='THE SIGNS', dur=1.6, color='#ff3b3b')])
st.sc('forest', "Mr. Pine grabbed the scouts and ran for the van. Behind them, the campfire went out. And every sign on the trail flipped. Camp: zero miles. You're already *here.*",
      SIGN('0 MILES', x=0, z=-1), o=FOREST('night'), cam=cam((0, 3.6, 5), (0, 3.4, -1), to=(0, 3.6, 3.6), fov=40), autoShots=False,
      hud=DIST('0 MILES', bg='#d9364a', at=0.6), fx=[FX('vignette', 0), FX('glitch', 0.6, 0.5), FX('fade', 0.88, 0.5, out=True)])

st.save()
