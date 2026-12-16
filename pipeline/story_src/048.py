import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

# Engine v6: real Roblox items (free, Roblox-made hair + classic clothing), Roblox's own default R6 animations,
# photo-textured blocky sets (CC0 Poly Haven textures) and soft daylight, refs-style small white captions.
# Original story (owner: copy the refs' visuals + storytelling style, never their stories).
st = Story('048', 'grandpas-clock', "Grandpa's Clock", 'warm', 'Heartwarming',
    "Grandpa Fixes EVERYTHING… Except This Clock 🕰️ #shorts",
    "My grandpa can fix anything in town. But the clock in his hallway has been stuck at 4:17 my whole life. So one night, I fixed it myself… 🕰️\n\nWhat's something you'd never want fixed?",
    "#shorts #roblox #robloxstory #grandpa #clock #heartwarming #story #emotional", voice='af_heart', speed=1.05, v=6)

ME = {'acc': [451221329], 'rShirt': 4047884046, 'rPants': 382537569, 'skin': '#f3c98f'}
GPA = {'cane': False, 'acc': [376548738], 'accTint': '#d9d9d9', 'rShirt': 144076436, 'rPants': 382538503, 'skin': '#e7b48b'}
PELL = {'cane': False, 'acc': [1772336109], 'face': {'glasses': False, 'mustache': '#5a4636'}, 'rShirt': 382538059, 'rPants': 144076760, 'skin': '#d79a6c'}
LADY = {'acc': [2956239660], 'rShirt': 4047886060, 'rPants': 382537950, 'skin': '#f1c9a5'}
GIRL = {'acc': [376526888], 'rShirt': 3670737444, 'rPants': 398633812, 'skin': '#8d5a3b'}
def me(x, z, anim='idle', face='smile', **kw): return A('kid', x, z, anim, face, id='me', look={**ME, **kw.pop('look', {})}, **kw)
def gpa(x, z, anim='idle', face='smile', **kw): return A('gus', x, z, anim, face, id='gpa', look={**GPA, **kw.pop('look', {})}, **kw)
def pell(x, z, anim='idle', face='smile', **kw): return A('gus', x, z, anim, face, id='pell', look={**PELL, **kw.pop('look', {})}, **kw)

TOWN = lambda **o: {'houseCol': '#a9c4dd', 'colorShift': 0, **o}
HALL = lambda **o: {'room': 'hall', 'wall': '#e9e1d2', 'wainscot': '#6e5a46', 'clockX': 0, **o}
GAR = lambda **o: {'room': 'garage', 'window': False, **o}
CLOCK = lambda **kw: P('gclock', 0, 0, -5.7, **kw)
MOWER_HOLD = {'type': 'mower', 'on': 'body', 'off': [0, 0, 2.6], 'rot': [0, 3.14, 0]}
N = {'autoShots': False}

# ---------- hook ----------
st.sc('town', "My grandpa can fix anything in this town. Anything... except *one* *thing.*",
      gpa(0, -2.4, 'wave', 'smile', y=.8), me(0.6, 6.5, 'walk', 'smile', to=(0.4, 2.2), toAt=[.15, .8], ry=3.14), o=TOWN(),
      shots=[{'at': 0, 'cam': cam((-30, 26, 40), (0, 3, -4), to=(-8, 9, 22), lookTo=(0, 3.5, -3), fov=40)},
             {'at': .6, 'cam': cam((4.5, 5, 9), (0, 4, -2), to=(3.5, 4.8, 7.5), lookTo=(0, 4.2, -2), fov=44)}], **N)
st.sc('home', "People bring him broken bikes, broken radios, even broken music boxes. And he never charges a single *penny.*",
      gpa(-2, -3.2, 'tinker', 'smile', ry=3.14), P('radio', -1.2, 3.2, -4.6, col='#6a3a22'), P('toolbox', -4.6, 3.2, -4.8),
      A('mom', 4.4, 1.2, 'idle', 'smile', id='lady', ry=-0.6, look=LADY, hold={'type': 'radio', 'off': [0, -2.1, .5], 'scale': .8}),
      A('kid', 6.4, 3.4, 'idle', 'happy', id='girl', ry=-0.7, look=GIRL, hold={'type': 'musicbox', 'off': [0, -2.1, .5], 'scale': .6}),
      o=GAR(), shots=[{'at': 0, 'cam': cam((2.5, 5.5, 9), (-1.5, 3.6, -3), to=(1.5, 5.2, 7.5), lookTo=(-1.6, 3.6, -3.4), fov=46)},
                       {'at': .55, 'cam': cam((-0.6, 4.6, 2.4), (-2, 4.2, -3.6), to=(-0.9, 4.5, 1.8), lookTo=(-2, 4.2, -3.6), fov=42)}], **N)
st.sc('town', "And every single Saturday, Mr. Pell from next door shows up with the *same* *lawnmower.*",
      pell(19, 5.6, 'push', 'smile', to=(4.5, 5.6), toAt=[0, .9], ry=-1.57, hold=MOWER_HOLD), o=TOWN(),
      cam=cam((8, 4.2, 13), (14, 2.8, 5.5), to=(4, 4.2, 12), lookTo=(6, 2.8, 5.5), fov=44), **N)
st.sc('home', "Grandpa fixes it. And somehow... by next Saturday, it's broken *again.*",
      gpa(1.2, -0.6, 'kneel', 'happy', ry=-1.2, hold={'type': 'wrench', 'off': [0, -2.1, .3], 'rot': [1.2, 0, 0]}), P('mower', -1, 0, -0.8, rot=[0, 1.57, 0]),
      pell(-4.6, 1.8, 'idle', 'smug', ry=0.9), o=GAR(),
      shots=[{'at': 0, 'cam': cam((-0.5, 4.6, 8.5), (-1.2, 2.4, -0.6), to=(0.4, 4.3, 7.2), lookTo=(-1, 2.4, -0.6), fov=44)},
             {'at': .62, 'cam': cam((-2.8, 5.1, 5.6), (-4.6, 4.6, 1.8), to=(-2.9, 5.0, 5.2), fov=40)}], **N)

# ---------- the mystery ----------
st.sc('home', "But the old clock in Grandpa's hallway has been stuck at four-seventeen... my *whole* *life.*",
      me(-2.6, 1.6, 'idle', 'worried', ry=2.7), CLOCK(), o=HALL(),
      cam=cam((1.6, 4.8, 7.5), (0, 5, -5.7), to=(0.6, 5.9, 0.4), lookTo=(0, 6.3, -5.7), fov=42), **N)
st.sc('home', "I asked him why he never fixes it. He just smiled and said, \"That one isn't *broken.*\"",
      me(-1.6, 0.4, 'point', 'worried', ry=0.9), gpa(1.8, 0.6, 'talk', 'smile', ry=-0.9), CLOCK(), o=HALL(),
      speakAt=[[.56, 1, 'gpa']],
      shots=[{'at': 0, 'cam': cam((0, 4.8, 9.5), (0, 3.8, -1), to=(0, 4.7, 8.6), fov=46)},
             {'at': .52, 'cam': cam((-1.2, 4.9, 4.6), (1.8, 4.6, 0.6), to=(-0.8, 4.8, 4.2), fov=40)}], **N)
st.sc('home', "Which made *zero* *sense.* It doesn't even tick.",
      me(-1.0, 0.8, 'shrug', 'worried', ry=0.3), CLOCK(), o=HALL(),
      cam=cam((0.2, 4.7, 6.2), (-0.9, 4.3, 0.8), to=(0.0, 4.7, 5.6), fov=42), **N)

# ---------- the choice ----------
st.sc('home', "So one night, while Grandpa was asleep, I decided to fix it *myself.*",
      me(7.6, 1.8, 'sneak', 'worried', to=(1.4, -2.6), toAt=[.05, .9], ryEnd=3.14, hold={'type': 'flashlight', 'off': [0, -2.0, .4], 'power': 30}),
      CLOCK(), o=HALL(night=True), cam=cam((-5.5, 5.4, 7), (3, 3.2, 0), to=(-4.5, 5.2, 6), lookTo=(1.2, 3.4, -2.6), fov=46), **N)
st.sc('home', "I wound the key, moved the hands to the right time... and gave the pendulum a little *push.*",
      me(0.4, -3.0, 'kneel', 'worried', ry=3.14), CLOCK(setTo='11:52', setAt=1.2, runAt=3.6), P('flashlight', 1.6, 0.2, -2.4, rot=[0, -2.6, 0], power=30), P('glow', 0.2, 4, -4.4, r=.08, color='#fff2cc', i=0),
      o=HALL(night=True, lampOn=False),
      shots=[{'at': 0, 'cam': cam((2.6, 6.8, -1.2), (0, 6.3, -5.4), to=(2.2, 6.6, -1.8), fov=40)},
             {'at': .62, 'cam': cam((2.4, 3.6, -0.4), (0, 3.2, -5.4), to=(2.0, 3.7, -0.9), fov=42)}], **N)
st.sc('home', "*Tick.* *Tock.* For the first time in *eleven* *years.*",
      me(-0.9, -2.3, 'idle', 'joy', ry=0.5), CLOCK(time='11:52', run=True), P('flashlight', 1.4, 0.2, -2.6, rot=[0, -2.7, 0], power=30), o=HALL(night=True),
      cam=cam((0.6, 5.4, 4.5), (0, 5.2, -5.7), to=(0.4, 5.6, 2.8), lookTo=(0, 5.6, -5.7), fov=44), **N)

# ---------- consequence ----------
st.sc('home', "The next morning, Grandpa walked into the hallway... and *froze.*",
      gpa(8.4, -1, 'walk', 'smile', to=(2.4, -0.4), toAt=[.05, .55], ryEnd=-2.6, at=[[2.6, 'frozen', 'shock']]), CLOCK(time='7:30', run=True), o=HALL(),
      shots=[{'at': 0, 'cam': cam((-4.5, 5, 8), (3, 4, -1.5), to=(-3.8, 4.9, 7), fov=46)},
             {'at': .62, 'cam': cam((-0.8, 4.9, 3.4), (2.4, 4.6, -0.4), to=(-0.6, 4.8, 3.0), fov=40)}], **N)
st.sc('home', "I had never seen my grandpa *cry* before.",
      gpa(2.4, -0.4, 'sad', 'cry', ry=-2.6), me(-3.6, 2.6, 'idle', 'worried', ry=2.2), CLOCK(time='7:30', run=True), o=HALL(),
      cam=cam((0.6, 4.9, 2.9), (2.4, 4.6, -0.4), to=(0.8, 4.8, 2.5), fov=38), **N)
st.sc('home', "I thought I'd ruined everything. \"I'm sorry! I'll put it back, I promise!\"",
      me(-1.6, 1.0, 'talk', 'scared', ry=1.9), gpa(2.0, -0.2, 'sad', 'cry', ry=-1.25), CLOCK(time='7:30', run=True), o=HALL(),
      speakAt=[[.42, 1, 'me']], cam=cam((1.4, 4.8, 5.2), (-1.4, 4.4, 0.6), to=(1.1, 4.7, 4.6), fov=40), **N)

# ---------- the reveal ----------
st.sc('home', "But he knelt down and said, \"Four-seventeen was the last time your grandma ever wound that clock.\"",
      gpa(0.6, -0.2, 'kneel', 'sad', ry=-1.17), me(-2.0, 0.9, 'listen', 'sad', ry=1.97), CLOCK(time='7:30', run=True), o=HALL(),
      speakAt=[[.36, 1, 'gpa']],
      shots=[{'at': 0, 'cam': cam((-0.6, 4.4, 7.4), (-0.6, 3.4, 0.2), to=(-0.6, 4.2, 6.6), fov=44)},
             {'at': .5, 'cam': cam((-1.6, 3.9, 3.4), (0.6, 3.7, -0.2), to=(-1.4, 3.9, 3.1), fov=40)}], **N)
st.sc('home', "\"Every time I walked past it, it was still her afternoon. Like she'd only just stepped *out.*\"",
      gpa(0.6, -0.2, 'kneel', 'cry', ry=-1.17), me(-2.0, 0.9, 'listen', 'sad', ry=1.97), CLOCK(time='7:31', run=True), o=HALL(), speaker='gpa',
      shots=[{'at': 0, 'cam': cam((4.6, 6.6, -2.8), (4.6, 5.6, -6.4), to=(3.6, 6.4, -2.8), fov=38)},
             {'at': .45, 'cam': cam((-1.6, 3.9, 3.4), (0.6, 3.7, -0.2), to=(-1.3, 3.9, 3.0), fov=38)}], **N)
st.sc('home', "I reached up to stop the pendulum... but he caught my *hand.*",
      me(-0.2, -3.6, 'point', 'sad', ry=3.14), gpa(1.8, -2.6, 'point', 'sad', ry=-1.9), CLOCK(time='7:31', run=True), o=HALL(),
      cam=cam((3.6, 5.2, 2.6), (0.4, 3.8, -3.8), to=(3.2, 5.0, 2.0), fov=42), **N)
st.sc('home', "\"No. She always said clocks are meant to keep moving. I think she'd be glad somebody finally *listened.*\"",
      gpa(1.6, -1.6, 'talk', 'smile', ry=-1.39), me(-0.6, -1.2, 'listen', 'happy', ry=1.75), CLOCK(time='7:31', run=True), o=HALL(), speaker='gpa',
      shots=[{'at': 0, 'cam': cam((-1.6, 4.9, 2.6), (1.6, 4.6, -1.6), to=(-1.3, 4.8, 2.2), fov=40)},
             {'at': .55, 'cam': cam((0.4, 4.8, 7.5), (0.4, 4, -2.5), to=(0.4, 4.6, 6.4), fov=46)}], **N)

# ---------- second twist: the running gag pays off ----------
st.sc('town', "Then the doorbell rang. Mr. Pell. With the lawnmower. *Again.*",
      pell(1.2, -1.4, 'wave', 'smile', y=0.8, ry=-0.5), P('mower', 2.9, 0.8, -1.9, rot=[0, 2.8, 0]), o=TOWN(),
      cam=cam((-4.4, 3.4, -1.6), (0.8, 4.4, -0.4), to=(-3.8, 3.5, -1.2), fov=44), **N)
st.sc('town', "Grandpa looked at it for a long time, and said, \"Walt... that mower was never broken. Was it?\"",
      gpa(-1.2, -2.2, 'talk', 'neutral', y=0.8, ry=0.8), pell(1.2, -1.4, 'idle', 'worried', y=0.8, ry=-1.4), P('mower', 2.9, 0.8, -2.4, rot=[0, 2.8, 0]), o=TOWN(),
      speakAt=[[.42, 1, 'gpa']],
      shots=[{'at': 0, 'cam': cam((4.6, 4.3, 3.2), (1.2, 4.0, -1.4), to=(4.0, 4.3, 2.6), fov=44)},
             {'at': .42, 'cam': cam((1.6, 5.2, 0.6), (0, 5.0, -2.6), to=(1.4, 5.1, 0.3), fov=40)}], **N)
st.sc('town', "Mr. Pell looked down at his shoes. \"My house just gets... really quiet on Saturdays.\"",
      pell(1.2, -1.4, 'sad', 'sad', y=0.8, ry=-0.9), gpa(-1.2, -2.2, 'listen', 'sad', y=0.8, ry=0.8), P('mower', 2.9, 0.8, -2.4, rot=[0, 2.8, 0]), o=TOWN(),
      speakAt=[[.4, 1, 'pell']], cam=cam((-1.4, 5.2, -3.0), (0.6, 4.9, -0.2), to=(-1.2, 5.1, -2.7), fov=40), **N)

# ---------- resolution ----------
st.sc('town', "Grandpa didn't fix anything that day. He just made coffee... for *three.*",
      gpa(-2.0, -1.2, 'sit', 'happy', y=-0.2, hold={'type': 'rmug', 'off': [0, -2.0, .3]}), pell(2.0, -1.2, 'sit', 'joy', y=-0.2, hold={'type': 'rmug', 'off': [0, -2.0, .3], 'col': '#3a6a9a'}),
      me(0, -1.2, 'sit', 'smile', y=-0.2, hold={'type': 'rmug', 'off': [0, -2.0, .3], 'col': '#c23a2a'}), P('mower', 6.5, 0, 2.6, rot=[0, 2.4, 0]), o=TOWN(),
      shots=[{'at': 0, 'cam': cam((0, 4.2, 9.5), (0, 3.0, -1.4), to=(0, 4.0, 8.2), fov=44)},
             {'at': .55, 'cam': cam((-9, 9, 16), (0, 3.2, -2), to=(-6, 7, 13), fov=42)}], **N)
st.sc('home', "Now every Sunday, at exactly four-seventeen, we wind that clock *together.*",
      gpa(2.0, -4.3, 'idle', 'happy', ry=-0.5), me(-2.0, -4.3, 'cheer', 'joy', ry=0.5), CLOCK(time='4:17', run=True), o=HALL(),
      cam=cam((0, 5.2, 5.8), (0, 4.8, -4), to=(0, 5.0, 4.8), fov=46), **N)
st.sc('town', "Turns out, some things aren't broken. They're just waiting for someone to *notice.*",
      gpa(-1.6, -1.6, 'sit', 'smile', y=-0.2), pell(1.6, -1.6, 'sit', 'happy', y=-0.2), me(0, 1.6, 'wave', 'smile', ry=3.14),
      o=TOWN(night=False), cam=cam((0, 4.5, 8), (0, 3.6, -2), to=(-12, 22, 38), lookTo=(0, 3, -4), fov=44), **N)

# ---------- camera plan (vertical 9:16: horizontal view is narrow, so two-shots sit ~12 studs back, faces ~3.5) ----------
import math
def F(tx, ty, tz, d, yaw=0.0, h=0.5, fov=40, push=.07, dy=0.0):
    fx, fz = math.sin(yaw), math.cos(yaw)
    return cam((tx + fx * d, ty + h, tz + fz * d), (tx, ty, tz), to=(tx + fx * d * (1 - push), ty + h + dy, tz + fz * d * (1 - push)), lookTo=(tx, ty + dy * .5, tz), fov=fov)
def SH(*pairs): return [{'at': a, 'cam': c} for a, c in pairs]
S = st.scenes
S[0]['shots'] = SH((0, cam((-30, 26, 40), (0, 3, -4), to=(-8, 9, 22), lookTo=(0, 3.5, -3), fov=40)), (.58, F(0, 5.8, -2.4, 7.5, -0.45, .4)))
S[1]['shots'] = SH((0, F(1.4, 3.2, -1.2, 15, .3, 1.2, fov=42)), (.55, F(4.4, 4.0, 1.2, 6.5, -0.3, .4)))
S[2]['cam'] = cam((15, 4.6, 19.5), (15, 3.8, 5.6), to=(6.5, 4.6, 19.5), lookTo=(6.5, 3.8, 5.6), fov=40); S[2]['setOpts']['lamps'] = False
S[3]['shots'] = SH((0, F(0.2, 2.6, -0.5, 9, -0.8, 1.2)), (.6, F(-4.6, 4.6, 1.8, 4.4, .9, .2)))
S[5]['shots'] = SH((0, F(0.1, 3.0, 0.5, 13, 0, 1.2)), (.52, F(1.8, 4.6, 0.6, 3.8, -0.5, .2)))
S[6]['cam'] = F(-0.6, 4.6, -1.5, 9.5, -0.15, .6)
S[7]['cam'] = cam((-4.5, 5, 9.5), (6, 3, 0.5), to=(-3.6, 4.8, 8.6), lookTo=(1.6, 3.2, -2.4), fov=44)
S[8]['shots'] = SH((0, cam((2.6, 6.8, -1.2), (0, 6.3, -5.4), to=(2.2, 6.6, -1.8), fov=40)), (.62, cam((5.2, 4.8, -0.6), (0.2, 4.2, -4.8), to=(4.9, 4.7, -0.9), fov=48)))
S[9]['cam'] = F(-0.3, 5.0, -3.4, 8, 0.25, .4)
S[10]['shots'] = SH((0, F(4.6, 3.0, -0.6, 15.5, -.15, 1.2, fov=44)), (.6, F(2.4, 4.6, -0.4, 4.0, -2.72, .15)))
S[11]['cam'] = F(2.4, 4.6, -0.4, 3.6, -2.5, .1)
S[12]['cam'] = F(-1.6, 4.5, 1.0, 4.3, 1.2, .2)
S[13]['shots'] = SH((0, F(-0.7, 2.8, 0.35, 12, .2, 1.0)), (.42, F(0.6, 3.6, -0.2, 3.5, -0.6, .3)))
S[14]['shots'] = SH((0, cam((1.6, 6.6, -2.2), (0, 6.4, -5.0), to=(1.3, 6.5, -2.6), fov=40)), (.4, F(0.6, 3.6, -0.2, 3.3, -0.8, .3)))
S[15]['cam'] = cam((-4.0, 5.2, 1.4), (0.6, 4.3, -3.2), to=(-3.6, 5.1, 1.0), fov=44)
S[16]['shots'] = SH((0, F(1.6, 4.6, -1.6, 3.6, -0.55, .2)), (.55, F(0.5, 3.0, -1.4, 12, 0, 1.2)))
S[17]['shots'] = SH((0, F(1.4, 3.6, -1.4, 12, -.25, 1.0)), (.5, F(1.2, 5.4, -1.4, 5, -.35, .2)))
S[18]['shots'] = SH((0, F(0, 4.4, -1.8, 11.5, 0, .8)), (.42, F(-1.2, 5.4, -2.2, 4.0, 0.5, .2)))
S[19]['cam'] = F(1.2, 5.0, -1.4, 4.6, -0.35, 0.0)
S[20]['shots'] = SH((0, F(0, 2.8, -1.0, 13.5, 0, 1.4)), (.55, F(0, 2.6, -1.0, 22, -.5, 6)))
S[21]['cam'] = F(0, 4.2, -4.6, 12.5, 0, .8, fov=44)
S[22]['cam'] = cam((0, 6, 13), (0, 3.6, -2), to=(-12, 22, 38), lookTo=(0, 3, -4), fov=44)
st.save()
