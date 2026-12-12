import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *
import sb as _sb

# v6 suspense (owner refs 2026-12-12: quiet first-person town-rule horror, specific details, emotional core,
# a habit planted early that flips in the last line).
# Rule: every night at 3 a.m. the water tower says how many people live in Ashby. If it says one too many,
# lock the door and open it for no one, not even family.
# Habit: little sister June is scared of seven and always skips it when counting. That afternoon Theo finally
# teaches her to say seven. (v7: narrator is big sister Tess.) At 3 a.m. the count is 413, "June" knocks outside while June is in bed. Test: count
# to ten. Bed-June says seven, door-June skips it, so Theo lets the one outside in... Last line: he taught her seven.
st = Story('055', 'the-count', 'The Water Tower Counts Us', 'spooky', 'Scary',
    "Every Night at 3 AM the Water Tower Counts Us… Tonight It Said One Too Many 😨 #shorts",
    "In Ashby, the water tower says how many people live in town every night at 3 a.m. It has never been wrong. "
    "There's only one rule: if it says one too many, you don't open the door for anyone. Not even family.\n\n"
    "Would you have opened the door? 🚪",
    "#shorts #blockhaven #scary #creepy #horrorstory #animation #animatedstory #storytime #roblox",
    voice='af_heart', speed=1.1)
st.v = 8  # Roblox style (HANDOFF 'ROBLOX STYLE')

def S(*shots):
    """shots: (fraction, from, look, to=None, lookTo=None, fov=45)"""
    out = []
    for sh in shots:
        at, frm, look = sh[0], sh[1], sh[2]
        to = sh[3] if len(sh) > 3 else None
        lt = sh[4] if len(sh) > 4 else None
        fov = sh[5] if len(sh) > 5 else 45
        out.append({'at': at, 'cam': _sb.cam(frm, look, to=to, lookTo=lt, fov=fov)})
    return out

THEO = {'hairType': 'long', 'hair': '#5a3420', 'shirt': '#b8283a', 'shirtStyle': 'hoodie', 'hood': '#8e1f2d', 'pants': '#3a5a8a', 'pantsStyle': 'jeans', 'skin': '#f5c99b'}
JUNE = {'hairType': 'buns', 'hair': '#5a2e1a', 'shirt': '#f2d36b', 'shirtStyle': 'dots', 'stripe': '#ffffff', 'pants': '#f2d36b', 'shoes': '#f4f4f4', 'skin': '#f5c99b'}
MOM = {'hairType': 'long', 'hair': '#4a2416', 'shirt': '#6a86b8', 'shirtStyle': 'sweater', 'pants': '#4a6a9a', 'pantsStyle': 'jeans', 'skin': '#f5c99b'}
DAD = {'hairType': 'spiky', 'hair': '#241812', 'shirt': '#4f6a4f', 'shirtStyle': 'sweater', 'pants': '#3a3a3e', 'skin': '#cc8e69'}
PIKE_ = {'hairType': 'bun', 'hair': '#cfcfd6', 'shirt': '#7a5a8a', 'pants': '#3a3040', 'skin': '#f5c99b'}
MRPIKE = {'hairType': 'short', 'hair': '#5a5a60', 'shirt': '#5a6a7a', 'shirtStyle': 'jacket', 'jacket': '#2e3a46', 'pants': '#2a2a30', 'skin': '#f5c99b'}

def theo(x, z, anim='idle', face='neutral', **kw): return A('kid', x, z, anim, face, id='tess', look={**THEO, **kw.pop('look', {})}, **kw)
def june(x, z, anim='idle', face='smile', **kw): return A('kid', x, z, anim, face, id=kw.pop('id', 'june'), scale=0.74, look={**JUNE, **kw.pop('look', {})}, **kw)
def mom(x, z, anim='idle', face='worried', **kw): return A('mom', x, z, anim, face, id='mom', look={**MOM, **kw.pop('look', {})}, **kw)
def dad(x, z, anim='idle', face='neutral', **kw): return A('dad', x, z, anim, face, id='dad', look={**DAD, **kw.pop('look', {})}, **kw)

NIGHT = {'time': 'night'}
TOWER_FAR = P('wtower', 9, 0, -24, on=False, h=20)
COUNT = lambda v, **kw: {0: H('ASHBY:', v, bg='#1d2230', border='#5a6a8a', vcolor='#ffffff', **kw)}
BED = {'night': True, 'furniture': ['bed', 'rug'], 'wall': '#a8b8d8', 'floor': '#7a5a3a', 'blanket': '#c9a24a', 'bedX': 0.5}
def sleeper(face='sleep', **kw): return june(0.5, -1.6, 'sleep', face, y=1.95, keep=True, **kw)
OUTSIDE = lambda face='sad', anim='shiver': june(0, -1.2, anim, face, ry=3.14, id='june2')
PORCH = P('lantern', 1.3, 3.6, -5.2, scale=2.4, light=True, power=16, range=9)
DOORCAM = lambda: S((0, (0.6, 3.4, -5.3), (0, 2.8, -1.2), (0.45, 3.3, -5.0), (0, 2.85, -1.2), 44))

# ---------------- HOOK: the rule as a plain fact ----------------
st.sc('lane', "Every night at exactly 3 a.m., the water tower in my town says a number out loud.",
      TOWER_FAR, o={**NIGHT}, hud=COUNT('412'), sfx=[[0.3, 'bong', .5]],
      shots=S((0, (-2, 1.4, 13), (8, 18, -24), (-2, 1.5, 10.5), (9, 20, -24), 50)), autoShots=False)
st.sc('field', "Four hundred and twelve. That's how many people live in Ashby.",
      P('wtower', 0, 0, -26, on=True), o={**NIGHT, 'houses': False, 'trees': [[-10, -14, 1.4], [9, -16, 1.6]]},
      shots=S((0, (0, 3, 14), (0, 20, -26), (0, 5, 8), (0, 21, -26), 50)), autoShots=False)
st.sc('lane', "When a baby is born, it goes up by one. When someone dies, it goes down. It has *never* been wrong.",
      A('npc', -2, 0.2, 'walk', 'smile', ry=1.57, to=(1.5, 0.2)), A('npc', 2.6, -0.4, 'idle', 'smile', ry=-0.4, look={'hairType': 'long', 'hair': '#c88a3a', 'shirt': '#e8a0b0'}),
      A('npc', -4.2, -1, 'sad', 'sad', look={'shirt': '#2a2a30', 'pants': '#2a2a30', 'hairType': 'short', 'hair': '#3a3a3a'}),
      o={'time': 'afternoon'}, hud=COUNT('412'))

# ---------------- the one rule + vignette ----------------
st.sc('room', "There's only one rule. If it ever says one *more* than it should...",
      dad(0.6, -4.0, 'lookaround', 'worried', ry=1.0), P('door', 0.3, 2.2, -5.8),
      o={'night': True, 'wall': '#d8c8b0', 'floor': '#6a4a30', 'bare': True},
      shots=S((0, (5.2, 4.8, 0.6), (0.3, 4.1, -4.6), (4.4, 4.7, -0.2), None, 40)), autoShots=False)
st.sc('room', "...you lock your door, and you don't open it for anyone. *Not* even family.",
      dad(0.3, -3.8, 'stop', 'scared', ry=0.2), mom(-2.4, -2.6, 'nervous', 'scared', ry=0.6), P('door', 0.3, 2.2, -5.8),
      o={'night': True, 'wall': '#d8c8b0', 'floor': '#6a4a30', 'bare': True}, sfx=[[0.6, 'boom', .5]],
      shots=S((0, (-1, 4.8, 9), (-1, 4.2, -3), (-1, 4.7, 7.5))), autoShots=False)
st.sc('lane', "Thirty years ago, it said four hundred and *thirteen.* Old Mister Pike knocked after his night shift. His wife didn't open.",
      A('dad', 0, -0.4, 'knock', {'expr': 'neutral', 'mustache': False}, ry=3.14, id='pk1', look=MRPIKE), P('lantern', 1.3, 3.6, -5.2, scale=2.4, light=True, power=16, range=9),
      o={**NIGHT}, hud=COUNT('413'), sfx=[[1.6, 'scratch', .3]],
      shots=S((0, (0.7, 4.4, -5.3), (0, 3.9, -0.4), (0.5, 4.35, -5.0), (0, 3.95, -0.4), 54)), autoShots=False)
st.sc('lane', "In the morning, there were *two* of him on the porch. Both smiling.",
      A('dad', -0.8, -4.4, 'idle', {'expr': 'smile', 'mustache': False}, id='pk1', look=MRPIKE), A('dad', 1.3, -4.4, 'idle', {'expr': 'smile', 'mustache': False}, id='pk2', look=MRPIKE),
      o={'time': 'morning'}, sfx=[[1.0, 'boom', .6]],
      shots=S((0, (0.3, 4.2, 6), (0.3, 4.4, -4.4), (0.3, 4.6, 3.4))), autoShots=False)

# ---------------- who I am + the habit ----------------
st.sc('room', "I'm Tess. Every night at three, my little sister June and I count along at the window.",
      theo(-1.2, -2.8, 'hips', 'smile', ry=0.5), june(0.9, -2.6, 'clap', 'smile', ry=-0.5),
      o={**BED, 'furniture': ['rug']})
st.sc('room', "June is six. She's terrified of the number seven, so she always skips it. <<af_nicole~2.5@june|Five, six, eight!>>",
      june(0.8, 0, 'talk', 'happy', ry=-0.3), theo(-1.6, -0.4, 'crossarms', 'smile', ry=0.5),
      o={**BED, 'furniture': ['rug']}, hud={1: H('SEVEN:', 'SKIPPED', bg='#8a2a3a', pos='top2')}, sfx=[[3.6, 'pop', .5]])
st.sc('room', "Every night I promised I'd teach her. Every night she said, <<af_nicole~2.5@june|tomorrow.>>",
      sleeper(), theo(3.9, 0.4, 'shrug', 'smile', ry=-0.9),
      o={**BED, 'furniture': ['bed']}, hud={1: None},
      shots=S((0, (-4.5, 6.5, 6.5), (0, 2.5, -3), (-3.8, 6.2, 5.4))), autoShots=False)

# ---------------- the plant (taught her seven today) ----------------
st.sc('field', "That afternoon, on her swing, I finally did it. <<af_nicole~2.5@june|Seven!>> She said it twenty times. She was so proud.",
      P('swing', 0, 0, -2, swingAmp=0), june(0, -2.5, 'sit', 'joy', y=0.95), theo(-4.4, -1.2, 'cheer', 'joy', ry=0.6),
      o={'time': 'golden', 'houses': True, 'tall': 0.5}, hud={1: H('SEVEN:', 'LEARNED', bg='#2a8a4a', pos='top2')}, fx=[FX('sparkle', 0.4, on='june', r=120)], sfx=[[3.0, 'ding', .5]],
      shots=S((0, (3, 4, 11), (-1, 3.4, -1.5), (2.4, 4, 9.5)), (0.55, (1.6, 3.4, 3.2), (0, 3.5, -2.2), (1.3, 3.4, 2.6))), autoShots=False)

# ---------------- 3 a.m. ----------------
st.sc('field', "That night, at three a.m., the tower spoke. <<am_onyx|Four hundred and thirteen.>>",
      P('wtower', 0, 0, -26, on=True), o={**NIGHT, 'houses': False}, hud={0: H('ASHBY:', '413', bg='#7a1a24', border='#ff4a4a', vcolor='#ffffff'), 1: None},
      fx=[FX('vignette', 0)], sfx=[[2.6, 'boom', .7]],
      shots=S((0, (0, 2.2, 10), (0, 20, -26), (0, 3.4, 5), (0, 21.5, -26), 55)), autoShots=False)
st.sc('lane', "Every light in Ashby turned on at once.",
      TOWER_FAR, o={**NIGHT, 'lampsOn': True},
      shots=S((0, (-6, 6, 14), (3, 5, -6), (-4, 6.4, 12))), autoShots=False)
st.sc('room', "Dad counted us. Mom. Dad. Me. June, asleep upstairs. *Four.*",
      dad(0, -1.2, 'point', 'worried', ry=0.2), mom(-2.8, -2.2, 'nervous', 'worried', ry=0.4), theo(2.8, -1.6, 'scared', 'worried', ry=-0.4),
      o={'night': True, 'wall': '#d8c8b0', 'floor': '#6a4a30', 'furniture': ['sofa', 'lamp']})
st.sc('room', "Then someone *knocked.*",
      P('door', 0.3, 2.2, -5.8),
      o={'night': True, 'wall': '#d8c8b0', 'floor': '#6a4a30', 'bare': True}, fx=[FX('vignette', 0)], sfx=[[0.4, 'boom', .8]],
      shots=S((0, (-1.4, 3.6, 4), (0.3, 3.4, -5.8), (-0.6, 3.5, 1.2))), autoShots=False)
st.sc('lane', "<<af_nicole~2.5@june2|Tess? It's so cold out here. Please let me in.>> It was June's voice.",
      OUTSIDE('sad'), PORCH, o={**NIGHT, 'lampsOn': True}, fx=[FX('vignette', 0)], shots=DOORCAM(), autoShots=False)

# ---------------- two Junes ----------------
st.sc('room', "I ran upstairs. June was in her bed. Eyes open. Smiling at me.",
      sleeper('smile'), theo(6.4, 1.8, 'walk', 'worried', ry=-2.05, to=(3.9, 0.4), toAt=[0, .35], animAt=[[1.4, 'gasp', {'expr': 'shock'}]], ryTo=-0.9, turnAt=[.33, .45]),
      o={**BED, 'furniture': ['bed']}, sfx=[[2.4, 'gasp', .5]],
      shots=S((0, (-4.5, 6.5, 6.5), (0, 2.5, -2.4), (-3.8, 6.2, 5.4)), (0.5, (0.5, 7.2, -2.2), (0.5, 1.9, -4.9), (0.5, 6.6, -2.6), (0.5, 1.9, -4.9), 50)), autoShots=False)
st.sc('room', "Two Junes. And only one of them was my sister.",
      sleeper('smile'), theo(-2.6, 1.6, 'scared', 'scared', ry=0.5), hud={1: H('JUNES:', '2', bg='#7a1a24', pos='top2')},
      o={**BED, 'furniture': ['bed']}, fx=[FX('vignette', 0)],
      shots=S((0, (-1.4, 5.4, 7.6), (-2.6, 4.6, 1.6), (-1.8, 5.2, 6.2))), autoShots=False)
st.sc('room', "So I did the only test I could think of. <<af_heart@tess|Count to ten.>>",
      theo(-2.6, 1.4, 'point', 'worried', ry=1.0), sleeper('smile'),
      o={**BED, 'furniture': ['bed']},
      shots=S((0, (-1.2, 5.2, 7.8), (-2.6, 4.6, 1.4), (-1.6, 5.1, 6.4))), autoShots=False)
st.sc('room', "The June in bed counted perfectly. <<af_nicole~2.5@june|One, two, three, four, five, six, seven, eight, nine, ten.>>",
      sleeper('smile'), hud={1: H('SEVEN:', 'SAID IT', bg='#7a1a24', pos='top2')},
      o={**BED, 'furniture': ['bed']}, sfx=[[6.0, 'boom', .5]],
      shots=S((0, (0.5, 7.4, -1.6), (0.5, 1.9, -4.9), (0.5, 6.6, -2.4), (0.5, 1.9, -4.9), 50)), autoShots=False)
st.sc('lane', "Through the front door: <<af_nicole~2.5@june2|One, two, three, four, five, six, eight.>>",
      OUTSIDE('smile', 'idle'), PORCH, o={**NIGHT, 'lampsOn': True}, hud={1: H('SEVEN:', 'SKIPPED', bg='#2a8a4a', pos='top2')}, shots=DOORCAM(), autoShots=False)
st.sc('room', "She skipped seven. June *always* skips seven.",
      theo(1.6, -3.4, 'nod', 'happy', ry=-0.3), P('door', 0.3, 2.2, -5.8),
      o={'night': True, 'wall': '#d8c8b0', 'floor': '#6a4a30', 'bare': True}, hud={1: None},
      shots=S((0, (2.6, 4.8, 5.6), (1, 4.2, -3.6), (2.3, 4.8, 4.2))), autoShots=False)
st.sc('lane', "I unlocked the door and pulled her inside. She hugged me so tight.",
      theo(0, -3.6, 'hug', 'cry', ry=0), june(0, -2.6, 'hug', 'smile', ry=3.14, id='june2'),
      o={**NIGHT}, sfx=[[0.4, 'whoosh', .4]],
      shots=S((0, (2.6, 4, 4), (0, 3.8, -3.2), (2, 4, 2.8))), autoShots=False)
st.sc('room', "When I ran back upstairs, her bed was empty. Her nightlight was still on.",
      P('candle', 4.6, 2.65, -4.2), o={**BED, 'furniture': ['bed', 'desk'], 'deskX': 4.6}, hud={0: H('ASHBY:', '412', bg='#1d2230', border='#5a6a8a', vcolor='#ffffff')},
      shots=S((0, (-1.5, 6, 8), (1.8, 2.2, -2.6), (-1.1, 5.6, 6.6))), autoShots=False)

# ---------------- payoff ----------------
st.sc('room', "The next night, the tower said four hundred and twelve. Mom cried. Dad laughed.",
      mom(-1.6, -1, 'cry', 'laughcry', ry=0.3), dad(1.4, -1, 'laugh', 'joy', ry=-0.3),
      o={'night': True, 'wall': '#d8c8b0', 'floor': '#6a4a30', 'furniture': ['sofa', 'lamp']})
st.sc('room', "June held my hand at the window, and we counted along. <<af_nicole~2.5@june2|Five, six...>>",
      theo(-1.2, -2.8, 'idle', 'smile', ry=0.5), june(0.9, -2.6, 'idle', 'smile', ry=-0.5, id='june2'),
      o={**BED, 'furniture': ['rug']})
st.sc('room', "She looked up at me and smiled. <<af_nicole~2.5@june2|Eight.>>",
      june(0.4, -2, 'idle', 'smile', ry=0, id='june2'),
      o={**BED, 'furniture': ['rug']}, sfx=[[1.6, 'boom', .7]],
      shots=S((0, (0.4, 3.4, 2.6), (0.4, 3.4, -2), (0.4, 3.45, 1.6))), autoShots=False)
st.sc('room', "That's when I remembered. That afternoon... I *taught* her to say seven.",
      theo(0, -2, 'gasp', 'scared', ry=0), o={**BED, 'furniture': ['rug']}, fx=[FX('vignette', 0)], sfx=[[3.2, 'boom', .9]],
      shots=S((0, (0, 4.6, 3.6), (0, 4.65, -2), (0, 4.65, 1.8))), autoShots=False, minDur=5.2)

st.save()
