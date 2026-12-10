import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('038', 'volcano-cake', 'The Volcano Cake', 'funny', 'Funny',
    "Dad Tried to Bake Mom a Birthday Cake… The Fire Department Came 🎂🔥😂 #shorts",
    "Dad had never baked anything in his life. Mom's birthday. One recipe. 36 eggs, 3 smoke alarms and one cake that looked like a volcano. Then Mom walked in early… carrying a box. 🎂😂\n\nWho's the worst cook in your family?",
    "#shorts #blockhaven #funny #dad #comedy #animation #animatedstory #storytime")

KITCHEN = {'furniture': ['counter', 'fridge', 'plant', 'frames', 'lamp'], 'counterZ': -3.6, 'counter': '#ffd6a8', 'wall': '#fff1c9', 'lampX': -6.5, 'cakes': False}
APRON = {'shirt': '#ffffff', 'sleeve': '#f08a24'}
def dad(x=0, z=0.8, anim='idle', face='smile', look=APRON, **kw): return A('dad', x, z, anim, face, look=look, id='dad', **kw)
def milo(x=3, z=1.2, anim='idle', face='worried', look=None, **kw): return A('milo', x, z, anim, face, id='milo', look=look, **kw)
BOWL = P('soup', 0, 2.7, -3.2, scale=1.6)
def C(slot, label, v, bg, frm=None, to=None, **kw):
    pos = ['top', 'top2', 'top3'][slot]
    if frm is not None: return {slot: H(label, v, frm=frm, to=to, bg=bg, pos=pos, **kw)}
    return {slot: H(label, v, bg=bg, pos=pos, **kw)}
FLOUR = FX('snow', 0, n=160)

# ---------- ACT 1 ----------
st.sc('room', "It was Mom's birthday. And Dad had a plan. He would bake her a cake. From *scratch.*",
      dad(0, 0.8, 'cheer', 'star'), BOWL, o=KITCHEN, cards=[CARD("MOM'S BIRTHDAY", 0, dur=1.6, color='#ff9ec1')], fx=[FX('sparkle', 0.4, on='dad')])
st.sc('room', "Milo had one question. Dad... have you ever baked *anything?* Dad thought about it. I've *seen* it on TV.",
      dad(-1.6, 0.8, 'talk', 'smug', ry=0.4), milo(2, 1.2, 'facepalm', 'neutral', ry=-0.5), BOWL, o=KITCHEN)
st.sc('room', "Step one. Two eggs. Dad cracked one. It exploded. He cracked another. It exploded *harder.*",
      dad(0, 0.8, 'shock', 'shock'), BOWL, *[P('box', -0.6 + i * .4, 2.8 + (i % 2) * .3, -2.8, w=.3, h=.2, d=.3, color='#ffe066', to=[-2 + i * 1.2, 5, 1.6], arc=1, toAt=.2 + .1 * i, toEnd=.5 + .1 * i) for i in range(5)],
      o=KITCHEN, hud=C(0, "EGGS USED:", "{n}", '#ffcd1f', 0, 36, count=3.4, delay=.8), fx=[FX('flash', 0.45, 0.1), FX('flash', 0.7, 0.1)])
st.sc('room', "Step two. Mix on low. Dad turned the mixer to *high.* The flour went everywhere. *Everywhere.*",
      dad(0, 0.8, 'scared', 'dizzy', look={'shirt': '#ffffff', 'sleeve': '#ffffff', 'pants': '#eeeeee', 'skin': '#f4f4f4'}), milo(3, 1.2, 'laugh', 'laughcry', look={'shirt': '#e8e8f0'}),
      BOWL, o=KITCHEN, fx=[FLOUR, FX('tint', 0.2, color='#ffffff', s=.25)], shake=99, hud=C(1, "FLOUR ON CEILING:", "{n}%", '#7a4cff', 0, 80, count=2, delay=.6))

# ---------- ACT 2: escalation ----------
st.sc('room', "The recipe said bake for thirty minutes at three-fifty. Dad thought: hotter is *faster.*",
      dad(0, 0.8, 'idle', 'evil'), P('box', 3, 1.6, -3.4, w=2, h=2.4, d=1.6, color='#2a2a3a'), P('glow', 3, 1.6, -2.5, r=.5, color='#ff6a1a', i=6), o=KITCHEN,
      hud=C(2, "OVEN:", "{n}°", '#ff3b3b', 350, 900, count=2, delay=1.6), fx=[FX('bubble', 0.55, on='dad', text='HOTTER = FASTER!')])
st.sc('room', "Six minutes later, the smoke alarm went off. Then the second one. Then the one in the *garage.*",
      dad(0, 0.8, 'scared', 'scared'), milo(3, 1.2, 'scared', 'shock'), P('box', 3, 1.6, -3.4, w=2, h=2.4, d=1.6, color='#2a2a3a'), P('glow', 3, 2.4, -2.5, r=1, color='#ff6a1a', i=20),
      o=KITCHEN, hud=C(0, "SMOKE ALARMS:", "{n}", '#d9364a', 0, 3, count=2.4, delay=.6), fx=[FX('flash', 0.3, 0.15, color='#ff3b3b'), FX('flash', 0.55, 0.15, color='#ff3b3b'), FX('flash', 0.8, 0.15, color='#ff3b3b'), FX('tint', 0, color='#888888', s=.2)])
st.sc('street', "Ten minutes after that, the Blockhaven Fire Department was on the *lawn.*",
      P('truck', 9, 0, 7, text='FIRE DEPT', color='#e0283a', cab='#e0283a'), A('dad', -2, 0.8, 'wave', 'laughcry', look=APRON), crowd=CR(10, [-12, 12, -2.6, 1], 'laugh', lookAt=[-2, 1], exprs=['laughcry', 'shock']),
      o={'time': 'afternoon'}, fx=[FX('ring', 0, color='#ff3b3b')], cam=cam((-3, 5, 17), (2, 3, 2), to=(-2.4, 4.6, 15)))
st.sc('room', "But the cake survived! Sort of. It was black on the outside. Raw in the middle. And it leaned like a *volcano.*",
      dad(-2, 0.8, 'cheer', 'star'), P('box', 0.8, 3.3, -3.2, w=2, h=1.2, d=2, color='#3a2a20', rot=[0, 0, 0.3]), P('box', 1.0, 4.3, -3.2, w=1.3, h=1, d=1.3, color='#2a1a14', rot=[0, 0, 0.4]), P('box', 1.3, 5.1, -3.2, w=.7, h=.7, d=.7, color='#ffe9a8', rot=[0, 0, 0.5]), P('glow', 0.9, 5, -3.2, r=.3, color='#ff6a1a', i=6), o=KITCHEN,
      cam=cam((0.8, 4.6, 2), (0.8, 3.6, -3.2), to=(0.8, 4.4, 1), fov=42), autoShots=False, fx=[FX('rain', 0, n=20)], hud={0: None, 1: None, 2: None})
st.sc('room', "Dad stuck forty candles in it. It's not ugly, he said. It's *rustic.*",
      dad(-2, 0.8, 'talk', 'smug', ry=0.4), milo(2.6, 1.2, 'idle', 'neutral', ry=-0.5), P('box', 0.6, 3.3, -3.2, w=2, h=1.2, d=2, color='#3a2a20', rot=[0, 0, 0.3]), P('box', 0.8, 4.3, -3.2, w=1.3, h=1, d=1.3, color='#2a1a14', rot=[0, 0, 0.4]), P('box', 1.1, 5.1, -3.2, w=.7, h=.7, d=.7, color='#ffe9a8', rot=[0, 0, 0.5]), o=KITCHEN,
      fx=[FX('sparkle', 0.4, pos=[0.6, 4.6, -3.2], r=60, color='#ffcd1f')])

# ---------- ACT 3: twist ----------
st.sc('room', "Then the front door opened. Mom was home. *Early.* And she was holding a big white box.",
      A('mom', -4, 1.6, 'idle', 'shock', ry=1.2, look={'shirt': '#3aa7c9'}), P('box', -3.4, 3, 2.2, w=1.4, h=1, d=1.4, color='#ffffff'), dad(1.4, 0.8, 'shock', 'shock', ry=-0.8), o=KITCHEN,
      fx=[FX('zoom', 0.5, 1)])
st.sc('room', "She opened it. A perfect birthday cake. From the bakery. Happy birthday, *honey.*",
      A('mom', -1.6, 1.2, 'talk', 'joy', ry=0.5, look={'shirt': '#3aa7c9'}), P('cake', -0.6, 3.1, 2.4, scale=.9), dad(1.6, 0.8, 'idle', 'shock', ry=-0.5), o=KITCHEN,
      fx=[FX('sparkle', 0.4, pos=[-0.6, 4, 2.4], r=80)])
st.sc('room', "Dad blinked. Honey... it's *your* birthday. Mom blinked. Honey... it's *yours.*",
      A('mom', -1.6, 1.2, 'idle', 'shock', ry=0.5, look={'shirt': '#3aa7c9'}), dad(1.6, 0.8, 'idle', 'shock', ry=-0.5), o=KITCHEN, cards=[CARD('WAIT...', 0.45, dur=1.2, color='#ffcd1f', band=False)])
st.sc('room', "Milo pulled out the calendar. Married for fifteen years. And neither of them ever noticed... they had the *same* *birthday.*",
      milo(0, 1.4, 'laugh', 'laughcry'), P('sign', 0, 0, -5.4, lines=['DEC 10', 'MOM + DAD'], w=2.6, h=2, lift=3.6, posts=False, bg='#ffffff', ink='#d9364a'), o=KITCHEN,
      cards=[CARD('SAME BIRTHDAY', 0.7, dur=2, color='#ff9ec1')], fx=[FX('confetti', 0.7)])

# ---------- ACT 4: payoff ----------
st.sc('room', "They laughed until they cried. Then they ate the bakery cake. All of *it.*",
      A('mom', -1.6, 1.2, 'laugh', 'laughcry', ry=0.5, look={'shirt': '#3aa7c9'}), dad(1.6, 0.8, 'laugh', 'laughcry', ry=-0.5), milo(0, 2.6, 'laugh', 'joy'), o={**KITCHEN, 'night': True},
      fx=[FX('hearts', 0.3, x=.5, y=.45, r=220)])
st.sc('room', "And the volcano cake? Biscuit found it in the trash. He ate the whole thing in two bites. And then... he *burped* *smoke.*",
      P('dog', 0, 0, 1.2, rot=[0, -1.57, 0], tongue=True, wag=24), o={**KITCHEN, 'night': True}, cam=cam((0, 2.8, 6), (0, 2, 1.2), to=(0, 2.6, 5)), autoShots=False,
      fx=[FX('bubble', 0.7, pos=[0, 2.6, 1.6], text='*BURP*', size=46), FX('tint', 0.75, color='#888888', s=.2)])
st.sc('room', "Best birthday ever, Mom said. Dad already has a plan for next year. Mom already has the fire department on *speed* *dial.*",
      A('mom', -1.6, 1.2, 'idle', 'smug', ry=0.5, look={'shirt': '#3aa7c9'}), dad(1.6, 0.8, 'cheer', 'star', ry=-0.5), P('phone', -1, 3.6, 2, screen='#e0283a'), o={**KITCHEN, 'night': True},
      hud={0: H("NEXT YEAR'S EGGS:", "72", bg='#ffcd1f')})

st.save()
