import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('033', 'pizza-run', 'The 30-Minute Pizza', 'funny', 'Funny',
    "30 Minutes or It's FREE… His First Pizza Delivery Went VERY Wrong 🍕😂 #shorts",
    "Milo's first day at Blockhaven Pizza. One rule: 30 minutes or it's free. One pizza. One bike. Sprinklers, a parade, 400 pigeons and a very hungry dog. 🍕🐶\n\nWhat's the worst delivery you ever had?",
    "#shorts #blockhaven #funny #pizza #comedy #animation #animatedstory #storytime")

UNI = {'shirt': '#e0283a', 'sleeve': '#e0283a', 'cap': '#e0283a', 'capLogo': '#ffffff'}
def milo(x, z, anim='run', face='worried', **kw): return A('milo', x, z, anim, face, look=UNI, id='milo', **kw)
def PIZZA(x, y, z, **kw): return P('box', x, y, z, w=1.4, h=.25, d=1.4, color='#ffffff', **kw)
def T(v, frm=None, to=None, **kw):
    if frm is not None: return {0: H("TIME LEFT:", "{n}:00", frm=frm, to=to, bg='#e0283a', **kw)}
    return {0: H("TIME LEFT:", v, bg='#e0283a', **kw)}
def PZ(v, frm=None, to=None, **kw):
    if frm is not None: return {1: H("PIZZA:", "{n}%", frm=frm, to=to, bg='#ff8a1a', pos='top2', **kw)}
    return {1: H("PIZZA:", v, bg='#ff8a1a', pos='top2', **kw)}
RUN = lambda **kw: dict(fx=[FX('speed', 0, dir='h')], **kw)

# ---------- ACT 1 ----------
st.sc('street', "Milo's first day at Blockhaven Pizza. The sign on the wall had one rule. Thirty minutes... or it's *free.*",
      milo(0, 0.8, 'idle', 'star'), PIZZA(0, 3.1, 1.6), P('sign', 0, 0, -5.4, lines=['30 MIN', "OR IT'S FREE"], w=3.6, h=1.6, lift=1.4, posts=False, bg='#ffffff', ink='#e0283a'), o={'shops': shops('PIZZA')},
      hud=T('30:00'), cards=[CARD('DAY 1', 0, dur=1.2)])
st.sc('street', "The boss handed him one pizza. One address. And one warning. If it's late... it comes out of *your* paycheck.",
      A('dad', 2, 0.6, 'point', 'angry', ry=-0.6, look={**UNI, 'cap': '#ffffff'}), milo(-1.6, 0.8, 'idle', 'scared', ry=0.5), PIZZA(-1.6, 3.1, 1.6), o={'shops': shops('PIZZA')},
      hud=PZ('100%'))
st.sc('street', "Milo jumped on his bike. *Go.*",
      milo(-6, 1, 'run', 'angry', ry=1.57, to=(8, 1)), PIZZA(-6, 3.1, 1.6, to=[8, 3.1, 1.6]), o={'shops': shops('PIZZA')}, **RUN(hud=T('{n}', 30, 29, delay=.6)),
      cam=cam((-6, 3.6, 11), (-6, 3, 1), to=(8, 3.4, 10), lookTo=(8, 3, 1)), autoShots=False)

# ---------- ACT 2: chaos ----------
st.sc('street', "Problem one. Every sprinkler on Maple Street turned on. At *once.*",
      milo(-3, 0.8, 'scared', 'shock', ry=1.57, to=(3, 0.8)), PIZZA(-3, 3.1, 1.4, to=[3, 3.1, 1.4]), o={'time': 'morning'},
      fx=[FX('rain', 0, n=200)], hud={**T('{n}', 29, 25, count=2), **PZ('{n}', 100, 80, count=2, delay=1.2)})
st.sc('street', "Problem two. The Blockhaven Founders Day parade. Two hundred people. One street. Milo was going the *wrong* *way.*",
      milo(0, 0.8, 'run', 'scared', ry=-1.57), crowd=CR(22, [-12, 12, -2.6, 4], 'walk', ry=1.57, to=[3, 0], exprs=['happy', 'shock']),
      o={'theme': 'festival', 'shops': shops('BAKERY')}, fx=[FX('confetti', 0)], hud={**T('{n}', 25, 19, count=2.6), **PZ('{n}', 80, 66, count=2, delay=1)},
      cam=cam((0, 9, 18), (0, 2, 0), to=(0, 8, 15)))
st.sc('park', "Problem three. Grandpa Gus, feeding the pigeons. Four hundred *pigeons.*",
      A('gus', -2, -1.6, 'sit', 'joy', y=0.2), P('bench', -2, 0, -2.1), milo(3, 0.8, 'scared', 'scared', ry=-1.2),
      *[P('bird', -6 + (i % 8) * 1.6, 0.3 + (i // 8) * 1.4, 0.4 - (i % 3), to=[-6 + (i % 8) * 1.6 + 2, 3 + (i // 8) * 1.6, -1 - (i % 3)], color=['#9aa0b4', '#c0c6d0', '#7a8090'][i % 3]) for i in range(24)],
      fx=[FX('flash', 0.6, 0.15)], hud={**T('{n}', 19, 14, count=2.4), **PZ('{n}', 66, 40, count=2, delay=1.4)})
st.sc('street', "Problem five. Biscuit. Grandpa Gus's dog. He smelled pepperoni... and chased Milo for six *blocks.*",
      milo(2, 0.8, 'run', 'scared', ry=1.57, to=(9, 0.8)), PIZZA(2, 3.1, 1.6, to=[9, 3.1, 1.6]), P('dog', -6, 0, 1.2, to=[4, 0, 1.2], rot=[0, 0, 0], tongue=True, walk=1, wag=24),
      o={'shops': shops('BOOKS')}, fx=[FX('speed', 0, dir='h')], cam=cam((0, 3.6, 13), (0, 2.4, 1), to=(7, 3.4, 12), lookTo=(7, 2.4, 1)), autoShots=False,
      hud={**T('{n}', 14, 12, count=2), **PZ('{n}', 40, 35, count=1.4, delay=1)})
st.sc('beach', "Problem four. A wrong turn. Somehow, he was at the *beach.*",
      milo(0, 2, 'idle', 'dizzy'), PIZZA(0, 3.3, 2.8), o={'time': 'afternoon'}, crowd=CR(10, [-12, 12, -6, 0], 'idle', exprs=['shock']),
      fx=[FX('zoom', 0.3, 1)], hud=T('{n}', 12, 10, count=2))
st.sc('beach', "He asked the lifeguard for directions. The lifeguard pointed at the *ocean.*",
      milo(-1.6, 1, 'idle', 'facepalm', ry=0.5), A('dad', 1.8, 0.6, 'point', 'smile', ry=3, look={'shirt': '#ff3b3b', 'hairType': 'short', 'hair': '#e8b030'}), o={'time': 'afternoon'},
      fx=[FX('bubble', 0.4, pos=[1.8, 6.2, 0.6], text="THAT WAY!", dur=2)])
st.sc('street', "He pedaled so fast the speed camera took his picture. Fifty-two miles an hour. On a *bicycle.*",
      milo(-8, 1, 'run', 'evil', ry=1.57, to=(8, 1)), PIZZA(-8, 3.1, 1.6, to=[8, 3.1, 1.6]), o={'shops': shops('ARCADE')},
      **RUN(hud={**T('{n}', 10, 3, count=3), 2: H("SPEED:", "{n} MPH", frm=10, to=52, count=2, delay=.4, bg='#1d1630', pos='top3')}),
      cam=cam((-8, 3.6, 10), (-8, 3, 1), to=(8, 3.4, 9), lookTo=(8, 3, 1)), autoShots=False)

# ---------- ACT 3: arrival ----------
st.sc('street', "Twenty-nine minutes and fifty-nine seconds. He skidded up the driveway. Rang the bell. *Made* *it!*",
      milo(0, 0.6, 'cheer', 'star'), PIZZA(0, 3.1, 1.4), o={'time': 'golden'}, fx=[FX('burst', 0.5, on='milo', dy=4)],
      hud={0: H("TIME LEFT:", "0:01", bg='#3ecf6e'), 1: H("PIZZA:", "40%", bg='#ff8a1a', pos='top2'), 2: None})
st.sc('street', "The door opened. It was... his *mom.* The address was his own house.",
      A('mom', 0, -0.6, 'idle', 'smug', ry=0), milo(0, 2.4, 'idle', 'shock', ry=3.14), o={'time': 'golden'},
      fx=[FX('zoom', 0.4, 1.2)], cards=[CARD('HIS OWN HOUSE', 0.55, dur=1.6, color='#ffcd1f')])
st.sc('street', "I ordered it, Mom smiled. Only way to get you home on time for *dinner.*",
      A('mom', 0, -0.6, 'talk', 'joy', ry=0), o={'time': 'golden'}, fx=[FX('hearts', 0.5, on='mom')])
st.sc('street', "Milo laughed so hard he almost cried. All that... for a pizza he was going to *eat* anyway.",
      milo(0, 0.6, 'laugh', 'laughcry'), PIZZA(0, 3.1, 1.4), o={'time': 'sunset'})

# ---------- ACT 4: twist ----------
st.sc('street', "He set the pizza on the porch to take off his helmet. *One* *second.*",
      PIZZA(0, 0.4, 0.8), milo(-1.6, 0.4, 'idle', 'happy', ry=0.6), o={'time': 'sunset'}, cam=cam((0, 2.4, 5), (0, 1, 0.8), to=(0, 2.2, 4), fov=42), autoShots=False)
st.sc('street', "That was all Biscuit needed.",
      P('dog', -6, 0, 1.2, to=[0, 0, 1.2], rot=[0, 0, 0], tongue=True, walk=1, wag=22), PIZZA(0, 0.4, 0.8), o={'time': 'sunset'}, fx=[FX('speed', 0.2, dir='h', n=20)],
      cam=cam((-5, 2.6, 7), (-6, 1.4, 1), to=(0, 2.4, 6), lookTo=(-0.4, 1.2, 1), fov=44), autoShots=False)
st.sc('street', "Gone. The whole pizza. In four bites. Biscuit burped. And *wagged.*",
      P('dog', 0, 0, 1.2, rot=[0, -1.57, 0], tongue=True, wag=26, s=1.1), milo(-2.4, 0.4, 'shock', 'shock', ry=0.6), A('mom', 2.4, 0.2, 'laugh', 'laughcry', ry=-0.6),
      o={'time': 'sunset'}, hud={1: H("PIZZA:", "{n}%", frm=40, to=0, count=1.2, delay=.6, bg='#d9364a', pos='top2')}, fx=[FX('bubble', 0.62, pos=[0, 3, 1.2], text='BURP.', size=44)])

# ---------- ACT 5: payoff ----------
st.sc('room', "So the family had cereal for dinner. And Milo learned the most important rule of pizza delivery.",
      A('milo', -1.6, 1.2, 'idle', 'laughcry', ry=0.4), A('mom', 1.6, 1.2, 'laugh', 'joy', ry=-0.4), A('dad', 0, -0.4, 'laugh', 'laughcry'), P('table', 0, 0, 2.2),
      o={'furniture': ['fridge', 'plant', 'frames', 'lamp'], 'wall': '#fff1c9', 'night': True}, hud={0: None, 1: None})
st.sc('room', "Never. Ever. Put the pizza *down.*",
      A('milo', 0, 1.2, 'point', 'smug'), P('dog', 3, 0, 1.6, rot=[0, -2.2, 0], tongue=True, wag=24), o={'furniture': ['fridge', 'plant', 'frames', 'lamp'], 'wall': '#fff1c9', 'night': True},
      cards=[CARD('RULE #1', 0.3, sub='NEVER PUT THE PIZZA DOWN', dur=2.4, color='#ffcd1f')], fx=[FX('confetti', 0.5)])

st.save()
