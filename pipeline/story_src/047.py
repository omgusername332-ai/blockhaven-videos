import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

# Engine v5 + real Roblox catalog items (free, Roblox-made): hair accessories, classic shirts/pants, Smile face.
st = Story('047', 'midnight-lantern', 'The Lantern That Never Glowed', 'warm', 'Heartwarming',
    "My Lantern NEVER Glowed… Until I Found Out Why 🏮 #shorts",
    "In my town, every kid gets a lantern that glows when someone misses you. Mine never glowed. Not once. Then one night I saw a light on the hill… 🏮\n\nWho would YOUR lantern glow for?",
    "#shorts #blockhaven #roblox #robloxstory #lantern #mom #heartwarming #animation", voice='am_eric', speed=0.9, v=5)

ME = {'acc': [1772336109], 'rShirt': 398633584, 'rPants': 382538503, 'skin': '#f1c27d'}
MOM = {'acc': [2956239660], 'shirt': '#4fb0a8', 'top': 'tee', 'longSleeve': False, 'pants': '#4fb0a8', 'shoes': '#ffffff', 'skin': '#e0ac7e', 'face': {'expr': 'smile', 'lashes': True}}
TOBI = {'acc': [451221329], 'rShirt': 398635081, 'rPants': 144076760, 'skin': '#8d5a3b'}
def me(x, z, anim='idle', face='smile', **kw): return A('kid', x, z, anim, face, id='me', look={**ME, **kw.pop('look', {})}, **kw)
def mom(x, z, anim='idle', face='smile', **kw): return A('mom', x, z, anim, face, id='mom', look={**MOM, **kw.pop('look', {})}, **kw)
def tobi(x, z, anim='idle', face='smug', **kw): return A('kid', x, z, anim, face, id='tobi', look={**TOBI, **kw.pop('look', {})}, **kw)

# lanterns hanging in the front windows of the street houses (x = house*12 +- 3); my house is x=0
def window_lanterns(mine_lit=0, mine_at=None, tobi_power=6, skip_mine=False):
    out = []
    for h in range(-3, 4):
        for wx in (-3, 3):
            x = h * 12 + wx
            if h == 0 and wx == 3:
                if skip_mine: continue
                kw = {'lit': 1, 'litAt': mine_at} if mine_at is not None else {'lit': mine_lit}
                out.append(P('plantern', x, 3.15, -5.55, power=7, **kw))
            elif h == 1 and wx == -3:
                out.append(P('plantern', x, 3.15, -5.55, lit=1, power=tobi_power, color='#ffe29a'))
            else:
                out.append(P('plantern', x, 3.15, -5.55, lit=1, power=4))
    return out

NIGHT = {'time': 'night'}
DUSK = {'time': 'dusk'}
BEDROOM = lambda **o: {'night': True, 'furniture': ['bed', 'lamp', 'poster', 'rug', 'shelf', 'desk'], 'blanket': '#3a6ab0', 'wall': '#c9d6e8', **o}
KITCHEN = lambda **o: {'night': False, 'furniture': ['counter', 'fridge', 'clock', 'frames', 'table'], 'cakes': False, 'wall': '#f0e2c4', 'tableX': 2.5, 'tableZ': 1.4, **o}

# ---------- hook ----------
st.sc('street', "In my town, every kid gets a paper lantern on their tenth birthday. And it only glows when someone out there *misses* *you.*",
      A('npc', -14, 1.2, 'walk', 'smile', to=(-6, 1.2), look={'acc': [376548738], 'rShirt': 382538059, 'rPants': 398634487}),
      props=window_lanterns(), o=DUSK, autoShots=False,
      cam=cam((-10, 22, 30), (0, 3, -6), to=(4, 12, 20), lookTo=(0, 3.2, -6), fov=40),
      shots=[{'at': 0, 'cam': cam((-10, 22, 30), (0, 3, -6), to=(4, 12, 20), lookTo=(0, 3.2, -6), fov=40)},
             {'at': .55, 'cam': cam((9, 4.2, 6), (12, 3.6, -5.5), to=(7, 4.0, 4.6), lookTo=(9, 3.4, -5.5), fov=38)}])
st.sc('street', "Every window on my street glows at night. Every window... except *mine.*",
      me(1.6, 1.4, 'idle', 'sad', ry=3.14), props=window_lanterns(), o=NIGHT, autoShots=False,
      shots=[{'at': 0, 'cam': cam((-16, 4.5, 12), (-12, 3.6, -5.5), to=(-4, 4.5, 12), lookTo=(0, 3.6, -5.5), fov=40)},
             {'at': .62, 'cam': cam((0.6, 1.6, 6.4), (2.6, 4.2, -5.5), to=(0.8, 1.7, 5.6), lookTo=(2.8, 4.0, -5.5), fov=46)}])
st.sc('street', "My best friend Tobi's lantern glows so bright, his parents had to buy *blackout* *curtains.*",
      tobi(10.6, 1.0, 'shrug', 'smug', ry=-0.25), props=window_lanterns(tobi_power=22), o=NIGHT,
      cam=cam((12, 5, 10.5), (9.6, 3.6, -3), to=(11.2, 4.6, 9.4), fov=42))
st.sc('street', "Even Mr. Hale's *dog* has one.",
      A('gus', -10.4, 0.8, 'wave', 'joy', ry=0.35, id='hale', look={'rShirt': 144076358, 'rPants': 398634487}),
      P('dog', -8.6, 0, 1.2, rot=[0, -0.6, 0]), P('plantern', -8.35, 1.25, 1.35, lit=1, power=3, scale=.4), props=window_lanterns(), o=NIGHT,
      cam=cam((-6.4, 3.6, 12.5), (-9.4, 3.0, 0.8), to=(-7.0, 3.6, 11.2), fov=42), autoShots=False)

# ---------- the flaw: I think nobody misses me ----------
st.sc('room', "Mine has never glowed. Not once. Not in *three* *years.*",
      me(-2.6, -0.4, 'sit', 'sad', ry=0.5, hold={'type': 'plantern', 'lit': 0, 'scale': .55, 'off': [0, -2.2, .45]}), P('plantern', 3.5, 4.7, -5.5, lit=0),
      o=BEDROOM(bedX=-4.2), cam=cam((1.2, 4.6, 7.6), (-2.4, 2.8, -0.4), to=(0.6, 4.3, 6.6), fov=42))
st.sc('room', "Mom works nights at the hospital. She leaves before dinner, and gets home after I'm *asleep.*",
      mom(0, 0, 'walk', 'smile', to=(-5.2, 3.4), toAt=[.2, .95], ryEnd=-1.57, at=[[0.2, 'wave', None], [1.6, 'walk', None]]),
      me(3.2, 1.6, 'sit', 'sad', ry=-0.9), o=KITCHEN(), speaker=None)
st.sc('room', "Some weeks, I only see her on *sticky* *notes.*",
      me(0.6, 1.0, 'hold', 'sad', hold={'type': 'sign', 'lines': ['LEFTOVERS IN', 'THE FRIDGE.', 'LOVE YOU ♥ MOM'], 'w': 1.5, 'h': 1.1, 'bg': '#fff27a', 'ink': '#1d1630', 'posts': False, 'off': [0, -2.3, .5], 'rot': [-0.3, 0, 0]}),
      P('sign', 6.5, 3.6, -3.95, lines=['DON\'T FORGET', 'YOUR LUNCH ♥'], w=1.3, h=1, bg='#ffb3d9', ink='#1d1630', posts=False),
      P('sign', 6.2, 2.4, -3.95, lines=['PROUD', 'OF YOU ♥'], w=1.2, h=.9, bg='#9fe0ff', ink='#1d1630', posts=False),
      o=KITCHEN(), cam=cam((1.6, 5.2, 6.4), (0.6, 3.8, 0.6), to=(1.2, 4.9, 5.6), fov=40), autoShots=False)
st.sc('room', "So I figured the lantern was right. Nobody out there was missing me.",
      me(-4.2, 0.3, 'sleep', 'sad', y=1.9, ry=0), P('plantern', 3.5, 4.7, -5.5, lit=0), o=BEDROOM(bedX=-4.2),
      cam=cam((-1.2, 6.2, -2.0), (-4.2, 2.0, -4.4), to=(-1.6, 5.9, -2.3), fov=44), autoShots=False, fx=[FX('vignette', 0)])

# ---------- inciting: the light on the hill ----------
st.sc('room', "Then one night, I couldn't sleep. And I saw something, up on the *hill.*",
      me(3.5, -1.6, 'idle', 'worried', ry=3.14, at=[[2.4, 'shock', 'shock']]), P('plantern', 3.5, 4.7, -5.5, lit=0), P('glow', 3.9, 4.9, -5.9, r=.1, color='#ffd27a', i=0),
      o=BEDROOM(bedX=-4.2), cam=cam((0.6, 5.2, -5.4), (3.6, 4.2, -1.4), to=(0.9, 5.1, -5.3), fov=54), autoShots=False)
st.sc('hill', "A lantern. Brighter than any lantern in town. And it was pointing straight at *my* *house.*",
      P('plantern', 0, 1.6, -4.2, lit=1, power=30, range=26), o={**NIGHT, 'grassN': 1600},
      cam=cam((-3, 6, 34), (0, 4, -6), to=(-1, 4.5, 22), lookTo=(0, 3, -5), fov=36), autoShots=False, fx=[FX('sparkle', 1.0, x=.5, y=.62, r=90)])

# ---------- the walk ----------
st.sc('street', "So I did the one thing kids in my town never do. I went outside *after* *dark.*",
      me(0, -5.4, 'sneak', 'worried', to=(-3.4, 1.4), toAt=[.1, 1.0]), props=window_lanterns(), o=NIGHT, autoShots=False,
      shots=[{'at': 0, 'cam': cam((6.5, 2.6, 4.5), (0, 3.0, -4.4), to=(5.5, 2.8, 4.0), lookTo=(-1, 3, -2), fov=46)},
             {'at': .55, 'cam': cam((-8, 1.4, 6.5), (-3, 2.6, 0.6), to=(-7.4, 1.6, 6), fov=44)}])
st.sc('hill', "I ran across the field. The grass came up past my knees, and the light kept getting *brighter.*",
      me(-1.2, 26, 'run', 'worried', to=(0.6, 7)), P('plantern', 0, 1.6, -4.2, lit=1, power=30, range=26), o={**NIGHT, 'pathRot': 0.03, 'pathX': 0},
      autoShots=False, shots=[{'at': 0, 'cam': cam((13, 4, 27), (-1.2, 3.0, 26), fov=42, follow=0)},
                              {'at': .5, 'cam': cam((-3, 1.4, -3), (0.4, 3.4, 10), fov=46)}])
st.sc('hill', "At the top, under the old water tower, someone was sitting on the bench. *Holding* *it.*",
      mom(0, -4.15, 'sit', 'smile', ry=3.14, y=0.25, hold={'type': 'plantern', 'lit': 1, 'power': 14, 'range': 18, 'scale': .6, 'off': [0, -2.1, .5]}),
      me(5.6, 4.5, 'idle', 'worried', ry=3.6), o=NIGHT, autoShots=False,
      cam=cam((1.0, 4.2, 12.5), (0.8, 3.2, -3), to=(0.8, 4.0, 11.0), fov=40))
st.sc('hill', "It was *Mom.* Still in her scrubs. On her lunch break. At *midnight.*",
      mom(0, -4.15, 'sit', 'shock', ry=0.0, y=0.25, hold={'type': 'plantern', 'lit': 1, 'power': 10, 'scale': .6, 'off': [0, -2.1, .5]}),
      me(1.8, 0.6, 'shock', 'shock', ry=3.6), P('bench', 0, 0, -4.6, rot=[0, 3.14, 0]), o={**NIGHT, 'benchPos': [0, 0, -40]}, autoShots=False,
      cam=cam((-2.6, 4.2, 1.6), (0, 3.4, -4), to=(-2.2, 4.1, 0.8), fov=40), cam2=cam((-2.2, 5.0, -9.0), (0.6, 4.4, 1.2), fov=40))

# ---------- the truth ----------
st.sc('hill', "She said, every night on my break, I walk up here. It's the only place in town where I can see *our* *window.*",
      mom(-0.9, -1.4, 'talk', 'smile', ry=0.5), me(1.1, -0.6, 'listen', 'worried', ry=-0.9), o={**NIGHT, 'benchPos': [0, 0, -4.8]},
      props=[P('plantern', -2, 1.15, -4.6, lit=1, power=10)], speakAt=[[0.14, 1.0, 'mom']])
st.sc('hill', "I asked her why my lantern never glowed. And she *laughed.*",
      mom(-0.9, -1.4, 'idle', 'smile', ry=0.5, at=[[2.2, 'laugh', 'joy']]), me(1.1, -0.6, 'talk', 'sad', ry=-0.9), o={**NIGHT, 'benchPos': [0, 0, -4.8]},
      props=[P('plantern', -2, 1.15, -4.6, lit=1, power=10)], speakAt=[[0.0, 0.62, 'me']])
st.sc('hill', "Sweetie, it glows every night. Right at midnight. You're just always *asleep.*",
      mom(-0.9, -1.4, 'talk', 'joy', ry=0.5), me(1.1, -0.6, 'idle', 'shock', ry=-0.9), o={**NIGHT, 'benchPos': [0, 0, -4.8]},
      props=[P('plantern', -2, 1.15, -4.6, lit=1, power=10)], speakAt=[[0.0, 1.0, 'mom']], fx=[FX('sparkle', 2.4)])

# ---------- payoff ----------
st.sc('street', "We walked home together. And for the first time in three years, I *saw* *it.*",
      me(-12, 5.2, 'walk', 'smile', to=(2.8, 2.0), ryEnd=3.14), mom(-13.6, 5.6, 'walk', 'joy', to=(1.0, 2.4), ryEnd=2.8),
      props=window_lanterns(mine_at=.72), o=NIGHT, autoShots=False,
      shots=[{'at': 0, 'cam': cam((-4, 3.4, 13), (-8, 3, 4), to=(-1, 3.6, 12), lookTo=(-1, 3, 3), fov=44)},
             {'at': .62, 'cam': cam((-1.6, 2.4, 10.5), (2.6, 4.0, -5.5), to=(-1.2, 2.6, 9.6), lookTo=(2.8, 3.8, -5.5), fov=44)}],
      fx=[FX('sparkle', .74, x=.62, y=.3, r=110)])
st.sc('street', "My window. Glowing. Even brighter than *Tobi's.*",
      me(2.8, 2.0, 'cheer', 'joy', ry=3.14), mom(1.0, 2.4, 'clap', 'joy', ry=2.8), tobi(9.2, -5.2, 'shock', 'shock', ry=-0.2),
      props=window_lanterns(mine_lit=1.6, tobi_power=8), o=NIGHT, cam=cam((4.8, 5.0, 17.5), (5.2, 3.6, -1.5), to=(4.8, 5.0, 16.4), fov=50), autoShots=False,
      cam2=cam((9.4, 4.6, -1.8), (9.2, 4.4, -5.2), fov=42))
st.sc('room', "Now I set an alarm for midnight. And I wave from my window.",
      me(3.5, -1.6, 'wave', 'joy', ry=3.14, hold={'type': 'plantern', 'lit': 1.2, 'power': 8, 'scale': .55, 'off': [0, -2.2, .45]}), P('plantern', 3.5, 4.7, -5.5, lit=1.4, power=9), P('watch', -1, 2.5, -4.2), o=BEDROOM(bedX=-4.2),
      cam=cam((0.6, 5.2, -5.4), (3.6, 4.2, -1.4), to=(0.9, 5.1, -5.3), fov=54), autoShots=False)
st.sc('hill', "And up on the hill... a lantern *waves* *back.*",
      mom(0, -4.15, 'wave', 'joy', ry=0.0, hold={'type': 'plantern', 'lit': 1, 'power': 16, 'range': 20, 'scale': .6, 'off': [0, -2.1, .5]}),
      o={**NIGHT, 'benchPos': [0, 0, -5.4]}, cam=cam((0, 4.6, 6), (0, 4.4, -4), to=(0, 9, 22), lookTo=(1, 6, -6), fov=40), autoShots=False,
      fx=[FX('sparkle', 0.4)])

st.save()
