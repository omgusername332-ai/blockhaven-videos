import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('037', 'snowman-closer', 'The Snowman Moved Closer', 'spooky', 'Scary',
    "Every Morning, the Snowman Was One House Closer… ☃️😨 #shorts",
    "Monday, the snowman was at the end of the street. Tuesday, one house closer. By Friday, it was standing at Milo's front door. And it wanted something back. ☃️👀\n\nWould you give it back?",
    "#shorts #blockhaven #scary #horrorstory #creepy #snowman #animation #animatedstory")

SNOW = lambda t='morning', **o: {'theme': 'snow', 'time': t, **o}
def man(x, z, **kw): return P('snowman', x, 0, z, **kw)
def milo(x, z, anim='idle', face='worried', look=None, **kw): return A('milo', x, z, anim, face, id='milo', look=look or {'shirt': '#7a4cff'}, **kw)
SCARF = {'shirt': '#7a4cff', 'hood': '#e0283a'}
def DIST(n, **kw): return {0: H("SNOWMAN DISTANCE:", f"{n} HOUSES" if n != 1 else "1 HOUSE", bg='#3a8bff', **kw)}
def ROW(x): return cam((x + 3.6, 4.2, 5.4), (x, 2.6, -2), to=(x + 3, 4, 4.6), fov=44)

# ---------- ACT 1 ----------
st.sc('street', "On the first snow day, the kids built a snowman at the end of Maple Street. Milo gave it a carrot nose... and took its red *scarf.*",
      man(-30, -2), milo(-27, 0.8, 'laugh', 'smug', ry=-0.8, look=SCARF), A('pia', -33, 0.6, 'cheer', 'happy', ry=0.6), o=SNOW(), fx=[FX('snow', 0)],
      cam=cam((-30, 5, 10), (-30, 3, -2), to=(-29.6, 4.6, 8.6)), hud=DIST(6))
st.sc('street', "It looks better on me, he laughed. The snowman just stared with its little coal *eyes.*",
      man(-30, -2), o=SNOW(), cam=cam((-30, 3.6, 2.6), (-30, 3.2, -2), to=(-30, 3.6, 1.8), fov=38), autoShots=False, fx=[FX('snow', 0), FX('vignette', 0.5)])
st.sc('street', "Tuesday morning, Milo looked out the window. The snowman was *one* *house* *closer.*",
      man(-24, -2), o=SNOW(), cam=ROW(-24), autoShots=False, hud=DIST(5), cards=[CARD('TUESDAY', 0, dur=1.2)], fx=[FX('snow', 0, n=40), FX('ring', 0.55, 1.2, x=.32, y=.52, color='#ff3b3b')])
st.sc('street', "Probably some kids pushing it around, Dad said. Nobody pushes a snowman, Milo whispered. It doesn't have *tracks.*",
      A('dad', -1.6, 0.6, 'talk', 'smile', ry=0.5), milo(1.6, 0.8, 'idle', 'scared', ry=-0.5, look=SCARF), man(-12, -2), o=SNOW(), fx=[FX('snow', 0, n=40)])

# ---------- ACT 2: closer ----------
st.sc('street', "Wednesday. Four houses away. Thursday. *Three.* And every morning, it was facing Milo's window.",
      man(-12, -2, rot=[0, 0.4, 0]), o=SNOW('golden'), cam=ROW(-12), autoShots=False, hud={0: H("SNOWMAN DISTANCE:", "{n} HOUSES", frm=4, to=3, delay=2.4, bg='#3a8bff')},
      cards=[CARD('WEDNESDAY', 0, dur=1.1), CARD('THURSDAY', 1.7, dur=1.1)], fx=[FX('snow', 0, n=40)])
st.sc('room', "Thursday night, Milo set up his camera at the window. Recording all night. He'd *catch* it.",
      milo(2, 0.6, 'idle', 'angry', ry=BACK, look=SCARF), P('phone', 3.4, 4.4, -4.8, rot=[0, 0.3, 0]), o={'night': True, 'furniture': ['bed', 'desk', 'lamp', 'poster', 'plant'], 'blanket': '#7a4cff'},
      fx=[FX('vignette', 0)], cam=cam((-1, 5, 4), (3, 4.6, -5), to=(-0.4, 5, 3)), autoShots=False)
st.sc('room', "In the morning, he played it back. Midnight. One A.M. Two A.M. Nothing moved. Then the screen *glitched.*",
      milo(0, 1, 'idle', 'scared', look=SCARF), P('tv', 0, 4.6, -5.7, lines=['REC  2:59 AM', 'NOTHING...'], bg='#1d1630', ink='#ff3b3b'), o={'furniture': ['desk', 'lamp', 'plant'], 'tvX': 0},
      fx=[FX('glitch', 0.75, 0.8)], hud={0: H("CAMERA:", "{n}:00 AM", frm=12, to=2, count=3, delay=.4, bg='#1d1630')})
st.sc('room', "Three A.M. The snowman was at the end of the street. Three-oh-one... it was *two* *houses* *away.* No footprints. No movement. It was just... *there.*",
      P('tv', 0, 4.6, -5.7, lines=['REC  3:01 AM', 'IT MOVED.'], bg='#1d1630', ink='#ff3b3b', scale=1.4), o={'furniture': ['lamp'], 'tvX': 0, 'bare': True, 'night': True},
      cam=cam((0, 4.6, -1.2), (0, 4.6, -5.7), to=(0, 4.6, -2.2), fov=42), autoShots=False, fx=[FX('glitch', 0.3, 0.6), FX('vignette', 0)], hud=DIST(2))

# ---------- ACT 3: the door ----------
st.sc('street', "Friday morning, Milo opened the front door... and screamed.",
      milo(0, 2.4, 'shock', 'scared', ry=BACK, look=SCARF), man(0, -1, scale=1.2), o=SNOW(), cam=cam((4.4, 4.6, 6), (0, 3.4, 0), to=(4, 4.4, 5)), autoShots=False,
      hud=DIST(0), cards=[CARD('FRIDAY', 0, dur=1)], fx=[FX('flash', 0.5, 0.25), FX('zoom', 0.5, 1)])
st.sc('street', "It was standing on the welcome mat. Close enough to touch. Its coal eyes were looking at his *neck.*",
      man(0, -1, scale=1.2), o=SNOW(), cam=cam((0, 4.2, 2.4), (0, 4.2, -1), to=(0, 4.2, 1.6), fov=38), autoShots=False, fx=[FX('vignette', 0), FX('ring', 0.6, 1.2, x=.5, y=.38, color='#ff3b3b')])
st.sc('street', "At its feet, written in the snow, were two words. *GIVE* *BACK.*",
      man(0, -1, scale=1.2), P('snowtext', 0, 0, 1.6, text='GIVE\nBACK', w=4, h=3.4, color='rgba(200,30,40,.85)'), o=SNOW(), cam=cam((0, 8.4, 7.4), (0, 0, 1.4), to=(0, 8, 6.6)), autoShots=False,
      fx=[FX('vignette', 0)])

# ---------- ACT 4: twist ----------
st.sc('street', "Milo looked down. The red scarf. He'd been wearing it all week. He'd never even taken it *off.*",
      milo(0, 1, 'idle', 'shock', look=SCARF), o=SNOW(), cam=cam((0, 4.2, 4), (0, 3.6, 1), to=(0, 4, 3.2), fov=40), autoShots=False, fx=[FX('ring', 0.4, 1.4, x=.5, y=.62, color='#ff3b3b')])
st.sc('street', "With shaking hands, he unwound it... and wrapped it around the snowman's *neck.*",
      milo(0, 1.4, 'idle', 'scared', ry=BACK), man(0, -1, scale=1.2), P('box', 0, 3.3, -1, w=1.3, h=.3, d=1.3, color='#e0283a'), o=SNOW(), fx=[FX('snow', 0, n=40)])
st.sc('street', "The wind stopped. The street went silent. And for just a second... the snowman *smiled.*",
      man(0, -1, scale=1.2), P('box', 0, 3.3, -1, w=1.3, h=.3, d=1.3, color='#e0283a'), o=SNOW('golden'), cam=cam((0, 4.2, 3), (0, 4, -1), to=(0, 4.2, 2.2), fov=38),
      autoShots=False, fx=[FX('sparkle', 0.4, x=.5, y=.4, r=160), FX('bubble', 0.62, pos=[0, 4.6, -1], text=':)', size=52)])

# ---------- ACT 5: ending ----------
st.sc('street', "Saturday morning, it was back at the end of the street. Right where they built it. Scarf on. Happy.",
      man(-30, -2), P('box', -30, 2.8, -2, w=1.1, h=.25, d=1.1, color='#e0283a'), o=SNOW(), cam=ROW(-30), autoShots=False, hud=DIST(6, at=0.2), fx=[FX('snow', 0, n=30)])
st.sc('street', "Milo finally breathed. Then he reached for his favorite yellow cap... and it was *gone.*",
      A('milo', 0, 1, 'idle', 'shock', look={'cap': None, 'shirt': '#7a4cff'}), o=SNOW(), fx=[FX('zoom', 0.6, 1)])
st.sc('street', "At the end of Maple Street, the snowman was wearing it. And this morning... it was *one* *house* *closer.*",
      man(-24, -2), P('box', -24, 2.8, -2, w=1.1, h=.25, d=1.1, color='#e0283a'), P('box', -24, 4.05, -2, w=1, h=.35, d=1, color='#ffcd1f'),
      o=SNOW(), cam=cam((-24, 4.4, 4), (-24, 3.6, -2), to=(-24, 4.2, 3)), autoShots=False, hud=DIST(5, at=0.6),
      fx=[FX('vignette', 0), FX('glitch', 0.7, 0.5)], cards=[CARD('NEVER TAKE', 0.78, sub="A SNOWMAN'S THINGS", dur=1.8, color='#ff3b3b')])

st.save()
