import sys, os, math; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

# Engine v7: v6 look + inertial pose blending (full-strength Roblox anims, smooth switches), trapezoid walk speed,
# smooth turning, listeners look at the speaker, no zoom-pop on cuts.
# Original supernatural story. Running gag: Lily's purple crayon puppy (wobbly, 'by lily') tags along in every scene.
st = Story('049', 'crayon-door', 'The Crayon Door', 'spooky', 'Supernatural',
    "Everything My Sister Draws Becomes REAL… Then She Drew a Door 🖍️ #shorts",
    "Everything my little sister draws becomes real. A puppy. A cake. A rainbow. Then one night she had a nightmare… and drew a door on my wall. 🖍️🚪\n\nWhat would YOU draw?",
    "#shorts #roblox #robloxstory #supernatural #scary #crayon #monster #story #plottwist", voice='af_heart', speed=1.05, v=7)

ME = {'acc': [451221329], 'rShirt': 4047884046, 'rPants': 382537569, 'skin': '#f3c98f'}
LILY = {'acc': [376526888], 'rShirt': 3670737444, 'rPants': 398633812, 'skin': '#f3c98f'}
MOM = {'acc': [2956239660], 'rShirt': 4047886060, 'rPants': 382537950, 'skin': '#f1c9a5'}
def me(x, z, anim='idle', face='smile', **kw): return A('kid', x, z, anim, face, id='me', look={**ME, **kw.pop('look', {})}, **kw)
def lily(x, z, anim='idle', face='happy', **kw): return A('kid', x, z, anim, face, id='lily', scale=.78, look={**LILY, **kw.pop('look', {})}, **kw)
def mom(x, z, anim='idle', face='smile', **kw): return A('mom', x, z, anim, face, id='mom', look={**MOM, **kw.pop('look', {})}, **kw)
def pup(x, z, ry=0, y=0, **kw): return P('dog', x, y, z, color='#a46ae0', snout='#c9a0f0', ear='#7a3ac0', s=.62, rot=[0, ry, 0], **kw)

BED = lambda **o: {'room': 'bedroom', 'wall': '#dfe6ee', 'blanket': '#3a5a8a', 'bedX': -4.5, **o}
LIV = lambda **o: {'room': 'living', 'wall': '#efe6d8', **o}
TOWN = lambda **o: {'houseCol': '#a9c4dd', 'colorShift': 0, **o}
DOOR = lambda **kw: P('crayondoor', 1.2, 0, -6.47, **kw)
N = {'autoShots': False}
def F(tx, ty, tz, d, yaw=0.0, h=0.5, fov=40, push=.06, dy=0.0):
    fx, fz = math.sin(yaw), math.cos(yaw)
    return cam((tx + fx * d, ty + h, tz + fz * d), (tx, ty, tz), to=(tx + fx * d * (1 - push), ty + h + dy, tz + fz * d * (1 - push)), lookTo=(tx, ty + dy * .5, tz), fov=fov)
def SH(*pairs): return [{'at': a, 'cam': c} for a, c in pairs]
GRAY = lambda s0=0, s1=.9, ramp=1: {'type': 'gray', 's0': s0, 's1': s1, 'ramp': ramp, 'at': 0}
GRAYS = lambda s=.88: {'type': 'gray', 's': s, 'at': 0}
INBED = dict(anim='sit', y=1.05, ry=0)

# ---------- hook: the premise in the first line ----------
st.sc('home', "Everything my little sister draws becomes *real.* And last night... she drew a door on my *wall.*",
      me(-4.5, -4.6, 'sit', 'scared', y=1.05), pup(-2.2, -1.8, ry=.3), DOOR(openAt=.62, openTo=.55, power=45), o=BED(night=True),
      shots=SH((0, F(1.2, 3.0, -6.4, 7.0, .05, .6, fov=44, push=.12)), (.55, F(-4.5, 4.6, -4.6, 4.2, .55, .2, fov=40))), **N)

# ---------- setup: three quick wonders ----------
st.sc('home', "It started Monday. She drew a purple puppy... and in the morning, it was licking my *face.*",
      me(-4.5, -4.6, 'sit', 'shock', y=1.05), pup(-4.1, -2.4, ry=3.14 * .5 + 1.2, y=1.9, tail=True), lily(0.6, -0.4, 'cheer', 'joy', ry=-0.9),
      P('drawing', 0.9, 4.6, -6.38, kind='dog'), o=BED(),
      shots=SH((0, F(-3.4, 3.6, -3.8, 9.5, .35, .8, fov=44)), (.55, F(-4.2, 3.9, -3.8, 4.4, .7, .3, fov=40))), **N)
st.sc('home', "Tuesday, a cake. We ate it for *breakfast.*",
      lily(-1.0, -0.2, 'laugh', 'joy', ry=.3), me(1.6, -0.4, 'idle', 'happy', ry=-.4), P('cake', -0.6, 1.35, -0.6, s=1.1), pup(3.4, 1.4, ry=-2.2, tail=True), o=LIV(),
      cam=F(0.2, 3.2, -0.4, 8.5, 0, .8, fov=44, push=.08), **N)
st.sc('town', "Wednesday, a rainbow over *only* our house.",
      mom(-1.2, 4.6, 'think', 'worried', ry=3.14), me(1.4, 4.8, 'point', 'happy', ry=3.0), P('rainbow', 0, 6, -9, r=13), o=TOWN(),
      cam=cam((3, 3.6, 16), (0, 9, -6), to=(2.4, 3.4, 13), lookTo=(0, 10, -6), fov=46), **N)
st.sc('home', "So I made her promise: only *nice* drawings. Because when Lily gets scared... things go *wrong.*",
      me(-1.2, 0.0, 'talk', 'smile', ry=.9), lily(1.4, 0.2, 'nod', 'happy', ry=-1.2), pup(0.2, 2.6, ry=3.1), o=BED(),
      shots=SH((0, F(0.1, 3.4, 0.1, 9, 0, .6, fov=44)), (.45, F(-1.2, 4.6, 0.0, 4.0, .75, .2, fov=40))), **N)

# ---------- the inciting nightmare ----------
st.sc('home', "And Lily is scared of the dark. So Thursday, when the power went out... she drew in her *sleep.*",
      lily(1.2, -5.2, 'tinker', 'sad', ry=3.14, hold={'type': 'crayon', 'col': '#ff8a1e', 'off': [0, -2.0, .5]}), me(-4.5, -4.8, 'sleep', 'neutral', y=1.6), pup(-2.2, -1.8, ry=.3),
      DOOR(open=0), o=BED(night=True, lampOn=False),
      shots=SH((0, cam((6.5, 4.6, 1.5), (0.6, 3.4, -5.6), to=(5.6, 4.4, 0.6), fov=44)), (.55, F(1.2, 3.2, -5.2, 3.6, 1.2, .6, fov=40))), **N)
st.sc('home', "A door. Right on my wall. At midnight... it *opened.*",
      me(-4.5, -4.6, 'sit', 'shock', y=1.05, ry=.35), pup(-2.2, -1.8, ry=.3), DOOR(openAt=.45, power=55), o=BED(night=True),
      shots=SH((0, F(1.2, 3.0, -6.4, 7.5, -.15, .4, fov=44, push=.1)), (.62, F(-4.5, 4.6, -4.6, 3.8, .6, .2, fov=38))), shake=.0, **N)
st.sc('home', "And something crawled *out.*",
      P('scribble', 1.2, 0, -6.2, h=7.2, w=3.0, to=[1.2, 0, -3.4], toAt=0, toEnd=.9, crouch=.8), pup(-2.6, -2.2, ry=.2), DOOR(open=1, power=55), me(-4.5, -4.6, 'sit', 'scared', y=1.05, ry=.6),
      o=BED(night=True), cam=cam((2.2, 1.3, 3.8), (1.2, 4.4, -4.2), to=(2.0, 1.2, 3.2), fov=48), **N)
st.sc('home', "It was nine feet tall... and made of black *crayon.*",
      P('scribble', 1.2, 0, -3.4, h=8.6, w=3.2), DOOR(open=1, power=55), pup(-2.6, -2.2, ry=.2), me(-4.5, -4.6, 'sit', 'scared', y=1.05, ry=.6),
      o=BED(night=True), cam=cam((1.0, 0.9, 2.6), (1.2, 6.8, -3.4), to=(0.9, 0.9, 2.2), lookTo=(1.2, 7.0, -3.4), fov=56), **N)

# ---------- escalation: the color drain ----------
st.sc('home', "Everything it touched lost its color. The rug. The walls. Even the *puppy.*",
      P('scribble', 0.4, 0, -1.8, h=8.6, w=3.2, reach=True), pup(-1.6, 1.6, ry=-.6, tail=True), me(-4.5, -4.6, 'sit', 'scared', y=1.05, ry=.6), DOOR(open=1, power=55),
      o=BED(night=True, lampOn=True), fx=[GRAY(0, .92, .8)], cam=F(-0.6, 3.0, -1.0, 10, -.3, .9, fov=46, push=.1), **N)
st.sc('town', "By two in the morning, half our street was gray. And it was heading for *Mom.*",
      P('scribble', 4, 0, 10, h=16, w=6, to=[-2, 0, 11], toAt=0, toEnd=1), mom(-7.5, 12.5, 'scared', 'scared', ry=1.2), o=TOWN(night=True), fx=[GRAYS(.9)],
      cam=cam((10, 3, 32), (0, 9, 8), to=(8, 3.2, 28), lookTo=(-4, 9, 9), fov=48), **N)

# ---------- the dilemma ----------
st.sc('home', "\"Lily! Draw something to *fight* it! A sword! A dragon! *Anything!*\"",
      me(-0.8, 0.2, 'talk', 'scared', ry=1.0), lily(1.6, 0.4, 'scared', 'scared', ry=-1.1), pup(0.4, 2.4, ry=3.1), o=LIV(night=True, lampOn=True), fx=[GRAYS(.6)],
      speakAt=[[0, 1, 'me']], shots=SH((0, F(-0.8, 4.6, 0.2, 4.2, .8, .2, fov=40)), (.55, F(0.4, 3.6, 0.3, 8.5, -.15, .5, fov=44))), **N)
st.sc('home', "But she just cried. \"I can't! When I'm scared, everything I draw comes out *scary!*\"",
      lily(1.6, 0.4, 'cry', 'cry', ry=-1.1), me(-0.8, 0.2, 'listen', 'worried', ry=1.0), pup(0.4, 2.4, ry=3.1), o=LIV(night=True, lampOn=True), fx=[GRAYS(.6)],
      speakAt=[[.25, 1, 'lily']], shots=SH((0, F(1.6, 3.7, 0.4, 3.8, -.75, .2, fov=40)), (.6, F(0.4, 3.6, 0.3, 8.5, .2, .5, fov=44))), **N)

# ---------- the clue ----------
st.sc('town', "Then I noticed something weird. It wasn't *chasing* the lights...",
      P('scribble', 3.4, 0, 6.4, h=9, w=3.6, crouch=.7, shiver=True), me(-5.6, 11.4, 'walk', 'worried', to=(-1.6, 9.4), toAt=[0, .75], ry=2.3, hold={'type': 'flashlight', 'off': [0, -2.0, .4], 'power': 30}), pup(-4.2, 12.4, ry=2.4),
      o=TOWN(night=True, lamps=True), fx=[GRAYS(.6)], cam=cam((-7, 4.6, 19), (1.6, 4.0, 7), to=(-6, 4.4, 17), fov=46), **N)
st.sc('town', "It was *hiding* under them. Shaking. It was scared of the *dark.*",
      P('scribble', 3.4, 0, 6.4, h=9, w=3.6, crouch=.7, shiver=True, float=.2), o=TOWN(night=True, lamps=True), fx=[GRAYS(.6)],
      cam=cam((1.0, 2.2, 13.5), (3.4, 4.6, 6.4), to=(1.4, 2.4, 12.4), fov=44), **N)
st.sc('town', "Lily... it's scared of the dark. Just like *you.*",
      me(-1.6, 9.4, 'talk', 'worried', ry=.0), lily(0.6, 9.8, 'listen', 'sad', ry=-1.2), pup(-0.4, 11.4, ry=3.1), o=TOWN(night=True, lamps=True), fx=[GRAYS(.6)],
      speakAt=[[0, 1, 'me']], shots=SH((0, F(-0.5, 3.8, 9.6, 9, .25, .5, fov=44)), (.5, F(-1.6, 4.6, 9.4, 4, .7, .2, fov=40))), **N)

# ---------- the clever fix ----------
st.sc('town', "So I didn't ask for a sword. I just held the flashlight... and for the first time, her hand stopped *shaking.*",
      lily(1.8, 8.0, 'tinker', 'worried', ry=2.6, hold={'type': 'crayon', 'col': '#ffe11e', 'off': [0, -2.0, .5]}),
      me(-0.2, 8.8, 'hold', 'smile', ry=2.2, hold={'type': 'flashlight', 'off': [0, -2.0, .4], 'power': 40}),
      P('scribble', 3.4, 0, 4.0, h=9, w=3.6, crouch=.7, shiver=True, float=.2), o=TOWN(night=True, lamps=True), fx=[GRAYS(.6)],
      shots=SH((0, F(1.0, 3.4, 8.4, 9, -.35, .7, fov=44)), (.55, F(1.8, 3.6, 8.0, 3.6, -.3, .3, fov=40))), **N)
st.sc('town', "And this time, she drew it... a *nightlight.*",
      P('nightlight', 2.8, 4.6, 5.6, r=.5, i=30, range=16, show=[.45, 1.01]), P('scribble', 3.4, 0, 4.0, h=9, w=3.6, crouch=.8, float=.2),
      lily(1.8, 8.0, 'point', 'happy', ry=2.6), o=TOWN(night=True, lamps=True), fx=[GRAY(.8, .55, .6)],
      cam=cam((0.6, 3.2, 12.5), (3.0, 4.6, 4.6), to=(0.9, 3.4, 11.5), fov=46), **N)
st.sc('town', "And the nine-foot monster... shrank into a scribble the size of a *kitten.*",
      P('scribble', 3.4, 0, 4.0, h=9, w=3.6, shrinkAt=.4, shrinkTo=.13, shrinkDur=.25), P('nightlight', 2.8, 4.6, 5.6, r=.5, i=30, range=16),
      lily(1.8, 8.0, 'cheer', 'joy', ry=2.6), o=TOWN(night=True, lamps=True), fx=[GRAY(.55, 0, .9)],
      cam=cam((1.8, 2.0, 13.0), (3.2, 2.4, 4.2), to=(2.3, 1.6, 9.5), lookTo=(3.3, 1.0, 4.2), fov=44), **N)
st.sc('town', "And all the color came rushing *back.*",
      lily(0.6, 4.2, 'cheer', 'joy', ry=0.2), me(-1.8, 4.4, 'cheer', 'joy', ry=0.4), pup(1.8, 5.8, ry=-.4, tail=True), P('nightlight', 2.6, 4.2, 4.2, r=.35, i=10),
      o=TOWN(), fx=[GRAY(.9, 0, .7)], cam=cam((-0.2, 4.2, 15), (0, 3.6, 3), to=(-6, 12, 30), lookTo=(0, 4, -2), fov=44), **N)

# ---------- meaning + gag payoff ----------
st.sc('home', "Turns out, Lily's monsters were never evil. They were just as scared as *she* was.",
      lily(-0.6, -0.6, 'idle', 'happy', ry=.4), P('scribble', 0.8, 0, -0.6, h=8.6, w=3.2, s=.14, float=.3), P('nightlight', 0.8, 1.6, -0.2, r=.18, i=6), pup(2.4, 0.8, ry=-1.4, tail=True),
      o=BED(), cam=F(0.4, 1.6, -0.4, 6.5, 0, 1.0, fov=42, push=.1), **N)
st.sc('home', "Now it sleeps under Lily's bed. It's only scared of two things: vacuums... and the purple *puppy.*",
      lily(-1.6, -0.4, 'laugh', 'joy', ry=.6), P('scribble', 1.0, 0, -1.2, h=8.6, w=3.2, s=.14, float=.3, shiver=True), pup(3.0, 0.6, ry=-1.9, tail=True), me(-3.6, 0.8, 'laugh', 'joy', ry=.8),
      o=BED(), cam=F(0.4, 2.0, -0.4, 9, 0.1, 1.2, fov=44, push=.08), **N)

# ---------- cliffhanger loop back to the hook ----------
st.sc('home', "But that crayon door is still on my wall. And tonight... somebody *knocked.*",
      me(-4.5, -4.6, 'sit', 'worried', y=1.05, ry=.4), pup(-2.2, -1.8, ry=.3), DOOR(open=0), o=BED(night=True),
      shots=SH((0, F(-1.4, 3.6, -4.8, 8.5, .3, .6, fov=44)), (.62, F(1.2, 3.0, -6.4, 6.5, 0, .3, fov=44, push=.12))), shake=0, **N)
st.sc('home', "Three times. From the *other* *side.*",
      DOOR(openAt=.55, openTo=.3, openDur=.2, power=40, light='#ff5a5a'), P('eyes', 2.1, 3.5, -6.38, s=1.1, show=[.62, 1.01]), me(-4.5, -4.6, 'sit', 'shock', y=1.05, ry=.6), pup(-2.2, -1.8, ry=.3),
      o=BED(night=True), fx=[{'type': 'flash', 'at': .55, 'dur': .25, 'color': '#ffffff', 'a': .5}],
      cam=cam((1.6, 3.4, -0.6), (1.4, 3.2, -6.4), to=(1.5, 3.4, -2.2), fov=40), **N)

# ---------- camera pass (9:16 is narrow: faces ~6.5 studs, two-shots ~10-12) ----------
S = st.scenes
S[0]['shots'] = SH((0, cam((5.5, 5.6, 6.5), (-1.4, 3.0, -4.6), to=(4.6, 5.3, 5.2), fov=46)), (.5, F(1.2, 2.9, -6.4, 9.5, -.3, .5, fov=44, push=.1)))
S[1]['shots'] = SH((0, F(-2.6, 3.4, -3.2, 11, .4, 1.0, fov=44)), (.55, F(-4.4, 4.2, -4.0, 6.5, .7, .2, fov=40)))
S[2]['cam'] = F(0.2, 3.2, -0.4, 9.5, 0, 2.0, fov=44, push=.08)
S[4]['shots'] = SH((0, F(0.1, 3.4, 0.1, 10, 0, .6, fov=44)), (.45, F(-1.0, 4.5, 0.0, 6.5, .8, .2, fov=40)))
S[5]['shots'] = SH((0, cam((6.5, 4.2, -2.4), (0.6, 3.0, -5.6), to=(6.0, 4.1, -2.9), fov=44)), (.55, cam((3.6, 3.4, -3.6), (1.2, 2.9, -5.8), to=(3.3, 3.4, -3.9), fov=40)))
S[6]['shots'] = SH((0, F(1.2, 2.9, -6.4, 9.5, -.2, .4, fov=44, push=.1)), (.62, F(-4.4, 4.2, -4.4, 6.5, .6, .2, fov=40)))
S[7]['cam'] = cam((6.5, 3.6, 6.5), (-1.2, 3.6, -4.2), to=(6.0, 3.5, 5.8), fov=50)
S[8]['cam'] = cam((4.2, 1.2, 5.2), (1.2, 5.8, -3.4), to=(4.0, 1.2, 4.6), lookTo=(1.2, 6.0, -3.4), fov=54)
S[10]['fx'] = [GRAYS(.75)]
S[11]['shots'] = SH((0, F(-0.8, 4.5, 0.2, 6.5, .8, .2, fov=40)), (.55, F(0.4, 3.6, 0.3, 10, -.15, .5, fov=44)))
S[12]['shots'] = SH((0, F(1.6, 3.6, 0.4, 6.0, -.75, .2, fov=40)), (.6, F(0.4, 3.6, 0.3, 10, .2, .5, fov=44)))
S[13]['cam'] = cam((9.5, 4.2, 2.5), (-1.0, 3.6, 9.4), to=(9.0, 4.1, 3.2), fov=46)
S[14]['cam'] = cam((-1.0, 3.2, 17.5), (3.4, 4.6, 6.4), to=(-0.4, 3.3, 16.0), fov=44)
S[15]['shots'] = SH((0, F(-0.5, 3.6, 9.6, 11, .3, .5, fov=44)), (.5, F(-1.6, 4.5, 9.4, 6.5, .5, .2, fov=40)))
S[16]['shots'] = SH((0, cam((6.5, 3.8, 1.0), (0.6, 3.4, 8.4), to=(6.1, 3.8, 1.6), fov=46)), (.55, cam((4.6, 3.4, 4.6), (1.6, 3.2, 8.0), to=(4.3, 3.4, 5.0), fov=40)))
S[17]['cam'] = cam((7.0, 3.6, 0.6), (2.4, 3.8, 6.4), to=(6.4, 3.6, 1.4), fov=46)
S[17]['actors'][0]['ry'] = 2.6
S[18]['cam'] = cam((6.8, 2.6, 1.2), (2.6, 2.4, 6.4), to=(5.4, 1.4, 2.2), lookTo=(3.3, 1.0, 4.2), fov=46)
S[20]['cam'] = F(0.4, 2.6, -0.4, 9, 0, 1.0, fov=44, push=.1)
S[21]['cam'] = F(0.0, 2.8, -0.4, 11, 0.1, 1.4, fov=44, push=.08)
S[22]['shots'] = SH((0, F(-2.0, 3.6, -4.8, 11, .35, .8, fov=44)), (.62, F(1.2, 2.9, -6.4, 9.5, 0, .4, fov=44, push=.12)))
S[23]['cam'] = cam((2.0, 3.4, 2.5), (1.4, 3.0, -6.4), to=(1.8, 3.4, 0.5), fov=42)

S[0]['shots'][0] = {'at': 0, 'cam': cam((4.8, 4.6, 3.5), (-1.2, 3.2, -5.0), to=(4.2, 4.4, 2.6), fov=48)}
S[5]['shots'] = SH((0, cam((6.5, 4.2, -1.2), (0.6, 3.0, -5.6), to=(6.0, 4.1, -1.8), fov=44)), (.55, cam((5.4, 3.4, -2.6), (1.2, 2.8, -5.6), to=(5.1, 3.4, -2.9), fov=40)))
S[8]['cam'] = cam((5.5, 1.5, 7.0), (1.2, 5.6, -3.4), to=(5.2, 1.5, 6.3), lookTo=(1.2, 5.8, -3.4), fov=54)
S[13]['cam'] = cam((1.5, 4.2, 0.5), (-1.6, 3.4, 9.4), to=(1.3, 4.1, 1.2), fov=46)
for i in (16, 17): S[i]['actors'][0]['ry'] = 2.9
S[16]['shots'] = SH((0, cam((-1.5, 3.6, 3.5), (1.4, 3.0, 8.2), to=(-1.2, 3.6, 3.9), fov=46)), (.55, cam((0.4, 3.4, 4.8), (1.8, 3.0, 8.0), to=(0.6, 3.4, 5.1), fov=40)))
S[17]['cam'] = cam((-2.5, 3.6, 1.5), (2.6, 4.0, 5.4), to=(-2.0, 3.6, 2.0), fov=46)
S[18]['cam'] = cam((-1.5, 2.6, 0.5), (3.2, 2.6, 4.2), to=(0.6, 1.4, 2.3), lookTo=(3.3, 1.0, 4.2), fov=46)
S[20]['cam'] = F(0.4, 3.0, -0.4, 10, 0, .8, fov=44, push=.1)
S[21]['cam'] = F(-0.6, 3.0, -0.4, 13, 0.1, 1.2, fov=44, push=.08)
S[23]['props'][0]['openTo'] = .5
S[23]['props'][1].update(pos=[1.9, 3.6, -6.38], s=1.2)
S[23]['cam'] = cam((3.6, 3.4, 1.2), (1.4, 3.2, -6.4), to=(3.1, 3.4, -0.6), fov=42)

S[16]['shots'][1] = {'at': .55, 'cam': cam((-1.5, 3.6, 4.8), (1.8, 3.1, 8.0), to=(-1.2, 3.6, 5.0), fov=44)}
S[17]['cam'] = cam((-3.0, 4.2, 11.5), (3.0, 4.2, 4.6), to=(-2.4, 4.1, 10.8), fov=46)
S[18]['cam'] = cam((-3.0, 4.2, 11.5), (3.0, 3.6, 4.4), to=(-0.6, 2.4, 9.0), lookTo=(3.3, 1.0, 4.2), fov=46)
S[21]['actors'][1]['pos'] = [-2.8, 0, 0.6]

S[16]['shots'] = SH((0, cam((-3.5, 4.4, 0.5), (0.8, 3.0, 8.4), to=(-3.1, 4.3, 1.0), fov=46)), (.55, cam((-0.6, 3.6, 3.2), (1.8, 3.0, 8.0), to=(-0.5, 3.6, 3.5), fov=44)))
S[18]['cam'] = cam((-3.0, 4.2, 11.5), (3.0, 3.6, 4.4), to=(-3.4, 3.0, 8.4), lookTo=(3.3, 1.2, 4.2), fov=42)

st.save()
