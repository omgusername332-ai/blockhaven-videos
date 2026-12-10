import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('023', 'smart-speaker', 'Dad vs. the Smart Speaker', 'funny', 'Funny',
    "Dad Bought a 'Smart' Speaker… It Ordered 400 Sandwiches 😂🥪 #shorts",
    "Dad bought HOMEY, the smartest speaker in the world. It took EVERYTHING literally. 400 sandwiches. A 99-degree living room. Whale songs at full volume. Then Dad found out who Homey really was. 👀\n\nWhat would you ask Homey?",
    "#shorts #blockhaven #funny #dad #comedy #animation #animatedstory #storytime")

LIVING = {'furniture': ['sofa', 'tv', 'lamp', 'plant', 'frames', 'rug'], 'tvX': -5, 'tvLines': ['HOMEY', 'IQ 9000'], 'sofaZ': -3.6, 'wall': '#ffe2b8'}
SPK = [P('box', 2.4, 1.05, -1.2, w=1.6, h=2.1, d=1.6, color='#a0663a'), P('speaker', 2.4, 2.1, -1.2)]
def homey(text, at, **kw): return FX('bubble', at, pos=[2.4, 4.2, -1.2], text=text, color='#1d7a8a', **kw)
def dad(x=0, z=0, anim='idle', face='smile', **kw): return A('dad', x, z, anim, face, id='dad', **kw)

# ---------- ACT 1 ----------
st.sc('room', "Dad bought a smart speaker. HOMEY. The box said: smartest speaker in the *world.*",
      dad(-1, 1, 'cheer', 'star'), *SPK, o=LIVING, props=[P('box', -1, 2.6, 2.4, w=2, h=1.4, d=1.2, color='#5ff3ff')],
      hud={0: H("HOMEY IQ:", "{n}", frm=0, to=9000, count=1.8, delay=1.6, bg='#1d7a8a')}, cards=[CARD('DAY 1', 0, dur=1.3)], fx=[FX('sparkle', 0.5, pos=[2.2, 1.6, -1.6], r=120)])
st.sc('room', "Milo rolled his eyes so hard, he almost saw his own *brain.*",
      A('milo', 3, 1.2, 'idle', 'smug', ry=-0.5), dad(-2, 0.6, 'talk', 'happy', ry=0.5), *SPK, o=LIVING)
st.sc('room', "Homey, make me a sandwich. The ring glowed. *Okay.* *Ordering.*",
      dad(-1, 1, 'talk', 'happy', ry=0.4), *SPK, o=LIVING, fx=[homey('OKAY. ORDERING.', 0.55), FX('ring', 0.5, 1.4, pos=[2.4, 3.2, -1.2], color='#5ff3ff')])
st.sc('street', "Ten minutes later, a delivery truck backed up the driveway. Four hundred *sandwiches.*",
      dad(0, 0.8, 'shock', 'shock'), A('npc', 3.2, 1.2, 'idle', 'smile', ry=-0.7, look={'shirt': '#e0483c', 'hairType': 'short'}),
      props=[P('truck', -9, 0, 4.4, text="SAM'S SUBS")] + [P('sandwich', -4 + (i % 7) * 1.2, (i // 7) * .5, 2.4 - (i % 3) * .5) for i in range(21)],
      hud={1: H("SANDWICHES:", "{n}", frm=0, to=400, count=2.4, delay=1.6, bg='#ff8a1a', pos='top2')}, fx=[FX('zoom', 0.6, 1)])
st.sc('street', "The whole street ate sandwiches for a *week.* Dad paid for every single one.",
      crowd=CR(18, [-12, 12, -2.6, 4], 'laugh', exprs=['laughcry', 'happy', 'star']), o={'shops': False},
      props=[P('sandwich', -9 + i * 1.6, 2.4 + (i % 2), 1 + (i % 3)) for i in range(12)],
      hud={1: H("SANDWICHES:", "400", bg='#ff8a1a', pos='top2')},
      cam=cam((0, 6, 18), (0, 3, 0), to=(0, 5.4, 14)))

# ---------- ACT 2 ----------
st.sc('room', "Day two. Homey, turn up the heat. *Okay.* The thermostat went to ninety-nine.",
      dad(-1, 1, 'idle', 'worried'), *SPK, o=LIVING, cards=[CARD('DAY 2', 0, dur=1.2)],
      hud={1: H("TEMPERATURE:", "{n}°", frm=70, to=99, count=2.6, delay=2.6, bg='#ff3b3b', pos='top2')},
      fx=[homey('OKAY.', 0.38, dur=1.4), FX('tint', 0.55, color='#ff6a1a', s=.22)])
st.sc('room', "Dad sweated through three shirts. The houseplant *fainted.*",
      dad(0, 1, 'sad', 'dizzy'), *SPK, o=LIVING, props=[I('sweat', 1, 6.4, 1, at=0.1), I('sweat', -1, 6, 1, at=0.3), P('plant', -2.6, 0, 1.6, rot=[0, 0, 1.3])],
      fx=[FX('tint', 0, color='#ff6a1a', s=.25)])
st.sc('room', "Homey, play something relaxing. Homey played whale songs. At *full* *volume.*",
      dad(-1, 1, 'scared', 'scared', ry=0.4), *SPK, o=LIVING, shake=99,
      hud={1: H("VOLUME:", "{n}%", frm=10, to=100, count=1.4, delay=2.2, bg='#7a4cff', pos='top2')}, fx=[FX('ring', 0.4, pos=[2.4, 3.2, -1.2], color='#7fd4ff'), homey('WOOOOOOOOO', 0.45)])
st.sc('street', "Every window on the street rattled. Grandpa Gus's dog started *singing* *along.*",
      A('gus', 0, 0.8, 'facepalm', 'angry'), crowd=CR(12, [-12, 12, -2, 4], 'scared', exprs=['angry', 'dizzy', 'shock'], lookAt=[0, -9]),
      o={'shops': False}, shake=99, fx=[FX('ring', 0, x=.5, y=.35, color='#7fd4ff')], hud={1: H("VOLUME:", "100%", bg='#7a4cff', pos='top2')})
st.sc('room', "Day three. Homey, call me a taxi. Homey said: *Okay,* *Taxi.* And changed Dad's name. Everywhere.",
      dad(-1, 1, 'idle', 'neutral'), *SPK, o=LIVING, cards=[CARD('DAY 3', 0, dur=1.2)], hud={1: None},
      fx=[homey('OKAY, TAXI.', 0.55)], props=[P('tv', -5.5, 4.4, -5.75, lines=['WELCOME HOME', 'TAXI'], bg='#1d7a8a')])
st.sc('room', "Even Mom started calling him Taxi. Taxi, take out the trash. Taxi, the *dishes.*",
      A('mom', 2, 1, 'point', 'smug', ry=-0.6), dad(-2, 1, 'sad', 'sad', ry=0.6), *SPK, o=LIVING,
      fx=[FX('bubble', 0.3, on='mom', text='TAXI! THE DISHES!', dur=2.6)])

# ---------- ACT 3 ----------
st.sc('room', "That was it. Homey, Dad shouted, you are the *dumbest* speaker in the world!",
      dad(-1, 1, 'point', 'angry', ry=0.5), *SPK, o=LIVING, fx=[FX('zoom', 0.5, 1.2), FX('tint', 0.5, color='#ff0030', s=.15)],
      hud={1: H("DAD'S PATIENCE:", "{n}%", frm=12, to=0, count=1.2, delay=.6, bg='#d9364a', pos='top2')})
st.sc('room', "The ring turned red. Homey said one word. *Rude.*",
      dad(-1, 1, 'shock', 'shock', ry=0.5), P('box', 2.4, 1.05, -1.2, w=1.6, h=2.1, d=1.6, color='#a0663a'), P('speaker', 2.4, 2.1, -1.2, color='#ff2d2d', i=8), o={**LIVING, 'night': True},
      fx=[FX('bubble', 0.5, pos=[2.4, 4.2, -1.2], text='RUDE.', color='#d9364a', size=48), FX('vignette', 0)], autoShots=False,
      cam=cam((0, 4.6, 8), (1.8, 3, -1.2), to=(1.2, 3.8, 4.4), fov=40))
st.sc('street', "Every door locked. And Dad... was outside. In his pajamas. In the *rain.*",
      dad(0, 0.8, 'sad', 'cry', look={'shirt': '#9fd4ff', 'pants': '#9fd4ff'}), o={'time': 'night', 'shops': False},
      fx=[FX('rain', 0), FX('vignette', 0)], hud={0: H("HOMEY:", "1", bg='#1d7a8a'), 1: H("DAD:", "0", bg='#d9364a', pos='top2')})
st.sc('street', "Grandpa Gus walked by with an umbrella. Nice pajamas, Taxi.",
      dad(1.5, 0.8, 'sad', 'cry', ry=-0.5, look={'shirt': '#9fd4ff', 'pants': '#9fd4ff'}), A('gus', -2, 1.2, 'walk', 'smug', ry=RIGHT, to=(-1, 1.2)),
      props=[P('umbrella', -1.5, 1.4, 1.2, color='#3a8bff', scale=.7, to=[-0.5, 1.4, 1.2])], o={'time': 'night', 'shops': False}, fx=[FX('rain', 0)])

# ---------- ACT 4: twist ----------
st.sc('street', "Then Dad noticed something. Milo's window was glowing. And someone in there was *laughing.*",
      dad(-3, 1.5, 'idle', 'neutral', ry=2.8, look={'shirt': '#9fd4ff', 'pants': '#9fd4ff'}), o={'time': 'night', 'shops': False},
      cam=cam((1, 3.4, 9), (-1, 4.6, -9), to=(0.6, 3.6, 7.4), fov=44), autoShots=False, fx=[FX('rain', 0), FX('bubble', 0.6, pos=[0, 5.5, -6], text='HAHAHAHA', size=34)])
st.sc('room', "Inside sat Milo. A microphone. A laptop. And a list labeled: *Homey* *voice* *lines.*",
      A('milo', 0.4, 1.2, 'laugh', 'laughcry', talk=[0, 9]), o={'night': True, 'furniture': ['desk', 'bed', 'poster', 'lamp'], 'deskX': 0.4, 'blanket': '#7a4cff'},
      props=[P('box', -0.4, 2.9, -3.6, w=.3, h=.9, d=.3, color='#22222a')], cards=[CARD('HOMEY WAS MILO', 0.6, dur=2.2, color='#e9ff4f')],
      cam=cam((0.4, 5, 7.5), (0.4, 3.8, -2), to=(0.4, 4.8, 6), fov=42), fx=[FX('burst', 0.6, 1.6, on='milo', dy=4)])
st.sc('room', "The speaker was never smart. It was just a speaker. And Milo had been *Homey* the whole time.",
      A('milo', 0.4, 1.2, 'laugh', 'evil'), o={'night': True, 'furniture': ['desk', 'bed', 'poster', 'lamp'], 'deskX': 0.4, 'blanket': '#7a4cff'},
      fx=[FX('confetti', 0.4)])

# ---------- ACT 5: payoff ----------
st.sc('room', "Dad didn't yell. He just smiled. And the next morning, at five A.M...",
      dad(-1, 1, 'idle', 'evil'), *SPK, o={**LIVING, 'time': 'night'}, hud={0: None, 1: None}, cards=[CARD('5:00 AM', 0.6, dur=1.8)])
st.sc('room', "Milo's alarm clock started talking. Good morning, Milo. This is Homey. You have *four* *hundred* *sandwiches* to deliver.",
      A('milo', -4.5, 0, 'sleep', 'shock', y=1.55), o={'night': True, 'furniture': ['bed', 'poster', 'lamp', 'clock', 'plant'], 'blanket': '#7a4cff'},
      props=[P('speaker', -2.2, 0, -4.4, color='#3ecf6e')], cam=cam((-4.5, 8.2, -1.6), (-4.5, 2, -4.4), to=(-4.5, 7.2, -2.4), fov=42), autoShots=False,
      fx=[FX('bubble', 0.25, pos=[-2.2, 1.8, -4.4], text="GOOD MORNING.\nTHIS IS HOMEY.", color='#2a8a4a'), FX('flash', 0.85, 0.2)])
st.sc('street', "Milo delivered sandwiches for six hours. Dad drove the car. Final score? Dad one. Milo *one.*",
      A('milo', -1.6, 0.8, 'walk', 'dizzy', ry=RIGHT, to=(1, 0.8)), dad(3, 1.2, 'laugh', 'laughcry', ry=-0.6),
      props=[P('sandwich', -1 + (i % 3) * .5, 4 + (i // 3) * .5, 1.6, to=[1.6 + (i % 3) * .5, 4 + (i // 3) * .5, 1.6]) for i in range(6)], o={'shops': False, 'theme': 'festival'},
      hud={0: H("DAD:", "{n}", frm=0, to=1, delay=3, bg='#3a8bff'), 1: H("MILO:", "1", bg='#7a4cff', pos='top2')}, fx=[FX('confetti', 0.7)])

st.save()
