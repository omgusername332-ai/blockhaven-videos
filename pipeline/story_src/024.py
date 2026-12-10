import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('024', 'bus-nine', "Mr. Bo's Last Route", 'warm', 'Heartwarming',
    "The Bus Driver Never Missed a Day in 30 Years… Then the Whole Town Showed Up 🥹🚌 #shorts",
    "Mr. Bo drove Bus 9 for thirty years and never missed a single day. On his last route, every stop had a surprise waiting. And his replacement? You won't believe who it was. 💛\n\nTag someone who drove you to school.",
    "#shorts #blockhaven #heartwarming #wholesome #kindness #animation #animatedstory #storytime")

BO = {'shirt': '#2b3a7a', 'sleeve': '#2b3a7a', 'pants': '#2a2a3a', 'hair': '#cfcfd8', 'hairType': 'short', 'cap': '#2b3a7a', 'capLogo': '#ffc21a', 'skin': '#c98e62'}
def bo(x, z, anim='idle', expr='joy', **kw): return A('dad', x, z, anim, {'expr': expr, 'mustache': '#cfcfd8', 'glasses': True}, look=BO, id='bo', **kw)
BUS_IN = {'furniture': ['busseats'], 'bare': True, 'wall': '#ffe9a8', 'floor': '#5a5a6e', 'bg': '#ffe9a8'}
def kids_in_bus(expr='happy', anim='sit'):
    out = []
    looks = [None, {'shirt': '#ff5fa2'}, {'shirt': '#3ecf6e', 'hair': '#1f1a1a'}, {'shirt': '#ffcd1f', 'hairType': 'buns', 'hair': '#8a4a2a'}, {'shirt': '#3aa7c9', 'hairType': 'spiky'}, {'shirt': '#c9a6ff', 'hairType': 'long', 'hair': '#3a2a20'}]
    pos = [(-3.4, -1.6), (3.4, -1.6), (-3.4, 0.8), (3.4, 3.2), (-3.4, 3.2), (3.4, 0.8)]
    for i, (x, z) in enumerate(pos):
        ch = 'milo' if i == 0 else 'pia' if i == 1 else 'kid'
        out.append(A(ch, x + (0.7 if x < 0 else -0.7), z, anim, expr if i < 2 else ['happy', 'smile', 'joy', 'smile'][i % 4], y=0.15, look=looks[i] if ch == 'kid' else None))
    return out
BUSSTOP = P('sign', -4, 0, -2.6, lines=['BUS STOP', 'ROUTE 9'], w=1.6, h=1.2, lift=2.8, bg='#3a8bff', ink='#ffffff', border='#ffffff', frame='#555566')
def YR(x, z, year, **kw): return P('sign', x, 0, z, lines=['YOU DROVE ME', year], w=2, h=1.3, lift=3.6, bg='#ffffff', ink='#d9364a', border='#d9364a', frame='#8a5a36', **kw)

# ---------- ACT 1 ----------
st.sc('street', "Every school morning at seven fifteen, Bus Nine stopped on Maple Street. Right on *time.*",
      P('bus', 2, 0, 8), BUSSTOP, A('milo', -2, -1.2, 'wave', 'happy'), A('pia', -5.6, -1.4, 'idle', 'smile', ry=0.5),
      o={'time': 'morning', 'theme': 'snow'}, fx=[FX('snow', 0)], cam=cam((-15, 5.4, 15), (-1, 2.6, 3), to=(-13, 5, 13.4)),
      hud={0: H("DAYS ON TIME:", "{n}", frm=10900, to=10949, count=2.4, delay=1.2, bg='#ffb020')})
st.sc('room', "The driver was Mr. Bo. Thirty years. Never late. Not once. Not even in a *blizzard.*",
      bo(0, -4.4, 'wave', 'joy'), *kids_in_bus(), o=BUS_IN, cam=cam((0, 5, 10), (0, 3.4, -2), to=(0, 4.6, 8)), fx=[FX('snow', 0, n=40)])
st.sc('room', "He knew every kid's birthday by heart. Forty-one of them. And he sang *every* *single* *one.* Badly.",
      bo(0, -1, 'talk', 'joy'), *kids_in_bus('laughcry'), P('cake', 0, 2.9, 1.2), o=BUS_IN, cam=cam((0, 5, 10), (0, 3.6, -1), to=(0, 4.6, 8)),
      hud={1: H("BIRTHDAYS KNOWN:", "{n}", frm=0, to=41, count=2, delay=1, bg='#ff5fa2', pos='top2')}, fx=[FX('confetti', 0.6)])
st.sc('room', "He kept a jar of lollipops by the wheel. Bad day? Take two.",
      bo(-1.2, -0.4, 'idle', 'smile', ry=0.6), A('milo', 1.4, -0.2, 'idle', 'love', ry=-0.6), P('box', -0.2, 2.6, 0.6, w=.7, h=.9, d=.7, color='#bfe6ff'),
      *[P('glow', -0.4 + i * .2, 3.2, 0.6, r=.12, color=c, i=0.5) for i, c in enumerate(['#ff4f6d', '#ffcd1f', '#3ecf6e'])], o=BUS_IN, hud={1: None},
      fx=[FX('hearts', 0.4, on='milo')])

# ---------- ACT 2: mystery ----------
st.sc('street', "Then one Monday... seven fifteen came. Seven twenty. Seven *thirty.* No bus.",
      A('milo', -2, 1, 'idle', 'worried'), A('pia', 1.4, 0.8, 'idle', 'worried', ry=-0.3), BUSSTOP,
      o={'time': 'morning', 'theme': 'snow'}, fx=[FX('snow', 0)], cards=[CARD('MONDAY', 0, dur=1.2)],
      hud={0: H("DAYS ON TIME:", "10949", bg='#ffb020'), 1: H("TIME:", "7:{n}", frm=15, to=30, count=3, delay=1.5, bg='#1d1630', pos='top2')})
st.sc('street', "When the bus finally came, a stranger was driving. Mr. Bo was *gone.*",
      P('bus', 2, 0, 8), A('milo', -2, -1.2, 'shock', 'shock'), A('pia', -5, -1.4, 'shock', 'shock', ry=0.5),
      o={'time': 'morning', 'theme': 'snow'}, crowd=CR(6, [-12, -6, -2, 1], 'idle', exprs=['worried']), fx=[FX('snow', 0), FX('zoom', 0.55, 1)],
      hud={1: None, 0: H("DAYS ON TIME:", "LATE", bg='#d9364a')})
st.sc('room', "Everyone had a theory. He quit. He won the lottery. He moved to the *moon.*",
      *kids_in_bus('worried'), o=BUS_IN, fx=[FX('bubble', 0.1, pos=[-2.7, 6.2, -1.6], text='HE QUIT!', dur=1.4), FX('bubble', 0.4, pos=[2.7, 6.2, 0.8], text='LOTTERY!', dur=1.4), FX('bubble', 0.7, pos=[-2.7, 6.2, 3.2], text='THE MOON!!')],
      cam=cam((0, 6, 11), (0, 3.4, 0), to=(0, 5.6, 9)), autoShots=False)
st.sc('park', "Pia found the truth on Grandpa Gus's bench. Bo's eyes were getting worse. Too weak to *drive.*", P('bench', -1.6, 0, -2.5),
      A('gus', -1.6, -2, 'sit', 'sad', y=0.2), A('pia', 1.6, -1.2, 'idle', 'shock', ry=-0.6), o={'time': 'afternoon'})
st.sc('park', "Friday is his last route, Gus said. He's scared nobody will *remember* him.", P('bench', -1.6, 0, -2.5),
      A('gus', -1.6, -2, 'sit', 'cry', y=0.2, talk=[0, 4]), A('pia', 1.6, -1.2, 'idle', 'cry', ry=-0.6), o={'time': 'afternoon'},
      cards=[CARD('FRIDAY: LAST ROUTE', 0.55, dur=2.2, color='#ffcd1f')])

# ---------- ACT 3: the plan ----------
st.sc('room', "That night, Pia and Milo found the bus's old logbook. Every kid Mr. Bo ever drove. Since nineteen ninety-six.",
      A('pia', -1.4, 1, 'idle', 'star', ry=0.4), A('milo', 1.4, 1, 'idle', 'shock', ry=-0.4), P('map', 0, 3.3, 2, w=1.6, rot=[-0.5, 0, 0]),
      o={'night': True, 'furniture': ['desk', 'lamp', 'poster', 'plant'], 'deskX': 0}, fx=[FX('sparkle', 0.4, x=.5, y=.5, r=160)],
      hud={0: H("NAMES IN LOGBOOK:", "{n}", frm=0, to=4812, count=3, delay=2.4, bg='#3a8bff')})
st.sc('street', "Four thousand eight hundred and twelve names. So they knocked on doors. All. Week. *Long.*",
      A('milo', -2, -1.2, 'talk', 'happy', ry=-0.3), A('pia', 2, -1, 'talk', 'happy', ry=0.3), o={'time': 'golden'},
      crowd=CR(10, [-12, 12, -2.6, 2], 'shock', lookAt=[0, -1], exprs=['shock', 'love', 'happy']), fx=[FX('speed', 0, dir='h', n=24)])

# ---------- ACT 4: the last route ----------
st.sc('street', "Friday. Mr. Bo pulled up to the first stop... and slammed the *brakes.*",
      P('bus', -2, 0, 8), o={'time': 'morning', 'shops': shops('BAKERY')}, crowd=CR(14, [-12, 12, -2.6, 1.8], 'wave', exprs=['happy', 'love'], lookAt=[0, 6]),
      props=[YR(-6, 0.4, '1998'), YR(5, -0.2, '2003')], cam=cam((8, 4.4, 15), (-1, 3, 2), to=(7, 4.2, 13)),
      cards=[CARD('THE LAST ROUTE', 0, dur=1.6, color='#ffcd1f')], hud={0: None})
st.sc('street', "Grown-ups he hadn't seen in twenty years. Holding signs. You drove me. Nineteen ninety-eight.",
      crowd=CR(20, [-12, 12, -2.6, 2.4], 'wave', exprs=['happy', 'love', 'cry'], lookAt=[0, 8]), props=[YR(-4, 0.4, '1998'), YR(2, -0.6, '2001'), YR(7, 1, '2010')],
      o={'time': 'morning', 'shops': shops('CAFE')}, cam=cam((0, 6, 17), (0, 3.4, 0), to=(0, 5.4, 13)),
      hud={1: H("OLD PASSENGERS:", "{n}", frm=0, to=600, count=3, delay=.3, bg='#3ecf6e', pos='top2')})
st.sc('room', "At every stop, more. Doctors. Firefighters. The baker. Even the *mayor.*",
      bo(0, -4.4, 'idle', 'cry'), o=BUS_IN, cam=cam((0, 5, 4), (0, 4.6, -4.4), to=(0, 5, 2.4), fov=40), autoShots=False,
      hud={1: H("OLD PASSENGERS:", "{n}", frm=600, to=2900, count=3.2, delay=.2, bg='#3ecf6e', pos='top2')}, fx=[FX('hearts', 0.4, on='bo')])
st.sc('street', "The whole route was lined with people. Four thousand of them. Cheering for a *bus* *driver.*",
      P('bus', 0, 0, 8), o={'time': 'golden', 'theme': 'festival', 'shops': shops('FLOWERS')},
      crowd=CR(25, [-14, 14, -2.8, 2.6], 'cheer', exprs=['happy', 'love', 'star', 'joy'], lookAt=[0, 6]), fx=[FX('confetti', 0)],
      cam=cam((0, 14, 24), (0, 2, 2), to=(0, 10, 19), fov=44), hud={1: H("OLD PASSENGERS:", "{n}", frm=2900, to=4811, count=3, delay=.2, bg='#3ecf6e', pos='top2')})

# ---------- ACT 5: twist + payoff ----------
st.sc('street', "But at the very last stop, there was only one person. Holding one sign. Nineteen ninety-six. Your *first* passenger.",
      A('mom', 0, 0.8, 'idle', 'cry'), P('sign', 1.6, 0, 0.6, lines=['1996', 'YOUR FIRST PASSENGER'], w=2.6, h=1.6, lift=3.6, bg='#ffffff', ink='#d9364a', border='#d9364a', frame='#8a5a36'),
      o={'time': 'sunset', 'shops': shops('BOOKS')}, hud={1: H("OLD PASSENGERS:", "4812", bg='#3ecf6e', pos='top2')}, fx=[FX('burst', 0.7, 2, on='mom', dy=4)])
st.sc('street', "It was Milo's *mom.* And she was wearing a driver's uniform.",
      A('mom', 0, 0.8, 'idle', 'joy', look={'shirt': '#2b3a7a', 'sleeve': '#2b3a7a', 'cap': '#2b3a7a', 'capLogo': '#ffc21a'}), A('milo', 3, 1, 'shock', 'star', ry=-0.6),
      o={'time': 'sunset', 'shops': shops('BOOKS')}, cards=[CARD('THE NEW DRIVER', 0.3, dur=2, color='#ffcd1f')])
st.sc('street', "You drove me every day when Dad was gone, she said. You're the reason I *drive.*",
      A('mom', 1.4, 0.8, 'talk', 'cry', ry=-0.5, look={'shirt': '#2b3a7a', 'sleeve': '#2b3a7a', 'cap': '#2b3a7a', 'capLogo': '#ffc21a'}), bo(-1.6, 0.8, 'idle', 'cry', ry=0.5),
      o={'time': 'sunset', 'shops': shops('BOOKS')}, fx=[FX('hearts', 0.3, x=.5, y=.45, r=220)])
st.sc('room', "Monday morning, seven fifteen. Bus Nine was right on time. Mom drove.",
      A('mom', 0, -4.4, 'wave', 'joy', look={'shirt': '#2b3a7a', 'sleeve': '#2b3a7a', 'cap': '#2b3a7a', 'capLogo': '#ffc21a'}), *kids_in_bus(), o=BUS_IN,
      hud={0: H("DAYS ON TIME:", "{n}", frm=0, to=1, delay=1.2, bg='#ffb020'), 1: None}, cam=cam((0, 5, 10), (0, 3.4, -2), to=(0, 4.6, 8)), cards=[CARD('MONDAY', 0, dur=1.2)])
st.sc('room', "And in seat number one, for the first time in thirty years... Mr. Bo just got to *ride.*",
      bo(-2.7, -1.6, 'sit', 'joy', y=0.15), A('milo', 2.7, -1.6, 'sit', 'love', y=0.15), P('glow', -2, 3.4, -0.9, r=.14, color='#ff4f6d', i=1),
      o=BUS_IN, cam=cam((0, 5.2, 7), (0, 3.6, -1.6), to=(0, 5, 5.4)), autoShots=False, fx=[FX('sparkle', 0.3), FX('burst', 0.5, on='bo', dy=3.8)],
      cards=[CARD('SEAT 1', 0.7, dur=1.8, color='#ffcd1f')])

st.save()
