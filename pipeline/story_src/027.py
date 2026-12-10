import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('027', 'mirror-delay', 'The Mirror Delay', 'spooky', 'Scary',
    "Her Reflection Was 1 Second Late… Then 2… Then It Stopped Copying Her 😨🪞 #shorts",
    "Pia's new mirror had a delay. One second on Monday. Two on Tuesday. By Thursday, her reflection didn't copy her at all. And on Saturday morning, everything was perfectly normal… a little TOO normal. 👀\n\nWould you keep the mirror?",
    "#shorts #blockhaven #scary #horrorstory #creepy #mirror #animation #animatedstory")

ROOM = {'furniture': ['bed', 'rug', 'lamp', 'plant'], 'blanket': '#ff5fa2', 'wall': '#e0d0f5', 'bedX': 5}
NIGHT = {**ROOM, 'night': True}
MZ = -2.2
MIR = P('mirror', 0, 0, MZ)
def pia(z=1.2, anim='idle', face='smile', at=None, **kw): return A('pia', 0, z, anim, face, ry=BACK, at=at, noClose=True, **kw)
def refl(z=None, anim='idle', face='smile', at=None, ry=0, **kw):
    return A('pia', 0, 2 * MZ - 1.2 if z is None else z, anim, face, ry=ry, at=at, id='refl', **kw)
OVER = cam((4.2, 5.6, 6.4), (-0.4, 4.6, -5.4), to=(3.8, 5.4, 5.6), fov=40)
FACE = cam((0, 5, 0.6), (0, 4.8, -5.4), to=(0, 5, -0.2), fov=38)
def DELAY(v, frm=None, to=None, **kw):
    if frm is not None: return {0: H("MIRROR DELAY:", "{n}" + v, frm=frm, to=to, bg='#5a4a8a', **kw)}
    return {0: H("MIRROR DELAY:", v, bg='#5a4a8a', **kw)}

# ---------- ACT 1 ----------
st.sc('room', "Grandpa Gus found the mirror at a yard sale. Gold frame. One dollar. He gave it to Pia for her *birthday.*",
      A('gus', -2.6, 1.2, 'talk', 'joy', ry=0.6), A('pia', 2.4, 1.4, 'cheer', 'star', ry=-0.6), MIR, o=ROOM, cam=cam((0, 5.4, 12), (0, 4, -1), to=(0, 5, 9.5)),
      props=[P('sign', 3.6, 0, MZ + 0.6, lines=['$1'], w=0.9, h=0.6, lift=1.4, bg='#fff6dc', ink='#d9364a')])
st.sc('room', "That night, Pia waved at her reflection. And her reflection waved back. One second *later.*",
      pia(at=[[1.2, 'wave', 'happy'], [3.6, 'idle', 'worried']]), refl(at=[[2.2, 'wave', 'happy'], [4.6, 'idle', 'smile']]), MIR, o=NIGHT, cam=OVER, autoShots=False,
      hud=DELAY(' SEC', 0, 1, count=.4, delay=2.2), cards=[CARD('MONDAY', 0, dur=1.2)], fx=[FX('vignette', 0)])
st.sc('room', "She blinked. It blinked... after. She jumped. It jumped... *after.*",
      pia(at=[[0.8, 'shock', 'shock'], [2, 'idle', 'worried']]), refl(at=[[1.8, 'shock', 'shock'], [3, 'idle', 'smile']]), MIR, o=NIGHT,
      shots=[{'at': 0, 'cam': OVER}, {'at': .5, 'cam': FACE}], fx=[FX('vignette', 0)])
st.sc('room', "Tuesday, two seconds. Wednesday, *four.*",
      pia(at=[[0.4, 'wave', 'scared']]), refl(at=[[2.4, 'wave', 'smile'], [4, 'idle', 'smug']]), MIR, o=NIGHT, cam=OVER, autoShots=False,
      hud=DELAY(' SEC', 1, 4, count=2.4, delay=.4), cards=[CARD('TUESDAY', 0, dur=1.1), CARD('WEDNESDAY', 1.5, dur=1.2)], fx=[FX('vignette', 0)])
st.sc('room', "She showed Milo. But when Milo looked, the mirror was perfectly *normal.*",
      A('milo', 1.6, 1.2, 'idle', 'neutral', ry=BACK - 0.3, noClose=True), pia(z=1.6, anim='point', face='worried'), A('milo', -1.6 * -1, 2 * MZ - 1.2, 'idle', 'neutral', ry=0.3),
      refl(z=2 * MZ - 1.6, anim='point', face='worried'), MIR, o=ROOM, cam=cam((5, 5.6, 7), (-0.6, 4.4, -5), to=(4.6, 5.4, 6), fov=44), autoShots=False,
      fx=[FX('bubble', 0.55, pos=[1.6, 6.6, 1.2], text="LOOKS NORMAL TO ME.", dur=2.4)])
st.sc('room', "It only did it when she was *alone.*",
      pia(face='scared'), refl(face='evil'), MIR, o=NIGHT, cam=FACE, autoShots=False, fx=[FX('vignette', 0), FX('glitch', 0.6, 0.5)])

# ---------- ACT 2 ----------
st.sc('room', "Thursday, Pia stood in front of the mirror and waved. And her reflection... didn't move at *all.*",
      pia(at=[[0.6, 'wave', 'worried'], [3.4, 'scared', 'scared']]), refl(face='neutral'), MIR, o=NIGHT, cam=OVER, autoShots=False,
      hud=DELAY('∞'), cards=[CARD('THURSDAY', 0, dur=1.2)], fx=[FX('vignette', 0)])
st.sc('room', "It just stared at her. Then, slowly... it *smiled.*",
      refl(face='neutral', at=[[2.4, 'idle', 'creepy']]), MIR, o=NIGHT, cam=FACE, autoShots=False, fx=[FX('vignette', 0), FX('flash', 0.62, 0.2, color='#ff0030')])
st.sc('room', "Pia threw a blanket over the mirror. But all night long, she heard it. *Tap.* *Tap.* *Tap.* From the inside.",
      A('pia', 5, -2, 'sleep', 'scared', y=1.55), P('box', 0, 3.6, MZ, w=4.2, h=6.8, d=.5, color='#ff5fa2'), o=NIGHT,
      cam=cam((3, 6, 6), (1, 3.6, MZ), to=(2.6, 5.6, 5)), autoShots=False, shake=0,
      fx=[FX('bubble', 0.55, pos=[0, 5, MZ], text='tap.', dur=.8), FX('bubble', 0.7, pos=[0.6, 4.4, MZ], text='tap.', dur=.8), FX('bubble', 0.85, pos=[-0.4, 3.6, MZ], text='TAP.'), FX('vignette', 0)])

# ---------- ACT 3 ----------
st.sc('park', "Friday, she ran to Grandpa Gus. Where did that mirror *come* *from?*",
      A('gus', -1.4, -2.4, 'sit', 'worried', y=0.2), A('pia', 1.8, -1.4, 'talk', 'scared', ry=-0.6), P('bench', -1.4, 0, -2.9), o={'time': 'afternoon'},
      cards=[CARD('FRIDAY', 0, dur=1.2)])
st.sc('park', "Gus went pale. The lady at the sale said it belonged to a girl. A girl who went missing fifty years ago. And she was *never* *found.*",
      A('gus', -1.4, -2.4, 'sit', 'scared', y=0.2, talk=[0, 6]), A('pia', 1.8, -1.4, 'idle', 'shock', ry=-0.6), P('bench', -1.4, 0, -2.9), o={'time': 'sunset'},
      fx=[FX('vignette', 0.4), FX('tint', 0.6, color='#3a2aff', s=.15)])
st.sc('room', "Pia ran home to get rid of it. But when she pulled off the blanket... the reflection was standing *closer.*",
      pia(z=1.2, anim='scared', face='scared'), refl(z=-3.4, face='creepy'), MIR, P('box', 2.6, 0.3, 0.4, w=4.2, h=.4, d=2, color='#ff5fa2'), o=NIGHT, cam=OVER, autoShots=False,
      fx=[FX('zoom', 0.7, 1), FX('vignette', 0)])
st.sc('room', "And it put its hand on the glass. From the *other* *side.*",
      refl(z=-3.2, anim='point', face='creepy'), MIR, o=NIGHT, cam=FACE, autoShots=False, fx=[FX('glitch', 0.4, 0.8), FX('vignette', 0)])
st.sc('room', "Then the lights went out.",
      o={**NIGHT, 'bare': True}, cam=FACE, autoShots=False, fx=[FX('fade', 0.1, 1.2, out=True), FX('flash', 0, 0.2)])

# ---------- ACT 4: twist ----------
st.sc('room', "Saturday morning, Pia came down for breakfast. Smiling. Humming. Perfectly *normal.*",
      A('pia', 1.6, 1.2, 'idle', 'smile', ry=-0.5), A('mom', -1.8, 0.8, 'talk', 'happy', ry=0.5), o={'furniture': ['counter', 'fridge', 'plant', 'frames'], 'counterZ': -3.6, 'wall': '#fff1c9'},
      cards=[CARD('SATURDAY', 0, dur=1.2)], hud=DELAY('0.0 SEC'))
st.sc('room', "Want pancakes, sweetie? Yes please, Pia said. One second *before* Mom asked.",
      A('pia', 1.6, 1.2, 'talk', 'smile', ry=-0.5, id='pia2'), A('mom', -1.8, 0.8, 'talk', 'neutral', ry=0.5, at=[[2.6, 'idle', 'shock']]),
      o={'furniture': ['counter', 'fridge', 'plant', 'frames'], 'counterZ': -3.6, 'wall': '#fff1c9'},
      fx=[FX('bubble', 0.08, on='pia2', text='YES PLEASE.', dur=1.4), FX('bubble', 0.3, on='mom', text='WANT PANCAKES?', dur=1.4)],
      hud=DELAY(' SEC', 0, -1, delay=2.4, count=.4))
st.sc('room', "Mom laughed it off. But upstairs, in the bedroom, behind the glass of an old gold mirror...",
      MIR, o=ROOM, cam=cam((0, 5, 11), (0, 4, MZ), to=(0, 4.8, 8), fov=42), autoShots=False, fx=[FX('vignette', 0.3)])
st.sc('room', "the *real* Pia was pounding on the glass. Screaming. And nobody could *hear* her.",
      refl(z=-3.2, anim='scared', face='cry'), MIR, o=ROOM, cam=FACE, autoShots=False, shake=99,
      fx=[FX('bubble', 0.3, pos=[0, 6.4, MZ], text='LET ME OUT!!', color='#d9364a', size=44), FX('vignette', 0)])
st.sc('room', "Gus still has one question. How many girls are in that mirror now? Comment your *guess.*",
      MIR, P('sparkles', 0, 1, MZ - 1, r=1.8, color='#cfe8ff'), o=NIGHT, cam=cam((0, 5, 7), (0, 4.4, MZ), to=(0, 4.8, 3.6), fov=42), autoShots=False,
      hud=DELAY('???'), fx=[FX('vignette', 0), FX('glitch', 0.7, 0.6)])

st.save()
