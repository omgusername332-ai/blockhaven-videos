import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('025', 'sandcastle-cup', 'The Sandcastle Cup', 'epic', 'Underdog',
    "He Only Had a Cracked Cup… and Won the Sandcastle Contest 🏰🌊 #shorts",
    "Rex had power shovels, three helpers and $500 castle molds. Theo had a cracked cup and a spoon. One hour before the tide. But Theo knew something nobody else did. 🌊\n\nWould you have built where Theo built?",
    "#shorts #blockhaven #underdog #beach #animation #animatedstory #storytime #3danimation")

def theo(x, z, anim='idle', face='happy', **kw): return A('kid', x, z, anim, face, id='theo', **kw)
def rex(x, z, anim='idle', face='smug', **kw): return A('bully', x, z, anim, face, id='rex', **kw)
HELP = {'shirt': '#ff3b3b', 'pants': '#2a2a3a'}
BEACH = {'time': 'afternoon'}
def tide(n_from, n_to, **kw): return {0: H("TIDE IN:", "{n} MIN", frm=n_from, to=n_to, bg='#3a8bff', **kw)}
LITTLE = lambda n, area, anim='cheer', **kw: CR(n, area, anim, scale=.7, exprs=['happy', 'star', 'joy'], **kw)
REXCASTLE = P('castle', -7, 0, -7, s=1.6, big=True, flag='#ff3b3b', roof='#ff3b3b')

# ---------- ACT 1 ----------
st.sc('beach', "Every summer, Blockhaven holds the Sandcastle Cup. One hour. One rule. When the tide comes in, whatever's still *standing,* wins.",
      o=BEACH, crowd=CR(22, [-14, 14, -8, 2], 'cheer', exprs=['happy', 'star', 'joy']), props=[P('sign', 0, 0, -3, lines=['SANDCASTLE', 'CUP'], w=4, h=2, lift=1.6, bg='#ffcd1f', ink='#1d1630', border='#ff4f6d', frame='#8a5a36')],
      cam=cam((0, 9, 22), (0, 2, -6), to=(0, 7, 17), fov=44), hud=tide(60, 60), cards=[CARD('BEACH DAY', 0.1, dur=1.6, color='#7fd4ff')])
st.sc('beach', "Rex showed up with three helpers. Two power shovels. And five hundred dollars of castle *molds.*",
      rex(0, -4, 'laugh', 'smug'), *[A('kid', x, -5, 'cheer', 'evil', look=HELP, ry=0.2 * x) for x in (-3, 3, 5)], P('crate', -2, 0.7, -2.6, color='#ff3b3b'), P('crate', 2, 0.7, -2.6, color='#ff3b3b'),
      o=BEACH, hud={**tide(60, 59), 1: H("REX'S BUDGET:", "${n}", frm=0, to=500, count=1.6, delay=2.4, bg='#ff3b3b', pos='top2')})
st.sc('beach', "Theo showed up with a cracked plastic cup... and a spoon from his kitchen.",
      theo(0, -3, 'idle', 'smile'), P('glow', 0.8, 2.8, -2.3, r=.25, color='#ffffff', i=0.5), o=BEACH,
      hud={1: H("THEO'S BUDGET:", "$0", bg='#3ecf6e', pos='top2')}, fx=[FX('zoom', 0.6, 1)])
st.sc('beach', "The whole beach laughed. Even the seagulls sounded like they were *laughing.*",
      rex(0, -4, 'laugh', 'laughcry'), crowd=CR(16, [-12, 12, -8, 2], 'laugh', lookAt=[0, -4], exprs=['laughcry', 'joy']),
      props=[P('bird', -4, 7, -6, to=[6, 8, -8], color='#ffffff', scale=1.4), P('bird', 2, 8, -9, to=[12, 9, -10], color='#ffffff', scale=1.2)], o=BEACH)

# ---------- ACT 2 ----------
st.sc('beach', "Theo built his first tower right next to Rex. Ten minutes of careful work. Then Rex *kicked* it. Oops.",
      theo(1.6, -5, 'idle', 'shock', at=[[3.2, 'sad', 'cry']]), rex(-1.6, -5, 'run', 'evil', ry=1, at=[[3, 'laugh', 'evil']]), P('castle', 0, 0, -6.4, s=.6, to=[0, -1.4, -6.4]),
      o=BEACH, hud=tide(50, 50), fx=[FX('flash', 0.62, 0.2)], shake=0)
st.sc('beach', "Theo picked up his cup. And walked away. Everyone thought he *quit.*",
      theo(0, -4, 'walk', 'sad', ry=FRONT, to=(0, 4)), o=BEACH, crowd=CR(10, [-12, 12, -8, -2], 'point', lookAt=[0, 0], exprs=['laughcry', 'smug']),
      cam=cam((0, 4, 14), (0, 3, -1), to=(0, 3.8, 11)))
st.sc('beach', "But Theo didn't quit. He walked all the way up the beach. Way up near the *boardwalk.*",
      theo(-2, 4, 'walk', 'smug', ry=-2.4, to=(-5, 6)), o=BEACH, cam=cam((4, 5, 16), (-3, 2.6, 4), to=(3, 4.6, 14)),
      props=[P('sign', -9, 0, 6.6, lines=['BOARDWALK'], w=3, h=.9, lift=2.4, bg='#ffffff', ink='#3a8bff', frame='#8a5a36')])
st.sc('room', "Because the night before, Theo had been at the library. Reading the *tide* *table.*",
      theo(0, 1, 'idle', 'smug'), P('book', 0, 2.6, 2.2, rot=[0.4, 0, 0]), o={'night': True, 'furniture': ['shelf', 'desk', 'lamp', 'plant', 'frames'], 'deskX': 4, 'wall': '#c9e4c0'},
      cards=[CARD('THE NIGHT BEFORE', 0, dur=1.4)], hud={0: None, 1: None})
st.sc('room', "The old sign at the beach said high tide was at four. But the book said three twelve. *Forty-eight* *minutes* *early.*",
      theo(0, 1, 'idle', 'shock'), P('book', 0, 3.8, 2.2, rot=[1.2, 0, 0], scale=1.5), o={'night': True, 'furniture': ['shelf', 'desk', 'lamp', 'plant', 'frames'], 'deskX': 4, 'wall': '#c9e4c0'},
      cam=cam((0, 4.6, 5.4), (0, 3.8, 2.2), to=(0, 4.4, 4.6), fov=42), autoShots=False, fx=[FX('ring', 0.6, 1.4, pos=[0.4, 3.8, 2.2], color='#d9364a')],
      hud={0: H("REAL HIGH TIDE:", "3:12 PM", at=0.55, bg='#d9364a')})

# ---------- ACT 3 ----------
st.sc('beach', "So Theo built up high. Slowly. One cupful at a time. And then a little kid sat down next to him.",
      theo(-4, 5, 'idle', 'happy'), A('kid', -1.6, 5.6, 'idle', 'shock', ry=-0.8, scale=.7, look={'shirt': '#ff9ec1', 'hairType': 'buns', 'hair': '#8a4a2a'}), P('castle', -3, 0, 3.4, s=.5),
      o=BEACH, hud=tide(35, 30, delay=1))
st.sc('beach', "Theo didn't laugh at her. He gave her his spoon. And showed her how. Then two more kids came. Then *ten.*",
      theo(-4, 5, 'talk', 'joy'), P('castle', -3, 0, 3.4, s=.7),
      *[P('castle', x, 0, z, s=.35) for x, z in [(-8, 4), (0, 6), (2, 3.5), (-10, 7)]], crowd=LITTLE(12, [-11, 4, 2.5, 8], lookAt=[-4, 5], clearW=1.6), o=BEACH,
      hud={0: H("TIDE IN:", "25 MIN", bg='#3a8bff'), 1: H("THEO'S TEAM:", "{n}", frm=1, to=12, count=2.4, delay=2.2, bg='#3ecf6e', pos='top2')})
st.sc('beach', "Down by the water, Rex's castle was twelve feet tall. The judges *gasped.*",
      rex(-3, -4, 'cheer', 'evil'), REXCASTLE, crowd=CR(14, [-2, 12, -7, -1], 'shock', lookAt=[-7, -7], exprs=['shock', 'star']), o=BEACH,
      cam=cam((4, 3, 7), (-7, 5, -7), to=(3, 3.4, 5), fov=46), hud={1: H("REX'S CASTLE:", "{n} FT", frm=2, to=12, count=2, delay=1, bg='#ff3b3b', pos='top2')},
      fx=[FX('burst', 0.5, 1.6, x=.35, y=.35)])
st.sc('beach', "Theo's castle? Two feet. Rex walked all the way up just to say it. *Pathetic.*",
      theo(-4, 5, 'idle', 'neutral'), rex(-1, 6.4, 'point', 'smug', ry=-1.2), P('castle', -3.2, 0, 3.8, s=.7),
      o=BEACH, fx=[FX('bubble', 0.62, on='rex', text='PATHETIC.', color='#d9364a')])

# ---------- ACT 4: twist ----------
st.sc('beach', "Three ten. The lifeguard looked up. And blew his whistle. *Hard.*",
      A('dad', 22, -9.6, 'shock', 'shock', y=4.2, look={'shirt': '#ff3b3b', 'hairType': 'short', 'hair': '#e8b030'}), o={'time': 'golden'},
      cam=cam((12, 6.4, 1), (22, 6.4, -11.4), to=(13.4, 6.4, -1), fov=40), autoShots=False, hud={0: H("TIME:", "3:10 PM", bg='#d9364a')}, fx=[FX('ring', 0.7, 1.2, x=.6, y=.32)])
st.sc('beach', "The tide came in. Forty-eight minutes early. A wave the size of a *bus.*",
      P('wave', 0, 0, -26, to=[0, 0, -6], h=2.6, d=8), REXCASTLE, P('castle', 4, 0, -7, s=1, flag='#3a8bff'), P('castle', 10, 0, -6, s=.9),
      o={'time': 'golden'}, crowd=CR(16, [-14, 14, -4, 1], 'run', ry=0, exprs=['scared', 'shock']), cam=cam((0, 10, 16), (0, 1, -10), to=(0, 9, 13)), autoShots=False,
      fx=[FX('speed', 0.4, dir='v', rev=True)], shake=99)
st.sc('beach', "Rex's twelve-foot castle melted like ice cream. Every castle on the beach was *gone.*",
      rex(-4, -3, 'scared', 'cry'), P('castle', -7, 0, -7, s=1.6, big=True, flag='#ff3b3b', roof='#ff3b3b', to=[-7, -6, -7]), P('wave', 0, -0.6, -8, h=2.2, d=6),
      o={'time': 'golden'}, hud={1: H("REX'S CASTLE:", "{n} FT", frm=12, to=0, count=2.4, delay=.6, bg='#ff3b3b', pos='top2')}, fx=[FX('rain', 0, n=40)])
st.sc('beach', "Every castle... except one. Way up by the boardwalk, one tiny castle was still *standing.*",
      P('castle', -3.2, 0, 3.8, s=.7, flag='#3ecf6e'), theo(-7, 5.2, 'cheer', 'star', ry=0.5),
      P('rays', -3.2, 2, 3.4, s=12), crowd=LITTLE(12, [-11, 4, 4.6, 7], lookAt=[-3.2, 3.8], clearW=2.4), o={'time': 'golden'}, cam=cam((-3.2, 6, 22), (-3.2, 2.2, 4), to=(-3.2, 5.4, 19), fov=44), autoShots=False,
      fx=[FX('burst', 0.4, 2, x=.5, y=.5), FX('sparkle', 0.4)])

# ---------- ACT 5: payoff ----------
st.sc('beach', "Theo won the Sandcastle Cup. But he didn't hold it up alone. He held it up with *twelve* little builders.",
      theo(-4, 5, 'cheer', 'joy'), P('trophy', -4, 6.2, 5.2, spin=1.4), crowd=LITTLE(12, [-11, 4, 2.5, 7], lookAt=[-4, 5], clearW=2.4),
      o={'time': 'sunset', 'theme': 'festival'}, fx=[FX('confetti', 0)], autoShots=False, cam=cam((-4, 6, 20), (-4, 4.2, 5), to=(-4, 5.6, 17), fov=42), hud={0: H("WINNER:", "THEO", bg='#ffb020'), 1: H("THEO'S TEAM:", "13", bg='#3ecf6e', pos='top2')})
st.sc('beach', "Rex walked up, soaking wet. How did you *know?* Theo shrugged. I read the tide table.",
      rex(-1.4, 4.6, 'sad', 'cry', ry=0.6, look={'shirt': '#3a4a6a'}), theo(1.6, 4.8, 'talk', 'smile', ry=-0.6), o={'time': 'sunset'},
      fx=[FX('rain', 0, n=20, dur=1.5)])
st.sc('beach', "Then he handed Rex the spoon. Next year... want to be on my *team?*",
      rex(-1.4, 4.6, 'idle', 'love', ry=0.6, look={'shirt': '#3a4a6a'}), theo(1.6, 4.8, 'idle', 'joy', ry=-0.6), P('glow', 0.2, 2.8, 5.2, r=.2, color='#ffffff', i=1),
      o={'time': 'sunset'}, fx=[FX('hearts', 0.5, x=.5, y=.45, r=200)], cam=cam((0, 4.4, 12), (0, 3.6, 4.6), to=(0, 4.2, 10)))

st.save()
