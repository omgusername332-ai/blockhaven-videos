import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('021', 'weakest-power', 'The Weakest Power in Blockhaven', 'epic', 'Superpower',
    "She Got the WEAKEST Superpower… Then Saved the Whole Town 🗝️ #shorts",
    "In Blockhaven, every kid gets a superpower at ten. Rex got super speed. Pia got flight. Ivy got… talking to objects. Power level: 1. Then the town's golden key vanished. 👀\n\nWhat would YOUR power be? Comment it!",
    "#shorts #blockhaven #superpower #animation #animatedstory #storytime #3danimation #mystery")

IVY = {'shirt': '#22b8a8', 'hair': '#c0392b', 'hairType': 'buns', 'skin': '#f2c094'}
def ivy(x=0, z=0, anim='idle', face='smile', **kw):
    f = {'expr': face, 'lashes': True}
    return A('kid', x, z, anim, f, id='ivy', look=IVY, **kw)
IVYB = dict(bg='#22b8a8')
PLAZA = {'plaza': [0, -1.5], 'shops': shops('CAFE')}
def SAY(text, at, pos=None, on=None, dur=None, **kw):
    f = {'type': 'bubble', 'text': text, 'at': at}
    if pos: f['pos'] = pos
    if on: f['on'] = on
    if dur: f['dur'] = dur
    f.update(kw); return f

# ---------- ACT 1: the rule ----------
st.sc('street', "In Blockhaven, on your tenth birthday, the old fountain *glows*... and gives you a superpower.",
      A('kid', 0, 1.6, 'idle', 'star', ry=BACK, look={'shirt': '#ff5fa2', 'hair': '#1f1a1a'}),
      o=PLAZA, crowd=CR(18, [-12, 12, 0.5, 5], 'cheer', lookAt=[0, -1.5], exprs=['happy', 'star']),
      props=[P('rays', 0, 4, -1.5, s=14), P('glow', 0, 4, -1.5, r=.9, color='#8ff7ff', i=40)],
      cam=cam((0, 6, 20), (0, 3.5, -1.5), to=(0, 5, 15), fov=40), autoShots=False, fx=[FX('sparkle', 0.2, x=.5, y=.38, r=200)],
      cards=[CARD('POWER DAY', 0.55, dur=1.8, color='#8ff7ff')])
st.sc('street', "Rex got super speed. Power level ninety-two.",
      A('bully', -6, 0.8, 'run', 'evil', ry=RIGHT, to=(6, 0.8)), o=PLAZA, crowd=CR(10, [-12, 12, 2.5, 5], 'shock', lookAt=[0, 0.8], exprs=['shock', 'star']),
      fx=[FX('speed', 0, dir='h')], hud={0: H("REX: SUPER SPEED", "LVL {n}", frm=0, to=92, count=1.6, bg='#ff3b6b')})
st.sc('street', "Pia got flight. Level eighty-eight.",
      A('pia', 0, 0.8, 'fly', 'star', y=0, to=(0, 4, 0.8)), o=PLAZA, crowd=CR(10, [-12, 12, 1.5, 5], 'cheer', lookAt=[0, 0.8], exprs=['star', 'love']),
      fx=[FX('sparkle', 0.3, on='pia', dy=3)], cam=cam((0, 3, 13), (0, 5, 0.8), to=(0, 3.4, 11), fov=44), autoShots=False,
      hud={0: H("PIA: FLIGHT", "LVL {n}", frm=0, to=88, count=1.4, bg='#ff5fa2')})
st.sc('street', "Then it was Ivy's turn. The fountain flickered. Sputtered. And gave her... *talking* *to* *objects.*",
      ivy(0, 1.2, 'idle', 'worried', ry=BACK, at=[[3.6, 'shock', 'shock']]), o=PLAZA,
      props=[P('glow', 0, 4, -1.5, r=.5, color='#8ff7ff', i=10)], cam=cam((0, 5, 12), (0, 3.5, -1), to=(0, 4.6, 9)), fx=[FX('glitch', 0.4, 0.6)])
st.sc('street', "Power level... *one.*",
      ivy(0, 0.8, 'idle', 'shock'), o=PLAZA, fx=[FX('zoom', 0.2, 1)], autoShots=False,
      cam=cam((0, 5, 6), (0, 4.6, 0.8), to=(0, 4.9, 5.2), fov=40), hud={0: H("IVY:", "LVL 1", at=0.15, **IVYB)})
st.sc('street', "The whole town laughed. Even Ivy's *toaster* would've laughed, if it could.",
      A('bully', 0, 0.6, 'laugh', 'laughcry'), o=PLAZA, crowd=CR(20, [-12, 12, -1, 5], 'laugh', lookAt=[0, 0.6], exprs=['laughcry', 'joy']),
      fx=[FX('zoom', 0, 1)])

# ---------- ACT 2: living with it ----------
st.sc('street', "Except it *could.* The next morning, everything started talking.",
      ivy(-1, 0.8, 'walk', 'worried', ry=RIGHT, to=(1.6, 0.8), at=[[1.6, 'shock', 'shock']]), o={'shops': shops('POST OFFICE')},
      props=[P('eyes', -3.6, 1.65, -2.3, s=.8)], fx=[SAY('ANOTHER COUPON?\nI HATE JUNK MAIL.', 0.35, pos=[-3.6, 2, -2.3])],
      cards=[CARD('THE NEXT MORNING', 0, dur=1.3)])
st.sc('street', "The bench gossiped about who sat on it. The lamp post was afraid of dogs.",
      ivy(-5, 0.4, 'laugh', 'laughcry', ry=0.4), o={'shops': shops('BOOKS')},
      props=[P('eyes', -7, 2.2, -2.9, s=.9), P('eyes', -6, 5.6, -1.1, s=.7)],
      fx=[SAY('REX SAT ON ME.\nHE IS HEAVY.', 0.05, pos=[-7, 2.4, -3], dur=2.6), SAY('IS THAT A DOG?!\nHIDE ME!', 0.55, pos=[-6, 5.6, -1.1])],
      cam=cam((-3, 4.2, 9), (-6, 3.2, -2), to=(-3.4, 4, 7.6)), autoShots=False)
st.sc('room', "Her toaster told the *worst* jokes. Ivy heard thirty-seven objects before lunch.",
      ivy(0, 1, 'facepalm', 'neutral'), o={'furniture': ['counter', 'fridge', 'plant', 'frames'], 'counterZ': -3.6, 'counter': '#ffd6a8', 'wall': '#fff1c9'},
      props=[P('box', -2, 3.1, -3.4, w=1.2, h=.8, d=.8, color='#c0c6d0'), P('eyes', -2, 3.3, -2.95, s=.6)],
      fx=[SAY("WHY DID THE BREAD\nGO TO SCHOOL? TO GET TOASTED!", 0.08, pos=[-2, 3.5, -3])],
      hud={1: H("OBJECTS HEARD:", "{n}", frm=0, to=37, count=2.6, delay=1.6, bg='#1d1630', pos='top2')})

# ---------- ACT 3: the mystery ----------
st.sc('room', "Then, the day before the festival, the news broke. The Golden Key was *gone.*",
      A('dad', -1.4, 1, 'shock', 'shock', ry=BACK), ivy(1.4, 1, 'shock', 'shock', ry=BACK),
      o={'furniture': ['sofa', 'tv', 'lamp', 'plant'], 'tvX': 0, 'tvLines': ['GOLDEN KEY', 'STOLEN!'], 'sofaZ': 2.2, 'wall': '#cfe3ff'},
      cam=cam((0, 6.4, 0), (0, 4.4, -5.8), to=(0, 5.8, -2.2), fov=46), autoShots=False, hud={1: None}, fx=[FX('flash', 0.6, 0.3, color='#ff3b6b')])
st.sc('park', "The key to the town time capsule. Buried fifty years ago. Opened *tomorrow.*",
      A('gus', 3, -0.4, 'sad', 'worried', ry=-0.6), props=[P('capsule', 0, 0, -1), P('rays', 0, 2, -1.5, s=8, o=.4)],
      cam=cam((0, 4, 9), (0, 1.4, -1), to=(0, 3, 6.5)), hud={0: H("CAPSULE OPENS IN:", "{n}H", frm=24, to=23, count=.6, bg='#ff3b6b')})
st.sc('street', "Rex searched every street in town. Five hundred times. In one minute.",
      A('bully', -8, 1, 'run', 'angry', ry=RIGHT, to=(8, 1)), o={'shops': shops('PIZZA')}, fx=[FX('speed', 0, dir='h', speed=1.6)],
      hud={1: H("STREETS SEARCHED:", "{n}", frm=0, to=500, count=3, delay=.2, bg='#ff3b6b', pos='top2')})
st.sc('park', "Pia flew over every rooftop. Nothing. Not even a *sparkle.*",
      A('pia', -3, 0, 'fly', 'worried', y=6, to=(3, 7, -1), ry=RIGHT), cam=cam((0, 3, 14), (0, 6, -2), to=(1, 3.4, 12), fov=46),
      autoShots=False, hud={1: None})
st.sc('street', "Ivy had an idea. A *ridiculous* idea. She would just... ask.",
      ivy(0, 0.8, 'idle', 'smug'), o={'shops': shops('FLOWERS'), 'time': 'afternoon'}, props=[I('bulb', 0.9, 6.4, 0.8, at=0.4)],
      fx=[FX('burst', 0.4, 1.8, on='ivy', dy=4)])
st.sc('street', "Hey bench. Did you see a golden key? The bench yawned. Only a crow. A *shiny* crow.",
      ivy(-5.4, 0.4, 'talk', 'smile', ry=-0.6), o={'shops': shops('BOOKS'), 'time': 'golden'},
      props=[P('eyes', -7, 2.2, -2.9, s=.9)], fx=[SAY('I SAW A CROW.\nCARRYING SOMETHING SHINY.', 0.45, pos=[-7, 2.4, -3])],
      cam=cam((-3.4, 4.2, 9), (-6.2, 3, -2), to=(-3.8, 4, 7.6)), autoShots=False, hud={0: H("CAPSULE OPENS IN:", "{n}H", frm=23, to=9, count=1.2, bg='#ff3b6b')})
st.sc('street', "The lamp post had seen it too. It flew toward the park. Toward the *old* *oak.*",
      ivy(-4, 0.6, 'point', 'shock', ry=0.5), o={'shops': shops('ARCADE'), 'time': 'sunset'},
      props=[P('eyes', -6, 5.6, -1.1, s=.7), P('bird', -2, 8, -4, to=[10, 10, -14], color='#2a2a3a', scale=1.6)],
      fx=[SAY('IT WENT THAT WAY!\nTHE BIG OAK!', 0.15, pos=[-6, 5.6, -1.1])], cam=cam((-1, 4, 10), (-4.5, 4, -1.5), to=(-1.6, 4.2, 8)))
st.sc('park', "By the time she got there, it was almost midnight.",
      ivy(-3, 3, 'run', 'worried', ry=BACK, to=(-1, -3)), props=[P('bigtree', 2, 0, -8)], o={'clear': [1, -7, 7], 'time': 'sunset', 'toTime': 'dusk'},
      cam=cam((-4, 6, 16), (1, 6, -8), to=(-3, 5.6, 13), fov=46), autoShots=False, fx=[FX('vignette', 0.3)],
      hud={0: H("CAPSULE OPENS IN:", "{n}H", frm=9, to=1, count=2.8, bg='#ff3b6b')})

# ---------- ACT 4: twist ----------
st.sc('park', "And there, way up in the branches... a crow's nest. Full of shiny things.",
      props=[P('bigtree', 2, 0, -8), P('nest', 2.5, 15.2, -8.6, shiny=['#ffcd1f', '#c0c0d0', '#ff4f6d', '#5ff3ff']), P('bird', 3.3, 15.8, -8.6, color='#2a2a3a', scale=1.5, hop=4),
             P('key', 2.1, 15.8, -8.0, scale=.9, spin=1.2), P('glow', 2.1, 15.8, -7.8, r=.3, color='#ffcd1f', i=10)], o={'clear': [1, -7, 7], 'time': 'night'},
      cam=cam((0, 8, 8), (2.4, 15, -8.6), to=(0.6, 12, 2), fov=40), autoShots=False, fx=[FX('sparkle', 0.4, pos=[2.1, 15.8, -8.0], r=80)])
st.sc('park', "Then the key spoke. Finally! Someone who *listens!* I've been screaming for three days!",
      props=[P('bigtree', 2, 0, -8), P('nest', 2.5, 15.2, -8.6), P('key', 2.1, 15.8, -8.0, scale=.9, spin=1.2), P('eyes', 2.1, 16.3, -7.7, s=.5), P('glow', 2.1, 15.8, -7.8, r=.3, color='#ffcd1f', i=10)],
      o={'clear': [1, -7, 7], 'time': 'night'}, cam=cam((2.1, 16.4, -4.6), (2.1, 15.9, -8), to=(2.1, 16.2, -5.6), fov=40), autoShots=False,
      fx=[SAY("FINALLY!!\nI'VE BEEN SCREAMING\nFOR THREE DAYS!", 0.2, pos=[2.1, 16.4, -8], size=34)])
st.sc('park', "But the branch was way too high. And then a voice behind her. Need a hand, Level One?",
      ivy(-1, -2, 'idle', 'worried', ry=0.6), A('bully', -5, 0.4, 'laugh', 'smug', ry=0.9), props=[P('bigtree', 2, 0, -8)], o={'clear': [1, -7, 7], 'time': 'dusk'})
st.sc('park', "Rex tried. He ran up the trunk... and *bounced* right off.",
      A('bully', -1, -4, 'run', 'shock', ry=0.9, to=(0.4, -6.2), at=[[1.8, 'shock', 'dizzy']]), props=[P('bigtree', 2, 0, -8), I('anger', 0.4, 6, -6, at=0.6)],
      o={'clear': [1, -7, 7], 'time': 'dusk'}, shake=0.6, fx=[FX('flash', 0.45, 0.2)], cam=cam((-7, 4.6, 10), (0.5, 3.4, -6), to=(-6, 4.4, 8.4)), autoShots=False)
st.sc('park', "So Ivy did the only thing she could. She put her hand on the old oak... and said *please.*",
      ivy(-0.6, -5.2, 'idle', 'smile', ry=2.6), props=[P('bigtree', 2, 0, -8), P('eyes', 2, 4, -6.7, s=1.3)], o={'clear': [1, -7, 7], 'time': 'dusk'},
      cam=cam((5, 4.6, 2), (1.2, 4, -6.6), to=(4.4, 4.4, 0.6), fov=46), autoShots=False, fx=[FX('sparkle', 0.5, pos=[1.2, 4, -6], r=160, color='#a6ff8a')])
st.sc('park', "The oak creaked. And slowly... it *lowered* its branch.",
      ivy(-1.2, -2.6, 'shock', 'star'), props=[P('bigtree', 2, 0, -8), P('branch', 2, 9, -7, len=6, rot=[0, 2.4, 0.5], rotTo=[0, 2.4, -0.6], rotEnd=.8),
             P('nest', -2.2, 3.2, -4.2, show=[0.75]), P('key', -2.2, 3.8, -4, scale=.9, spin=1.5, show=[0.75])],
      o={'clear': [1, -7, 7], 'time': 'dusk'}, cam=cam((-3, 5, 9), (0, 6, -6), to=(-2.4, 4.8, 7.6), fov=50), autoShots=False, shake=0,
      fx=[FX('burst', 0.75, x=.42, y=.5)])
st.sc('park', "Ivy grabbed the key. Rex's jaw hit the grass.",
      ivy(-1.2, -2.6, 'cheer', 'joy'), A('bully', 3, -1, 'shock', 'shock', ry=-0.9), props=[P('key', -1.2, 7.2, -2.4, spin=2, scale=1.1), P('rays', -1.2, 5, -3.2, s=10)],
      o={'clear': [1, -7, 7], 'time': 'dusk'}, fx=[FX('sparkle', 0, on='ivy')], hud={0: H("CAPSULE OPENS IN:", "0H", bg='#3ecf6e')})

# ---------- ACT 5: payoff ----------
st.sc('park', "Next morning, the whole town watched her open the capsule. Inside was one *letter.*",
      ivy(0, 0.8, 'idle', 'shock'), A('gus', 3, 1.2, 'idle', 'worried', ry=-0.6), props=[P('capsule', 0, 0, -1.2), P('letter', 0, 3.4, 1.4)],
      o={'theme': 'festival'}, crowd=CR(20, [-12, 12, -6, 0], 'idle', lookAt=[0, 0], exprs=['shock', 'neutral'], clearW=4), hud={0: None},
      cards=[CARD('THE TIME CAPSULE', 0, dur=1.6)])
st.sc('park', "To the next kid who gets power level one. It's not the weakest power. Everything in this town has a *story.*",
      ivy(0, 0.8, 'idle', 'cry'), props=[P('letter', 0, 3.4, 1.4)], o={'theme': 'festival'}, crowd=CR(14, [-12, 12, -6, -1], 'idle', lookAt=[0, 0], exprs=['sad']),
      cards=[CARD('"YOU CAN HEAR IT."', 0.62, dur=2.2, y=.3, color='#fff6d6')], fx=[FX('vignette', 0)])
st.sc('park', "You're the only one who can *hear* it. Signed... June. Age ten. Power level one.",
      ivy(0, 0.8, 'idle', 'cry'), A('gus', 3, 1.2, 'idle', 'cry', ry=-0.6), o={'theme': 'festival'}, fx=[FX('hearts', 0.5, on='gus')])
st.sc('park', "Grandpa Gus wiped his glasses. June, he said quietly, was my *wife.*",
      A('gus', 0, 1, 'sad', 'cry'), ivy(-2.6, 1, 'idle', 'cry', ry=0.6), o={'theme': 'festival'})
st.sc('park', "Ivy looked at the town. The benches. The lamp posts. The old oak. And for the first time... she *listened.*",
      ivy(0, 0.8, 'idle', 'smile'), props=[P('bigtree', 4, 0, -10), P('eyes', 4, 4, -8.7, s=1.3), P('eyes', -8, 2.2, -2.4, s=.9), P('eyes', 0, 5.7, -2.2, s=.7)],
      o={'theme': 'festival', 'time': 'golden'}, crowd=CR(16, [-12, 12, 1.5, 5], 'cheer', lookAt=[0, 0.8], exprs=['love', 'happy']),
      fx=[FX('sparkle', 0.3)])
st.sc('park', "Power level one? Turns out, it was the *strongest* power in Blockhaven.",
      ivy(0, 0.8, 'cheer', 'star'), props=[P('rays', 0, 4, -0.6, s=18), P('key', 0, 7.3, 0.8, spin=2)], o={'theme': 'festival', 'time': 'golden'},
      crowd=CR(18, [-12, 12, -3, 4], 'cheer', lookAt=[0, 0.8], exprs=['star', 'love', 'happy']),
      fx=[FX('confetti', 0), FX('burst', 0.3, on='ivy', dy=4)], cam=cam((0, 4.4, 10), (0, 4.6, 0.8), to=(0, 4.5, 7.5)), autoShots=False,
      hud={0: H("IVY:", "LVL {n}", frm=1, to=100, count=2.2, delay=.6, size=50, **IVYB)})

st.save()
