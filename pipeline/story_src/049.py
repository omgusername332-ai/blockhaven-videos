import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *
import sb as _sb
def cam(frm=None, look=None, to=None, k=1.3, **kw):
    f = lambda p: [look[i] + (p[i] - look[i]) * k for i in range(3)]
    return _sb.cam(f(frm), look, to=f(to) if to else None, **kw)

# v5. Premise: every kid gets a dragon at 10; Theo's is hamster-sized and sneezes bubbles. Flaw: Theo HIDES (Nugget lives in his hood).
# Flip: at the Fire Festival, fire dragons make a fire worse; Theo stops hiding, Nugget's bubbles (water) put it out.
st = Story('049', 'bubble-dragon', 'My Dragon Sneezes Bubbles', 'epic', 'Supernatural',
    "Every Kid Gets a Dragon at 10… Mine Was the Size of a HAMSTER 🐉🫧 #shorts",
    "In Blockhaven every kid gets a dragon on their 10th birthday. Brock got Inferno, who once roasted a school bus. I got Nugget. He's the size of a hamster and he sneezes bubbles. 🐉🫧\n\nWould you hide your dragon too?",
    "#shorts #blockhaven #dragon #underdog #funny #animation #animatedstory #storytime #fantasy",
    voice='am_echo*0.6+bm_fable*0.4', speed=1.24)

THEO = {'hairType': 'short', 'hair': '#5a3a24', 'shirt': '#7a4cff', 'stripe': '#ffcd1f', 'pants': '#2f3a5a', 'scarf': '#ff7a1f'}
def theo(x, z, anim='idle', face='worried', **kw): return A('kid', x, z, anim, face, id='theo', look={**THEO, **kw.pop('look', {})}, **kw)
BROCK = {'hairType': 'spiky', 'hair': '#1f1a1a', 'shirt': '#e0283a', 'stripe': '#1d1630', 'pants': '#1d1630'}
def brock(x, z, anim='idle', face='smug', **kw): return A('bully', x, z, anim, face, id='brock', look={**BROCK, **kw.pop('look', {})}, **kw)
def gran(x, z, anim='talk', face='smile', **kw): return A('teacher', x, z, anim, face, id='gran', look={'hair': '#dcdce6', 'shirt': '#3ecf6e', 'sleeve': '#3ecf6e', **kw.pop('look', {})}, **kw)
# Nugget: tiny green dragon, on Theo's shoulder (kid at x,z facing camera -> shoulder at x+0.95, y 4.0)
def nugget(x, y, z, rot=(0, -1.3, 0), s=0.3, **kw): return P('dragon', x, y, z, rot=list(rot), s=s, color='#3ecf6e', belly='#fff3a0', fly=True, **kw)
def shoulder(x, z, **kw): return nugget(x + 0.95, 3.75, z + 0.1, **kw)
def sneeze(x, y, z, **kw): return P('bubbles', x, y, z, **{'r': 0.5, 'h': 3.4, 'n': 16, **kw})
def inferno(x, z, rot=(0, -0.6, 0), s=1.9, **kw): return P('dragon', x, 0, z, rot=list(rot), s=s, color='#d8281e', belly='#ffb03a', wing='#8a1a14', **kw)
FEST = lambda **o: {'theme': 'festival', 'time': 'night', 'ambient': False, 'shops': shops('BAKERY'), **o}
SIZE = lambda: {0: H("NUGGET'S SIZE:", "HAMSTER", bg='#1d9a5a')}

# ---------------- HOOK ----------------
st.sc('park', "In this town, every kid gets a dragon on their tenth birthday. Mine is the size of a *hamster.* And he sneezes *bubbles.*",
      theo(0, 1, 'idle', 'worried', at=[[4.4, 'facepalm', 'worried']]), shoulder(0, 1), sneeze(1.1, 4.2, 1.2),
      P('dragon', -4.2, 0, -3.4, rot=[0, -0.4, 0], s=1.5, color='#3a8bff', belly='#bfe8ff'), P('dragon', 4.6, 4.2, -5, rot=[0, -2.6, 0], s=1.2, color='#7a4cff', fly=True),
      o={'time': 'morning'}, hud=SIZE(), sfx=[[5.0, 'pop', .7], [5.3, 'pop', .6]],
      cam=cam((0, 4.4, 12), (0, 3.4, 0), to=(0, 4.2, 10.2), fov=48), autoShots=False)
st.sc('street', "Maya's dragon flies her to school. Leo's dragon heats his pizza. And Brock's dragon, Inferno, once roasted a whole school bus. *On* *purpose.*",
      A('kid', -1.4, 0.8, 'cheer', 'joy', ry=0.3, look={'hairType': 'ponytail', 'shirt': '#ff5fa2'}), P('dragon', -1.2, 5.4, -1.6, rot=[0, -0.4, 0], s=1.0, color='#ff7ab0', fly=True),
      P('bus', 6, 0, -1.2, rot=[0, 0.3, 0]), P('fire', 4.8, 3.8, -0.6, s=0.9), brock(1.2, 1.4, 'laugh', 'evil', ry=-0.3), inferno(3.4, 2.4, rot=(0, 2.6, 0), s=1.4),
      o={'time': 'afternoon'}, sfx=[[5.4, 'boom', .8]],
      shots=[{'at': 0, 'cam': cam((-1, 4.4, 10), (-1.2, 4, 0), to=(-1, 4.6, 9))}, {'at': .45, 'cam': cam((3, 5, 13), (3.6, 3.4, 0), to=(2.8, 5, 12), fov=50)}])

# ---------------- WHO I AM + FLAW ----------------
st.sc('room', "I'm Theo. And Nugget fits in my scarf. So that's where he lives. Mostly so nobody *sees* *him.*",
      theo(0, 1, 'sneak', 'worried'), nugget(0.25, 3.0, 1.75, s=0.22), sneeze(0.3, 3.4, 1.9, n=8),
      A('kid', -3, -1, 'point', 'laugh', ry=0.6, look={'shirt': '#3ecf6e'}), A('kid', 3, -1.4, 'laugh', 'laughcry', ry=-0.6),
      o={'wall': '#bfe0ff', 'furniture': ['lockers', 'clock', 'banner'], 'bannerText': 'DRAGON CLASS'},
      cam=cam((0, 4.2, 10), (0, 3.4, 0), to=(0, 4, 9), fov=48), autoShots=False)
st.sc('room', "Brock calls him *Chicken* *Nugget.* Everyone laughs. Even the *dragons.*",
      brock(-1, 0.6, 'point', 'evil', ry=0.4), theo(1.6, 1.2, 'sad', 'sad', ry=-0.5), shoulder(1.6, 1.2, rot=(0, -2, 0)), inferno(-0.4, -3, rot=(0, -1.3, 0), s=1.1),
      o={'wall': '#bfe0ff', 'furniture': ['lockers', 'clock', 'banner'], 'bannerText': 'DRAGON CLASS'}, sfx=[[1.0, 'boom', .7], [3.4, 'sad', .45]],
      fx=[FX('bubble', 1.02, on='brock', text='CHICKEN NUGGET!', size=34)], crowd=CR(6, [-7, 7, -4.6, -3.2], 'laugh', exprs=['laughcry']),
      cam=cam((0.4, 4.4, 10.4), (0.4, 3.6, 0), to=(0.4, 4.2, 9.4), fov=48), autoShots=False)

# ---------------- STAKES ----------------
st.sc('street', "Then the Fire Festival was announced. Every dragon breathes on the giant lantern. Biggest flame *wins.*",
      P('sign', -0.2, 0, 1.2, lines=['FIRE FESTIVAL', 'BIGGEST FLAME WINS', 'SATURDAY'], lift=1.6, w=3.4, h=2.4, bg='#1d1630', ink='#ffcd1f', border='#ff4f6d'),
      theo(2.4, 1.6, 'idle', 'shock', ry=-0.5), shoulder(2.4, 1.6, rot=(0, -2, 0)), P('fire', 1.4, 6.2, -6, s=.6), o={'time': 'golden'}, hud={1: H("FESTIVAL IN:", "10 DAYS", bg='#e0283a', pos='top2')},
      sfx=[[0.4, 'bong', .6]], cam=cam((0.6, 4, 10), (0.6, 3.2, 1), to=(0.6, 3.8, 9), fov=48), autoShots=False)
st.sc('street', "And the smallest flame gets put on the town's big screen. With a *clown* *horn.*",
      P('billboard', 0, 0, -3, text='SMALLEST', text2='FLAME'), theo(1.8, 1.2, 'scared', 'scared', ry=-0.5), shoulder(1.8, 1.2), o={'time': 'golden'}, sfx=[[2.8, 'sad', .6]],
      cam=cam((1, 6, 12), (0.4, 8.2, -3), to=(1, 6, 11), fov=50), autoShots=False)

# ---------------- TRAINING (fails) ----------------
st.sc('park', "So I trained him. Day one. Breathe fire! He sneezed. *Bubbles.* Day five. Breathe *FIRE!* Bubbles.",
      theo(1.4, 1, 'point', 'angry', ry=-0.7), nugget(-0.8, 1.2, 1.2, rot=(0, -0.4, 0), s=0.34), sneeze(-0.5, 1.8, 1.2, n=26, h=4),
      P('crate', -0.8, 0.4, 1.2, w=1.2, h=.8, d=1), P('candle', -2.2, 0.8, 1.0), o={'time': 'afternoon'}, hud={1: H("DAY", "1", bg='#7a4cff', pos='top2')},
      sfx=[[2.0, 'pop', .7], [2.2, 'pop', .6], [5.2, 'pop', .7]], cards=[CARD('DAY 5', 3.4, dur=1)],
      cam=cam((0.2, 4.2, 9), (0.2, 3.2, 1), to=(0.2, 4, 8.4), fov=48), autoShots=False)
st.sc('park', "Day nine. He tried *so* hard. One tiny bubble. Shaped like a *heart.* I almost cried.",
      theo(1.2, 1, 'sit', 'cry', ry=-0.6, y=0), nugget(-0.6, 1.2, 1.2, rot=(0, -0.6, 0), s=0.34), P('crate', -0.6, 0.4, 1.2, w=1.2, h=.8, d=1),
      o={'time': 'sunset'}, hud={1: H("DAY", "9", bg='#7a4cff', pos='top2')}, sfx=[[2.6, 'pop', .5]],
      fx=[FX('hearts', 2.4, dur=2, pos=[-0.4, 2.6, 1.3], r=40)], cam=cam((0.2, 3.8, 8.4), (0.2, 3, 1), to=(0.2, 3.6, 7.8), fov=46), autoShots=False)
st.sc('room', "So I tucked him back in my scarf and said, just stay in there. Okay? He didn't sneeze. Not once. Not even at *dinner.*",
      theo(0, 1, 'sad', 'sad'), nugget(0.25, 3.0, 1.75, s=0.22), P('candle', 1.6, 0, 1.6),
      o={'night': True, 'furniture': ['bed', 'lamp', 'poster', 'rug'], 'blanket': '#7a4cff'}, sfx=[[4.6, 'sad', .5]], hud={1: H("FESTIVAL IN:", "1 DAY", bg='#e0283a', pos='top2')},
      fx=[FX('tint', 0, color='rgba(40,60,140,.5)')], cam=cam((0, 4.2, 8.4), (0, 3.6, 1), to=(0, 4, 7.6), fov=44), autoShots=False)

# ---------------- MENTOR ----------------
st.sc('room', "Grandma saw. <<af_heart|Theo. A dragon hides when its kid is hiding. Not the other way around.>>",
      gran(-1.2, 0.6, 'talk', 'smile', ry=0.5), theo(1.2, 1, 'idle', 'sad', ry=-0.5), nugget(1.45, 3.0, 1.75, s=0.22), P('candle', 0, 0, 2),
      o={'night': True, 'wall': '#ffd9b8', 'furniture': ['sofa', 'lamp', 'frames', 'clock', 'plant']}, fx=[FX('sparkle', 0.85, on='gran', r=110)],
      cam=cam((0, 4.4, 10), (0, 3.6, 0.8), to=(0, 4.2, 9), fov=46), autoShots=False)

# ---------------- FESTIVAL ----------------
st.sc('street', "Festival night. Brock went last. Inferno breathed so hard, the lantern lit up. And so did the stage. And the *bakery.*",
      brock(-2.4, 1, 'cheer', 'evil', ry=0.6), inferno(0.6, 0, rot=(0, -1.2, 0), s=1.8), P('fire', 2.4, 0, -6.4, s=1.6, r=2), P('fire', -1.4, 0, -6.2, s=1.2, r=1.6), P('fire', 0, 0, -4, s=1.4), theo(4.2, 2.6, 'scared', 'scared', ry=-0.4), shoulder(4.2, 2.6),
      o=FEST(), hud={0: None, 1: H("LIVE:", "FIRE FESTIVAL", bg='#e0283a', pos='top2')}, sfx=[[0.6, 'whoosh', .8], [6.2, 'boom', .9]], crowd=CR(10, [-10, 10, 7, 10], 'idle', ry=BACK, exprs=['joy']),
      cam=cam((0, 11, 18), (0, 3, -3), to=(0, 10, 16.4), fov=48, k=1.0), autoShots=False)
st.sc('street', "Everyone panicked. Every kid yelled, put it out! Forty fire dragons. Trying to put out a fire. With *fire.* It got *worse.*",
      P('dragon', -3, 3, -1, rot=[0, 0.8, 0], s=1.1, color='#3a8bff', fly=True), P('dragon', 3.2, 3.4, -1.4, rot=[0, 2.4, 0], s=1.1, color='#7a4cff', fly=True), P('dragon', 0.4, 5, -2.6, rot=[0, 1.57, 0], s=1, color='#ff7ab0', fly=True),
      P('fire', 0, 0, -6, s=2.2, r=3), P('fire', -4, 0, -5.6, s=1.6, r=2), P('fire', 4, 0, -5.4, s=1.6, r=2), P('fire', 0.4, 3.2, -1.8, s=0.8),
      o=FEST(), shake=1.0, crowd=CR(10, [-10, 10, 7, 10], 'idle', ry=BACK, exprs=['scared', 'shock']), sfx=[[0.3, 'gasp', .8], [6.6, 'boom', 1]],
      fx=[FX('zoom', 6.5, 0.6)], cam=cam((0, 10, 18), (0, 3.4, -3), to=(0, 9.4, 16.4), fov=50, k=1.0), autoShots=False)

# ---------------- THE FLIP ----------------
st.sc('street', "And I remembered what Grandma said. So for the first time, I took Nugget out of my scarf. In front of *everybody.*",
      theo(0, 1, 'hold', 'angry', hold={'type': 'dragon', 's': .34, 'color': '#3ecf6e', 'belly': '#fff3a0', 'off': [0, -2.1, .9], 'rot': [0, -1.57, 0]}), P('fire', 0, 0, -7, s=1.8, r=3),
      o=FEST(), sfx=[[5.4, 'boom', .8]], fx=[FX('sparkle', 0.75, pos=[0, 3.0, 1.9], r=90)],
      cam=cam((0, 4.4, 9), (0, 3.8, 1), to=(0, 4.2, 8), fov=46), autoShots=False)
st.sc('street', "Brock laughed. <<am_puck|What's he gonna do? Bubble it?>> Yes. Yes he *was.*",
      brock(-0.9, 0.6, 'laugh', 'laughcry', ry=0.6), theo(1.1, 1, 'hold', 'smug', ry=-0.5, hold={'type': 'dragon', 's': .34, 'color': '#3ecf6e', 'belly': '#fff3a0', 'off': [0, -2.4, .8], 'rot': [0, -1.57, 0]}),
      P('fire', 0, 0, -7, s=1.8, r=3), o=FEST(), sfx=[[3.8, 'ding', .7]], fx=[FX('bubble', 1.02, pos=[-0.9, 7.6, 0.6], text='Bubble it? LOL', size=32)],
      cam=cam((0, 4.8, 10.6), (0, 4.2, 0.8), to=(0, 4.6, 9.6), fov=46), autoShots=False)
st.sc('street', "Nugget took the biggest breath of his life. And sneezed. A wall of bubbles. Thousands of them. And bubbles are *water.*",
      theo(0.6, 0.4, 'hold', 'shock', ry=0.25, keep=True, hold={'type': 'dragon', 's': .34, 'color': '#3ecf6e', 'belly': '#fff3a0', 'off': [0, -2.4, .8], 'rot': [0, -1.57, 0]}),
      P('bubbles', 0.8, 2.4, 1.6, r=3, h=8, n=120, speed=.5, spread=1.4), P('bubbles', -2, 1, -3, r=3, h=7, n=60, speed=.4),
      P('fire', 0, 0, -6, s=2.2, r=3, show=[0, .7]), P('fire', -4, 0, -5.6, s=1.6, r=2, show=[0, .55]), P('fire', 4, 0, -5.4, s=1.6, r=2, show=[0, .6]),
      o=FEST(), sfx=[[1.6, 'whoosh', .9], [2.0, 'pop', .8], [2.2, 'pop', .8], [2.4, 'pop', .8], [7.4, 'bong', .7]],
      cam=cam((0.6, 4.6, 13), (0.6, 4.4, -2), to=(0.6, 4.6, 11.4), fov=52, k=1.0), autoShots=False)
st.sc('street', "The fire went out. The bakery was saved. The baker cried into a *sandwich.*",
      A('dad', 0, 1, 'hold', 'cry', look={'hat': 'top', 'hatColor': '#ffffff', 'shirt': '#ffffff', 'tag': 'BAKER'}, hold={'type': 'sandwich', 'scale': .6, 'off': [0, -2.1, .5]}), P('bubbles', 0, 0, -2, r=4, h=7, n=50, speed=.25),
      o=FEST(), sfx=[[3.6, 'sad', .4]], fx=[FX('bubble', 1.4, on='dad', text='MY BAKERY!!', size=32)], cam=cam((0, 4.6, 10), (0, 4.4, 0.6), to=(0, 4.4, 9), fov=44), autoShots=False)

# ---------------- TWIST + PAYOFF ----------------
st.sc('street', "Then Inferno sneezed too. *Bubbles.* Turns out every dragon can do it. They just never tried. Because everybody laughs at *bubbles.*",
      inferno(-0.4, -1, rot=(0, -1.3, 0), s=1.8), P('bubbles', 1.6, 4.8, -0.6, r=1.4, h=6, n=70, speed=.45), brock(2.6, 1.2, 'shock', 'shock', ry=-0.6), theo(-2.6, 1.6, 'laugh', 'joy', ry=0.5), shoulder(-2.6, 1.6),
      o=FEST(), sfx=[[1.2, 'boom', .9], [1.4, 'pop', .7]], fx=[FX('zoom', 1.1, 0.5)],
      cam=cam((0.6, 5, 13), (0.6, 4, -1), to=(0.6, 4.8, 12), fov=50), autoShots=False)
st.sc('street', "And this year's smallest flame on the big screen? *Inferno.* Clown horn. Brock's face? *Priceless.*",
      P('billboard', 0, 0, -3.4, text='SMALLEST', text2='INFERNO'), brock(0.4, 1, 'sad', 'cry', ry=0), shoulder(-2.2, 0.4),
      o=FEST(time='dusk'), sfx=[[2.6, 'sad', .7], [4.6, 'boom', .8]], cam=cam((0.2, 6, 13), (0.2, 6.4, -3), to=(0.2, 5, 10), fov=50, k=1.0), autoShots=False)
st.sc('street', "Nugget got a firefighter badge. Inferno? He works at the marshmallow stand now.",
      theo(-1.4, 1, 'cheer', 'joy'), shoulder(-1.4, 1, rot=(0, -1.0, 0)), P('truck', 3.6, 0, -2.6, color='#e0283a', cab='#e0283a', text='FIRE DEPT'),
      inferno(3.6, -1.6, rot=(0, -1.3, 0), s=1.1), P('sign', 3.6, 0, 0.6, lines=['MARSHMALLOWS'], w=2.6, h=1.2), o=FEST(time='dusk'), crowd=CR(10, [-10, 10, -5.5, -3.5], 'cheer', exprs=['joy', 'star']),
      sfx=[[0.6, 'scratch', .6], [1.4, 'cheer', .9]], fx=[FX('confetti', 0.15), FX('sparkle', 2.4, pos=[-0.45, 4.1, 1.1], r=90)],
      cam=cam((1, 4.6, 12), (1, 3.8, 0.4), to=(1, 4.4, 11), fov=50), autoShots=False)
st.sc('room', "And my scarf? Nugget doesn't live there anymore. He lives on my *head.* Which is worse. He sneezes in my hair every *morning.*",
      theo(0, 1, 'laugh', 'laughcry'), nugget(0, 5.6, 1, rot=(0, -1.57, 0), s=0.3), sneeze(0.4, 6, 1.1, n=20),
      o={'furniture': ['bed', 'lamp', 'poster', 'rug'], 'blanket': '#7a4cff'}, hud={0: H("NUGGET'S SIZE:", "HERO", bg='#1d9a5a'), 1: None},
      sfx=[[6.4, 'pop', .8], [6.6, 'pop', .7]], cam=cam((0, 5, 9.4), (0, 4.6, 1), to=(0, 5, 8.6), fov=46), autoShots=False)

st.save()
