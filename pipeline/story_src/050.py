import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

# Engine v7 + per-character motion: every character has its own Roblox animation set (classic R6 / R15 / Rthro,
# retargeted) and a personality layer, so nobody walks or stands like a copy of somebody else.
# Superpower story. Running gag: I use my power to prank Rex... who turns out to have the bigger power.
st = Story('050', 'hold-your-breath', 'Hold Your Breath', 'action', 'Superpower',
    "I Can FREEZE TIME… But Only While I Hold My Breath 😮‍💨 #shorts",
    "I can freeze time, but only as long as I can hold my breath. I mostly use it to prank Rex. Then a bus came, my breath ran out… and time stayed frozen. 😳\n\nWhat would YOU do with 30 seconds of frozen time?",
    "#shorts #roblox #robloxstory #superpower #freezetime #plottwist #story #animation", voice='af_heart', speed=1.05, v=7)

ME = {'acc': [451221329], 'rShirt': 4047884046, 'rPants': 382537569, 'skin': '#f3c98f'}
THEO = {'acc': [376548738], 'rShirt': 382538059, 'rPants': 398635338, 'skin': '#8d5a3b'}
NOVA = {'acc': [2956239660], 'rShirt': 398634295, 'rPants': 398634487, 'skin': '#f1c9a5'}
REX = {'acc': [1772336109], 'rShirt': 398635081, 'rPants': 144076760, 'skin': '#e7b48b'}
MOM = {'acc': [376526888], 'rShirt': 4047886060, 'rPants': 382537950, 'skin': '#f3c98f'}
# each character: own animation set + personality
def me(x, z, anim='idle', face='smile', **kw): return A('kid', x, z, anim, face, id='me', style='r15', persona='confident', look={**ME, **kw.pop('look', {})}, **kw)
def theo(x, z, anim='idle', face='happy', **kw): return A('kid', x, z, anim, face, id='theo', style='classic', persona='hyper', scale=.9, look={**THEO, **kw.pop('look', {})}, **kw)
def nova(x, z, anim='idle', face='smug', **kw): return A('kid', x, z, anim, face, id='nova', style='rthro', persona='cool', look={**NOVA, **kw.pop('look', {})}, **kw)
def rex(x, z, anim='idle', face='smug', **kw): return A('kid', x, z, anim, face, id='rex', style='rthro', persona='tough', scale=1.08, look={**REX, **kw.pop('look', {})}, **kw)
def mom(x, z, anim='idle', face='happy', **kw): return A('mom', x, z, anim, face, id='mom', style='r15', persona='bubbly', look={**MOM, **kw.pop('look', {})}, **kw)

TOWN = lambda **o: {'houseCol': '#a9c4dd', 'colorShift': 0, 'lamps': False, **o}
LIV = lambda **o: {'room': 'living', 'wall': '#efe6d8', **o}
N = {'autoShots': False}
def F(tx, ty, tz, d, yaw=0.0, h=0.5, fov=40, push=.06, dy=0.0):
    fx, fz = math.sin(yaw), math.cos(yaw)
    return cam((tx + fx * d, ty + h, tz + fz * d), (tx, ty, tz), to=(tx + fx * d * (1 - push), ty + h + dy, tz + fz * d * (1 - push)), lookTo=(tx, ty + dy * .5, tz), fov=fov)
def SH(*pairs): return [{'at': a, 'cam': c} for a, c in pairs]
def FROZEN(at=0, ring=True):  # frozen-time look: colour drains, cold blue tint, a shock ring when it starts
    fx = [{'type': 'gray', 's': .5, 'at': at}, {'type': 'tint', 'color': '#5aa8ff', 's': .13, 'at': at}]
    if ring and at > 0: fx.append({'type': 'ring', 'at': at, 'dur': .7, 'color': '#cfe8ff'})
    return fx
BALL = lambda x, y, z, **kw: P('ball', x, y, z, r=.55, **kw)
BIRDS = [P('bird', -6, 9.5, 2, to=[8, 10.5, 1], color='#4aa3ff'), P('bird', -8, 10.5, 3, to=[6, 11.5, 2], color='#ff7a1a')]

# ---------- hook ----------
st.sc('town', "I can freeze time. The catch? It only works while I'm holding my *breath.*",
      me(0.4, 5.6, 'idle', 'smile', ry=0.2, unfrozen=True, at=[[1.9, 'lookaround', 'smug']]), theo(-3.2, 6.2, 'jump', 'joy', ry=0.6), BALL(-1.4, 5.2, 6.6, to=[-1.0, 7.2, 6.6]),
      *BIRDS, o=TOWN(), freezeAt=.4, fx=FROZEN(.4),
      shots=SH((0, F(-1.2, 3.6, 6.0, 12, .1, .6, fov=44)), (.6, F(0.4, 4.4, 5.6, 6.5, .3, .2, fov=40))), **N)
st.sc('home', "I found out on my twelfth birthday. I took a deep breath for the candles... and the flames just *froze.*",
      me(-0.8, 1.2, 'idle', 'shock', ry=.25, unfrozen=True), mom(2.6, 0.4, 'applaud', 'joy', ry=-.6), P('cake', -0.6, 1.35, -0.5, s=1.2), o=LIV(), freezeAt=.55, fx=FROZEN(.55),
      shots=SH((0, F(0.6, 3.4, 0.4, 11, 0, .8, fov=44)), (.5, cam((-0.4, 2.6, 3.2), (-0.6, 2.0, -0.5), to=(-0.5, 2.5, 2.6), fov=40))), **N)

# ---------- the running gag ----------
st.sc('town', "So obviously, I use it for important stuff. Like moving Rex's sandwich... one inch to the *left.*",
      rex(-1.0, 5.4, 'hold', 'happy', ry=.2, hold={'type': 'sandwich', 'off': [0, -2.0, .5]}), me(4.6, 6.8, 'walk', 'smug', to=(1.4, 5.9), toAt=[.0, .45], ryEnd=-1.4, unfrozen=True, at=[[2.6, 'point', 'smug']]),
      o=TOWN(), freezeAt=0, fx=FROZEN(0),
      shots=SH((0, F(1.0, 3.6, 5.6, 12, .15, .7, fov=44)), (.55, F(-1.0, 4.6, 5.4, 6.5, -.15, .1, fov=40))), **N)
st.sc('town', "Then I breathe out... and Rex bites *air.*",
      rex(-1.0, 5.4, 'hold', 'shock', ry=.5, at=[[1.0, 'headshake', 'shock']]), me(2.2, 6.6, 'laugh', 'joy', ry=-.6), o=TOWN(),
      shots=SH((0, F(-1.0, 4.7, 5.4, 6.5, .45, .2, fov=40)), (.5, F(0.6, 3.6, 6.0, 12, 0, .6, fov=44))), **N)
st.sc('town', "Every. Single. Day. And Rex just smiles... and takes another *bite.*",
      rex(-1.2, 5.6, 'hold', 'smug', ry=.3, hold={'type': 'sandwich', 'off': [0, -2.0, .5]}), me(1.8, 6.4, 'idle', 'smug', ry=-.5), o=TOWN(), freezeAt=.5, fx=FROZEN(.5),
      cam=F(0.3, 3.6, 6.0, 12, 0, .6, fov=44, push=.06), **N)
st.sc('town', "My record is thirty-two seconds. After that... my lungs start *burning.*",
      me(0.4, 5.6, 'idle', 'scared', ry=0.15, unfrozen=True), theo(-3.0, 6.6, 'walk', 'happy', ry=1.4), o=TOWN(), freezeAt=0, fx=FROZEN(0),
      cam=F(0.4, 4.5, 5.6, 7.5, .2, .2, fov=40, push=.12), **N)

# ---------- the incident ----------
st.sc('town', "But on Friday, Theo chased his soccer ball... right into the *street.*",
      theo(-2.0, 5.6, 'run', 'joy', to=(3.0, 12.6), toAt=[.15, .85], ryEnd=0.9), BALL(-0.6, .55, 6.6, to=[5.5, .55, 14.2], toAt=.1, toEnd=.7), me(-5.0, 5.4, 'idle', 'worried', ry=1.2),
      o=TOWN(), shots=SH((0, F(-1.0, 3.2, 8.0, 14, .35, 1.2, fov=46)), (.6, F(3.0, 3.6, 12.6, 9, .9, .6, fov=44))), **N)
st.sc('town', "And the bus was *not* stopping.",
      P('bus', -46, 0, 14.2, to=[-24, 0, 14.2]), theo(3.0, 12.6, 'idle', 'shock', ry=-1.4), o=TOWN(),
      cam=cam((10, 2.2, 16.5), (-12, 3.6, 11.4), to=(9.4, 2.2, 16.3), fov=44), **N)
st.sc('town', "So I froze *everything.*",
      me(-1.2, 6.4, 'idle', 'scared', ry=1.0, unfrozen=True, at=[[.4, 'cheer', 'shock']]), P('bus', -24, 0, 14.2, to=[-14, 0, 14.2]), theo(3.0, 12.6, 'idle', 'shock', ry=-1.4),
      o=TOWN(), freezeAt=.42, fx=FROZEN(.42),
      shots=SH((0, F(-1.2, 4.5, 6.4, 6.5, .9, .2, fov=40, push=.1)), (.42, cam((15, 4.5, 16.5), (-4, 2.5, 13.2), to=(14, 4.4, 16.4), fov=46))), **N)

# ---------- the rescue ----------
st.sc('town', "I grabbed Theo and pulled. But frozen people are heavy. Like... *really* heavy.",
      theo(3.0, 12.6, 'idle', 'shock', ry=-1.4), me(1.4, 11.8, 'push', 'scared', ry=1.2, unfrozen=True), P('bus', -14, 0, 14.2), o=TOWN(), freezeAt=0, fx=FROZEN(0),
      cam=F(2.2, 3.4, 12.2, 14, -.46, 1.0, fov=40, push=.12), **N)
st.sc('town', "Twenty. Thirty. My chest was on *fire.*",
      me(1.6, 11.8, 'kneel', 'cry', ry=.3, unfrozen=True), theo(3.0, 12.6, 'idle', 'shock', ry=-1.4), P('bus', -14, 0, 14.2), o=TOWN(), freezeAt=0, fx=FROZEN(0),
      cam=F(1.6, 2.7, 11.8, 5.5, 0, .4, fov=40, push=.12), **N)
st.sc('town', "And then... somebody grabbed Theo's other *arm.*",
      nova(11, 9.0, 'walk', 'smug', to=(4.6, 12.2), toAt=[.05, .8], ryEnd=-1.6, unfrozen=True), theo(3.0, 12.6, 'idle', 'shock', ry=-1.4), me(1.6, 11.8, 'kneel', 'shock', ry=1.2, unfrozen=True),
      P('bus', -14, 0, 14.2), o=TOWN(), freezeAt=0, fx=FROZEN(0),
      cam=cam((3.6, 3.8, 22), (3.6, 3.0, 11.5), to=(3.6, 3.7, 21), fov=46), **N)
st.sc('town', "The new girl. Nova. Walking around... in *my* frozen time.",
      nova(4.6, 12.2, 'idle', 'smug', ry=.1, unfrozen=True), theo(3.0, 12.6, 'idle', 'shock', ry=-1.4), P('bus', -14, 0, 14.2), o=TOWN(), freezeAt=0, fx=FROZEN(0),
      cam=F(4.6, 4.5, 12.2, 6.5, .35, .2, fov=40, push=.1), **N)
st.sc('town', "Together, we dragged him back to the *sidewalk.*",
      theo(3.0, 13.4, 'frozen', 'shock', ry=-1.4, to=(3.0, 9.2), toAt=[.05, .9], unfrozen=True, faceMove=False, noPush=True),
      me(0.5, 12.4, 'walk', 'scared', ry=3.14, to=(0.5, 8.2), toAt=[.05, .9], unfrozen=True, noPush=True), nova(5.5, 12.4, 'walk', 'smug', ry=3.14, to=(5.5, 8.2), toAt=[.05, .9], unfrozen=True, noPush=True),
      P('bus', -14, 0, 14.2), o=TOWN(), freezeAt=0, fx=FROZEN(0), noResolve=True,
      cam=cam((3.0, 7.5, 1.5), (3.0, 2.6, 11), to=(3.0, 7.3, 1.8), fov=54), **N)

# ---------- the twist ----------
st.sc('town', "I finally let my breath out... but the world *didn't* start again.",
      me(1.0, 8.8, 'idle', 'shock', ry=.3, unfrozen=True, at=[[1.2, 'lookaround', 'scared']]), nova(5.0, 8.6, 'idle', 'worried', ry=-.4, unfrozen=True), theo(3.0, 6.4, 'frozen', 'shock', ry=.2),
      P('bus', -14, 0, 14.2), *BIRDS, o=TOWN(), freezeAt=0, fx=FROZEN(0),
      shots=SH((0, F(1.0, 4.5, 8.8, 6.5, .1, .2, fov=40, push=.1)), (.5, cam((-8, 5.5, 22), (-2, 4, 12), to=(-7, 5.2, 21), fov=46))), **N)
st.sc('town', "Nova stared at me. \"Wait... that wasn't you? I can't stop time. I can only move when someone *else* freezes it.\"",
      nova(5.0, 8.6, 'talk', 'worried', ry=-.9, unfrozen=True), me(1.0, 8.8, 'listen', 'shock', ry=.9, unfrozen=True), theo(3.0, 6.4, 'frozen', 'shock', ry=.2),
      P('bus', -14, 0, 14.2), o=TOWN(), freezeAt=0, fx=FROZEN(0), speakAt=[[.2, 1, 'nova']],
      shots=SH((0, F(3.0, 3.8, 8.0, 13, 0, .7, fov=44)), (.3, F(5.0, 4.5, 8.6, 6.5, -.45, .2, fov=40))), **N)
st.sc('town', "So if it wasn't me... and it wasn't her... who was holding the whole world *still?*",
      rex(-6.0, 4.9, 'sit', 'neutral', y=.3, ry=0, unfrozen=True, noPush=True, at=[[2.6, 'sit', 'smug']]),
      P('bench', -6.0, 0, 4.4), me(1.0, 8.8, 'idle', 'scared', ry=-.9, unfrozen=True), nova(5.0, 8.6, 'idle', 'worried', ry=-1.0, unfrozen=True), theo(3.0, 6.4, 'frozen', 'shock', ry=.2),
      crowd=CR(6, [-16, -9, 4.0, 9.0], 'idle', anims=['walk', 'talk', 'idle', 'wave'], seed=7), o=TOWN(), freezeAt=0, fx=FROZEN(0),
      shots=SH((0, cam((-2, 4.6, 18), (-7, 3.4, 5.0), to=(-2.6, 4.4, 17), fov=44)), (.62, F(-6.0, 3.8, 5.0, 6, .5, .3, fov=40))), **N)
st.sc('town', "Rex. Eating his sandwich. \"Relax, hero. I froze it too. Mine lasts as long as my *sandwich.*\"",
      rex(-2.6, 5.6, 'talk', 'smug', ry=.6, unfrozen=True, hold={'type': 'sandwich', 'off': [0, -2.0, .5]}), me(0.6, 6.4, 'listen', 'shock', ry=-1.1, unfrozen=True), nova(3.2, 6.2, 'listen', 'shock', ry=-1.2, unfrozen=True),
      o=TOWN(), freezeAt=0, fx=FROZEN(0), speakAt=[[.18, 1, 'rex']],
      shots=SH((0, F(-2.6, 4.9, 5.6, 6.8, .3, .2, fov=40)), (.55, F(0.3, 3.8, 6.0, 13, .1, .7, fov=44))), **N)
st.sc('town', "Rex. The kid I prank every single day... was the one who saved *Theo.*",
      me(0.4, 6.4, 'idle', 'shock', ry=-.6, unfrozen=True), rex(-2.6, 5.6, 'armscross', 'smug', ry=.6, unfrozen=True), nova(3.2, 6.2, 'laugh', 'joy', ry=-.6, unfrozen=True),
      o=TOWN(), freezeAt=0, fx=FROZEN(0), cam=F(0.4, 4.5, 6.4, 6.5, -.3, .2, fov=40, push=.12), **N)
st.sc('town', "He cracked his knuckles. \"So... about my *sandwich.*\"",
      rex(-2.4, 5.8, 'walk', 'smug', to=(-1.0, 6.0), toAt=[.0, .4], ryEnd=1.2, unfrozen=True, at=[[1.6, 'armscross', 'smug']]), me(1.4, 6.4, 'idle', 'scared', ry=-.6, unfrozen=True),
      P('bus', -40, 0, 14.2, to=[30, 0, 14.2], toAt=.55, toEnd=1), o=TOWN(), freezeAt=0, unfreezeAt=.55, fx=[{'type': 'gray', 's': .5, 'at': 0, 'dur': .55}, {'type': 'tint', 'color': '#5aa8ff', 's': .13, 'at': 0, 'dur': .55}],
      speakAt=[[.3, 1, 'rex']], shots=SH((0, F(-0.2, 3.8, 6.1, 11, .1, .7, fov=44)), (.5, F(1.4, 4.5, 6.4, 6, .25, .2, fov=40))), **N)

st.save()
