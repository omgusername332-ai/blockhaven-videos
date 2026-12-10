import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('026', 'lie-float', 'The Boy Who Floated When He Lied', 'epic', 'Superpower',
    "Every Time He LIED, He Floated Higher… Then He Couldn't Come Down 🎈 #shorts",
    "Leo had a weird power: every lie lifted him one inch off the ground. Then, the day before the talent show, he told one lie too many… and ended up above the clouds. 👀\n\nWhat lie would make YOU float?",
    "#shorts #blockhaven #superpower #animation #animatedstory #storytime #3danimation #truth")

LEO = {'shirt': '#5a7ab8', 'hair': '#1f1a1a', 'hairType': 'spiky', 'skin': '#ffd9b8'}
LEODAD = {'shirt': '#7a6a58', 'sleeve': '#7a6a58', 'pants': '#4a4a5a', 'hair': '#1f1a1a', 'skin': '#ffd2a1'}
def leo(x, z, anim='idle', face='happy', y=0, look=LEO, **kw): return A('kid', x, z, anim, face, y=y, look=look, id='leo', **kw)
def ALT(v, frm=None, to=None, bg='#3a8bff', **kw):
    if frm is not None: return {0: H("ALTITUDE:", "{n} " + v, frm=frm, to=to, bg=bg, **kw)}
    return {0: H("ALTITUDE:", v, bg=bg, **kw)}
def LIES(frm, to, **kw): return {1: H("LIES TOLD:", "{n}", frm=frm, to=to, bg='#d9364a', pos='top2', **kw)}
CLASS = {'furniture': ['board', 'desks', 'clock', 'plant', 'frames'], 'boardText': 'TALENT SHOW FRIDAY!', 'wall': '#fff1c9'}
SKY = lambda h: [P('cloudp', x, h + dy, z, s=s) for x, dy, z, s in [(-8, -3, -4, 1.6), (7, -4, -6, 2), (-3, -6, 3, 1.4), (10, -2, 2, 1.2), (-12, -5, 1, 1.8), (2, -8, -10, 2.4), (14, -7, -12, 2.2)]]

# ---------- ACT 1: the rule ----------
st.sc('street', "Leo had a secret. Every time he told a lie... he floated one inch off the *ground.*",
      leo(0, 0.8, 'idle', 'smug', to=(0, 0.25, 0.8)), o={'shops': shops('BOOKS')}, crowd=CR(8, [-12, 12, -2.6, 2], 'walk', ry=RIGHT, to=[4, 0]),
      hud={**ALT('IN', 0, 1, delay=2.6)}, shots=[{'at': 0, 'cam': cam((0, 4.6, 11), (0, 3.6, 0.8), to=(0, 4.2, 9), fov=42)}, {'at': 0.55, 'cam': cam((0, 1.6, 7), (0, 1, 0.8), to=(0, 1.4, 6), fov=42)}], fx=[FX('sparkle', 0.6, x=.5, y=.82, r=120)])
st.sc('room', "I did my homework, he told his teacher. *Bloop.* Two inches.",
      leo(0, 1, 'talk', 'smile', y=0.5), A('teacher', 3, -0.5, 'idle', 'neutral', ry=-0.7), o=CLASS, hud={**ALT('IN', 1, 2, delay=2), **LIES(0, 1, delay=1)})
st.sc('room', "I love your tuna casserole, Mrs. Rosa. *Bloop.* Three inches.",
      leo(-1, 1, 'talk', 'happy', y=0.75), A('mom', 2, 0.5, 'idle', 'love', ry=-0.6, look={'shirt': '#ffffff', 'hairType': 'bun', 'hair': '#5a3a24'}),
      o={'furniture': ['counter', 'plant', 'frames'], 'counterZ': -3.6, 'wall': '#d8f0ff'}, hud={**ALT('IN', 2, 3, delay=2.4), **LIES(1, 2, delay=1.4)})
st.sc('street', "Nobody ever noticed. He just wore really, really thick *shoes.*",
      leo(0, 0.8, 'walk', 'smug', y=0.75, ry=RIGHT, to=(3, 0.75, 0.8), look={**LEO, 'shoes': '#ff3b3b'}), o={'shops': shops('TOY SHOP')},
      shots=[{'at': 0, 'cam': cam((1.5, 4.6, 11), (1.5, 3.4, 0.8), to=(1.5, 4.2, 9.5), fov=42)}, {'at': 0.5, 'cam': cam((1.4, 1.6, 7), (2, 1.2, 0.8), to=(1.8, 1.4, 6), fov=42)}], hud={**ALT('3 IN'), **LIES(2, 2)})

# ---------- ACT 2: escalation ----------
st.sc('room', "Then came the talent show. Rex bragged that his dad was coming. In a *limo.*",
      A('bully', -1.6, 1, 'laugh', 'smug', ry=0.5), leo(1.8, 1.2, 'idle', 'worried', y=0.25, ry=-0.5), o=CLASS,
      crowd=CR(6, [-6, 6, 3.4, 5.4], 'idle', ry=BACK, exprs=['star']), cards=[CARD('TALENT SHOW: FRIDAY', 0, dur=1.6, color='#ffcd1f')])
st.sc('room', "Leo's dad never came to anything. So Leo heard himself say: My dad's coming too. He's an *astronaut.*",
      leo(0, 1, 'talk', 'smug', y=0.25, to=(0, 3, 1)), A('bully', -3, 1, 'shock', 'shock', ry=0.6), o=CLASS,
      crowd=CR(6, [-6, 6, 3.4, 5.4], 'shock', ry=BACK, exprs=['shock']), hud={**ALT('FT', 0, 3, delay=3.4, count=1.4), **LIES(2, 3, delay=3.2)},
      fx=[FX('zoom', 0.6, 1.2)])
st.sc('room', "The whole class gasped. Leo was floating three feet in the air. He grabbed the desk and laughed. *Magic* *trick!*",
      leo(0, 1, 'scared', 'laughcry', y=3), crowd=CR(8, [-6, 6, 2.6, 5.4], 'shock', lookAt=[0, 1], exprs=['shock', 'star']), o=CLASS,
      hud={**ALT('FT', 3, 4, delay=3.6), **LIES(3, 4, delay=3.4)}, cam=cam((0, 5, 12), (0, 5, 1), to=(0, 5.2, 9.6)))
st.sc('street', "But lies need more lies. He's bringing a moon rock. He's landing in the park. Leo shot up past the *rooftops.*",
      leo(0, 0.8, 'scared', 'scared', y=4, to=(0, 14, 0.8)), o={'shops': shops('ARCADE')}, crowd=CR(18, [-12, 12, -2.6, 4], 'point', lookAt=[0, 0.8], exprs=['shock', 'scared']),
      hud={**ALT('FT', 4, 40, count=3, delay=.6), **LIES(4, 9, count=3, delay=.6)}, fx=[FX('speed', 0, dir='v', rev=True)],
      cam=cam((0, 3, 18), (0, 8, 0.8), to=(0, 6, 15), fov=50), autoShots=False)
st.sc('street', "Higher. And higher. Until Blockhaven looked like a toy town. And the sun began to *set.*",
      leo(0, 0.8, 'fly', 'scared', y=40, to=(0, 52, 0.8)), *SKY(46), o={'time': 'golden', 'toTime': 'sunset', 'fog': [80, 400]},
      hud={**ALT('FT', 40, 900, count=3.5, delay=.2)}, cam=cam((6, 50, 14), (0, 46, 0.8), to=(5, 52, 12), fov=46), autoShots=False)

# ---------- ACT 3: alone above the clouds ----------
st.sc('street', "Above the clouds, it was cold. And quiet. Leo was two miles up. And completely *alone.*",
      leo(0, 0.8, 'sad', 'cry', y=120), *SKY(118), o={'time': 'dusk', 'fog': [100, 420]}, hud={**ALT('2 MILES'), 1: None},
      cam=cam((0, 125.4, 10), (0, 124.4, 0.8), to=(0, 125, 7.6), fov=42), autoShots=False, fx=[FX('snow', 0, n=40), FX('vignette', 0)])
st.sc('street', "Far below, he could see his house. Dad's car wasn't there. It never was. Dad worked *nights.*",
      leo(0, 0.8, 'sad', 'sad', y=120, ry=BACK), o={'time': 'dusk', 'fog': [100, 420]},
      cam=cam((0, 124, 6), (0, 0, -12), to=(0, 123, 5), fov=50), autoShots=False, fx=[FX('ring', 0.55, 1.6, x=.5, y=.78, color='#ffcd1f'), FX('vignette', 0)])
st.sc('street', "He had told so many lies. There was only *one* way down.",
      leo(0, 0.8, 'idle', 'worried', y=120), *SKY(118), o={'time': 'dusk', 'fog': [100, 420]}, cam=cam((0, 125.4, 7.6), (0, 124.6, 0.8), to=(0, 125, 6.2), fov=42), autoShots=False,
      fx=[FX('vignette', 0)])

# ---------- ACT 4: the truth ----------
st.sc('street', "My dad isn't an astronaut, he whispered. He works at the factory. *Bloop.* Leo dropped. A little.",
      leo(0, 0.8, 'idle', 'cry', y=120, to=(0, 100, 0.8)), *SKY(110), o={'time': 'dusk', 'toTime': 'night', 'fog': [100, 420]},
      hud={**ALT('FT', 10560, 8000, count=2, delay=2.8)}, cam=cam((0, 125.4, 12), (0, 124.6, 0.8), to=(0, 105.4, 12), lookTo=(0, 104.6, 0.8), fov=44), autoShots=False)
st.sc('street', "He's never been to one of my shows. And I'm scared he won't come this time either.",
      leo(0, 0.8, 'sad', 'cry', y=80, to=(0, 10, 0.8)), o={'time': 'night', 'shops': shops('PIZZA')}, fx=[FX('speed', 0, dir='v'), FX('hearts', 0.5, on='leo')],
      hud={**ALT('FT', 8000, 0, count=3.6, delay=.2)}, cam=cam((0, 8, 18), (0, 30, 0.8), to=(0, 6, 16), fov=56), autoShots=False)
st.sc('stage', "Leo floated down... down... and landed softly on the stage. Just as the curtain *opened.*",
      leo(0, -5, 'idle', 'shock', y=10, to=(0, 1.2, -5)), o={'banner': 'TALENT SHOW', 'seats': True},
      crowd=CR(20, [-11, 11, 3.2, 11], 'idle', layout='rows', ry=BACK, exprs=['happy']), fx=[FX('sparkle', 0.4, on='leo')],
      hud={**ALT('0 FT', bg='#3ecf6e')}, cam=cam((0, 5, 16), (0, 4, -5), to=(0, 4.6, 12), fov=40), autoShots=False)

# ---------- ACT 5: payoff ----------
st.sc('stage', "He looked out at the crowd. Rex's dad wasn't there. No limo. But in the very back row...",
      leo(0, -5, 'idle', 'worried', y=1.2), o={'banner': 'TALENT SHOW', 'seats': True}, crowd=CR(20, [-11, 11, 3.2, 11], 'idle', layout='rows', ry=BACK),
      cam=cam((0, 6, -3.6), (0, 3, 10), to=(0, 5.8, -2.6), fov=46), autoShots=False, hud={0: None})
st.sc('stage', "A man in a dusty factory uniform. Still wearing his hard hat. *Dad.*",
      A('dad', 3, 11.6, 'wave', 'cry', look={**LEODAD, 'cap': '#ffcd1f', 'capLogo': '#ff8a1a'}, ry=BACK + 0.2, id='dad'), o={'banner': 'TALENT SHOW', 'seats': True},
      cam=cam((3.4, 5.2, 6), (3, 4.6, 11.6), to=(3.2, 5, 7.4), fov=40), autoShots=False, fx=[FX('burst', 0.6, 2, on='dad', dy=4.6)])
st.sc('stage', "I swapped my shift, Dad called out. I wasn't going to miss *this* one.",
      A('dad', 3, 11.6, 'talk', 'joy', look={**LEODAD, 'cap': '#ffcd1f', 'capLogo': '#ff8a1a'}, ry=BACK + 0.2), leo(0, -5, 'idle', 'cry', y=1.2),
      o={'banner': 'TALENT SHOW', 'seats': True}, shots=[{'at': 0, 'cam': cam((3.4, 5.2, 6), (3, 4.6, 11.6), to=(3.2, 5, 7.4), fov=40)}, {'at': .55, 'cam': cam((0, 6, 1), (0, 5.8, -5), to=(0, 6, -0.4), fov=40)}],
      fx=[FX('hearts', 0.55, on='leo')])
st.sc('stage', "That night, Leo did his act with both feet on the ground. And the loudest cheer came from the *back* *row.*",
      leo(0, -5, 'cheer', 'joy', y=1.2), o={'banner': 'TALENT SHOW', 'seats': True}, crowd=CR(22, [-11, 11, 3.2, 11], 'cheer', layout='rows', ry=BACK),
      fx=[FX('confetti', 0), FX('burst', 0.3, on='leo', dy=4)], hud={1: H("LIES TOLD:", "{n}", frm=9, to=0, count=1.8, delay=1, bg='#3ecf6e', pos='top2')},
      cam=cam((0, 5, 16), (0, 4, -5), to=(0, 4.6, 12.5), fov=40))
st.sc('stage', "Turns out, the truth didn't just bring Leo back down. It brought his dad *in.*",
      leo(-1.2, 9, 'idle', 'love', ry=BACK - 0.3), A('dad', 1.2, 9.4, 'idle', 'joy', look={**LEODAD, 'cap': '#ffcd1f', 'capLogo': '#ff8a1a'}, ry=BACK + 0.3),
      o={'banner': 'TALENT SHOW', 'seats': True, 'lightsN': .4}, cam=cam((0, 5, 3), (0, 4.4, 9.2), to=(0, 5, 4.4), fov=40), autoShots=False,
      fx=[FX('hearts', 0.3, x=.5, y=.4, r=220)], hud={0: None, 1: None})

st.save()
