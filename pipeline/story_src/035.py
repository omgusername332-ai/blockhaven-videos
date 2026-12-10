import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('035', 'picked-last', 'Picked Last', 'epic', 'Underdog',
    "He Was ALWAYS Picked Last for Dodgeball… Then It Was Him vs. 6 🔴 #shorts",
    "Sam got picked last 40 times in a row. Too small. Too slow. But Sam had a secret: five older sisters and years of flying pillows. Then came the tournament final: Sam vs. six. 🔴\n\nWere you ever picked last?",
    "#shorts #blockhaven #underdog #dodgeball #animation #animatedstory #storytime #sports")

SAM = {'shirt': '#ff8a3d', 'hair': '#5a3a24', 'pants': '#3a3a6a'}
def sam(x, z, anim='idle', face='worried', **kw): return A('kid', x, z, anim, face, look=SAM, id='sam', **kw)
BLUE = {'shirt': '#3a8bff', 'stripe': '#ffffff', 'pants': '#2b3a7a'}
RED = {'shirt': '#e0283a', 'stripe': '#ffffff', 'pants': '#7a1a2a'}
def team(look, xs, z, anim='idle', expr='smug', ry=0, **kw):
    return [A('kid', x, z + (i % 2) * 1.2, anim, expr, look={**look, 'hair': ['#1f1a1a', '#e8b030', '#8a4a2a', '#c0392b'][i % 4], 'hairType': ['short', 'spiky', 'buns', 'long'][i % 4]}, ry=ry, **kw) for i, x in enumerate(xs)]
GYM = {'banner': 'DODGEBALL TOURNAMENT', 'score': ['BLUE vs RED', 'FINAL'], 'wall': '#3a2a5a'}
STANDS = lambda n=20, anim='cheer', ex=('happy', 'shock'): [CR(n // 2, [-14, 14, -9.6, -9.6], anim, y=0.9, ry=0, exprs=list(ex), seed=5, clear=False, gap=1.6),
                                                           CR(n - n // 2, [-14, 14, -13.2, -13.2], anim, y=2.7, ry=0, exprs=list(ex), seed=6, clear=False, gap=1.6)]
def BALL(x, z, tx, tz, at=0.2, end=0.5, y=3, ty=3, arc=0.6): return P('ball', x, y, z, to=[tx, ty, tz], toAt=at, toEnd=end, arc=arc, r=.5, color='#e0283a')
def D(frm, to=None, **kw): return {0: H("DODGES:", "{n}", frm=frm, to=frm if to is None else to, bg='#ff8a3d', **kw)}
def LEFT(b, r, **kw): return {1: H("BLUE:", str(b), bg='#3a8bff', pos='top2', **kw), 2: H("RED:", str(r), bg='#e0283a', pos='top3', **kw)}

# ---------- ACT 1 ----------
st.sc('court', "Every Friday, the gym teacher picked two captains. And every Friday, Sam was picked *last.*",
      sam(0, 2, 'sad', 'sad'), A('bully', -5, -2, 'point', 'smug', ry=0.6, look=RED), *team(BLUE, [-3, -1, 1, 3], -3, 'idle', 'smug'), o={**GYM, 'score': ['PICK TEAMS', '']},
      hud={0: H("PICKED LAST:", "{n} TIMES", frm=30, to=40, count=2, delay=1.6, bg='#d9364a')})
st.sc('court', "Too small. Too slow. Can't throw. The captains always said it *out* *loud.*",
      sam(0, 1, 'sad', 'cry'), A('bully', 3, 1, 'laugh', 'evil', ry=-0.6, look=RED), o=GYM, fx=[FX('bubble', 0.15, on='bully', text="NOT SAM AGAIN!", dur=2)])
st.sc('room', "But Sam had a secret. He had five older sisters. And every night, the pillow fights were *brutal.*",
      sam(0, 1, 'scared', 'shock'), *[A('kid', x, z, 'cheer', 'evil', look={'shirt': c, 'hair': '#5a3a24', 'hairType': ht}, ry=r) for x, z, c, ht, r in
       [(-4, -1, '#ff5fa2', 'long', 0.6), (4, -1, '#c9a6ff', 'buns', -0.6), (-5, 2, '#ffcd1f', 'bun', 1), (5, 2, '#3ecf6e', 'long', -1), (0, -3, '#7fd4ff', 'buns', 0)]],
      *[P('box', -3 + i * 1.5, 3 + (i % 2), 0.4 - (i % 3), w=.9, h=.5, d=.7, color='#ffffff', to=[-0.4 + (i % 2) * .8, 3.2, 1], arc=1, toAt=.1 * i, toEnd=.1 * i + .4) for i in range(5)],
      o={'night': True, 'furniture': ['bed', 'rug', 'lamp', 'frames'], 'blanket': '#ff5fa2', 'bedX': 5}, cards=[CARD('5 SISTERS', 0.5, dur=1.6, color='#ff5fa2')])
st.sc('room', "Sam never won a pillow fight. But he never got *hit* either.",
      sam(0, 1, 'idle', 'smug', at=[[0.8, 'shock', 'shock'], [1.6, 'idle', 'smug']]), BALL(-6, 1, 6, 1, 0.1, 0.4), BALL(6, 1.4, -6, 1.4, 0.5, 0.8),
      o={'night': True, 'furniture': ['bed', 'rug', 'lamp', 'frames'], 'blanket': '#ff5fa2', 'bedX': 5}, hud=D(0, 9000, count=3, delay=.4))

# ---------- ACT 2: the final ----------
st.sc('court', "The Blockhaven Dodgeball Final. Blue team versus Rex's Red team. Six against six. And Sam... on the bench as *backup.*",
      *team(BLUE, [-9, -7, -5], 0, 'idle', 'angry', ry=1.57), *team(RED, [5, 7, 9], 0, 'idle', 'evil', ry=-1.57), sam(-2, 5, 'sit', 'worried', y=0.2),
      o=GYM, crowds=STANDS(24), cam=cam((0, 9, 20), (0, 2, 0), to=(0, 8, 17)), cards=[CARD('THE FINAL', 0, dur=1.4, color='#ffcd1f')], hud={0: None})
st.sc('court', "Rex threw like a cannon. One by one, the Blue team went *down.*",
      A('bully', 6, 0.6, 'point', 'evil', ry=-1.57, look=RED), *team(BLUE, [-6, -4], 0, 'scared', 'dizzy', ry=1.57), BALL(5, 0.6, -5, 0.4, 0.1, 0.35), BALL(5, 0.6, -3.6, 1.4, 0.55, 0.8),
      o=GYM, crowds=STANDS(22, 'shock'), fx=[FX('speed', 0.1, 0.4, dir='h'), FX('flash', 0.35, 0.1), FX('flash', 0.8, 0.1)], hud=LEFT(1, 6))
st.sc('court', "Then a teammate limped off the court. Coach pointed at the bench. *Sam.* You're in.",
      sam(-2, 5, 'idle', 'shock', y=0.2), A('dad', 1, 4, 'point', 'neutral', ry=-0.8, look={'shirt': '#2a2a3a', 'sleeve': '#2a2a3a', 'cap': '#3a8bff'}), o=GYM, fx=[FX('zoom', 0.6, 1)])
st.sc('court', "So it was Sam. Alone. Against *six.*",
      sam(-6, 0, 'idle', 'scared', ry=1.57), *team(RED, [3, 5, 7, 4, 6, 8], -2, 'idle', 'evil', ry=-1.57), A('bully', 5, 2, 'laugh', 'evil', ry=-1.57, look=RED),
      o=GYM, crowds=STANDS(24, 'idle', ('shock', 'worried')), cam=cam((-10, 3, 4), (3, 3.4, 0), to=(-9.4, 3.2, 3.4)), autoShots=False, fx=[FX('bars', 0)], hud=LEFT(1, 6))

# ---------- ACT 3: the dodges ----------
st.sc('court', "The first ball came at his head. Sam *ducked.*",
      sam(-6, 0, 'idle', 'scared', ry=1.57, at=[[1.2, 'sit', 'shock'], [2.2, 'idle', 'smug']]), BALL(5, 0, -12, 0, 0.25, 0.55, y=4.6, ty=4.6, arc=0),
      o=GYM, crowds=STANDS(20, 'shock'), hud={**D(0, 1, delay=1.4), **LEFT(1, 6)}, cam=cam((-1.6, 4.2, 6), (-6, 3.6, 0), to=(-2.2, 4.2, 5.2)), autoShots=False, fx=[FX('speed', 0.3, 0.4)])
st.sc('court', "Then three at once. Sam twisted, jumped, and *spun.* The crowd gasped.",
      sam(-6, 0, 'idle', 'evil', ry=1.57, at=[[0.6, 'cheer', 'shock'], [1.4, 'sit', 'evil'], [2.2, 'shock', 'smug']], to=(-6, 0.4, -1)), BALL(5, -1, -12, 1.4, 0.1, 0.4), BALL(5, 1, -12, -1, 0.3, 0.6, y=1.4, ty=1.4), BALL(5, 0, -12, 0, 0.55, 0.85, y=5, ty=5),
      o=GYM, crowds=STANDS(24, 'shock', ('shock', 'star')), hud={**D(1, 4, count=2.4, delay=.4), **LEFT(1, 6)}, fx=[FX('speed', 0, dir='h')])
st.sc('court', "Ten dodges. Twenty. Thirty. Rex's arm was getting tired. Sam *wasn't.*",
      A('bully', 5, 0.6, 'sad', 'angry', ry=-1.57, look=RED), sam(-6, 0, 'idle', 'smug', ry=1.57), o=GYM, crowds=STANDS(24, 'cheer', ('star', 'joy')),
      hud={**D(4, 30, count=3, delay=.3), **LEFT(1, 6)}, props=[I('sweat', 5.6, 6.6, 0.6, at=0.6)])
st.sc('court', "Fifty dodges. The whole gym was chanting. *SAM.* *SAM.* *SAM.*",
      sam(-6, 0, 'cheer', 'star', ry=1.57), o=GYM, crowds=STANDS(26, 'cheer', ('star', 'joy', 'love')), hud={**D(30, 50, count=2, delay=.3), **LEFT(1, 6)},
      cam=cam((0, 9, 18), (-2, 3, -6), to=(0, 8, 15)), fx=[FX('confetti', 0.4)])

# ---------- ACT 4: twist ----------
st.sc('court', "But dodging can't win a game. Sam knew the one rule nobody ever uses. Catch a ball... and a *teammate* *comes* *back.*",
      sam(-6, 0, 'idle', 'evil', ry=1.57), o=GYM, hud={**D(50), **LEFT(1, 6)}, cards=[CARD('CATCH = TEAMMATE BACK', 0.6, dur=2.2, color='#e9ff4f')],
      cam=cam((-2.6, 4.8, 3.4), (-6, 4.6, 0), to=(-3, 4.8, 2.8), fov=40), autoShots=False)
st.sc('court', "Rex wound up his hardest throw. Sam didn't duck. He *caught* it.",
      A('bully', 5, 0.6, 'point', 'evil', ry=-1.57, look=RED), sam(-6, 0, 'cheer', 'angry', ry=1.57), BALL(4, 0.6, -5.4, 0, 0.3, 0.6, y=3.6, ty=4.4, arc=0),
      o=GYM, crowds=STANDS(24, 'shock'), fx=[FX('flash', 0.6, 0.2), FX('burst', 0.62, 1.6, on='sam', dy=4.4)], hud={**LEFT(2, 5, at=0.62)}, shake=0)
st.sc('court', "Rex was out. A Blue player ran back in. Then Sam caught another. And *another.*",
      sam(-6, 0, 'cheer', 'joy', ry=1.57), *team(BLUE, [-8, -4], -2, 'cheer', 'star', ry=1.57), A('bully', 7, 4, 'sad', 'cry', look=RED, ry=-2.4),
      o=GYM, crowds=STANDS(24, 'cheer'), hud={1: H("BLUE:", "{n}", frm=2, to=4, count=2.4, delay=.5, bg='#3a8bff', pos='top2'), 2: H("RED:", "{n}", frm=5, to=3, count=2.4, delay=.5, bg='#e0283a', pos='top3'), 0: H("CATCHES:", "{n}", frm=1, to=3, count=2.4, delay=.5, bg='#3ecf6e')})
st.sc('court', "Six to zero. The last Red player threw... and Sam caught it with *one* *hand.*",
      sam(-6, 0, 'cheer', 'evil', ry=1.57), BALL(4, 0, -5.4, 0, 0.2, 0.5, y=3.6, ty=6, arc=0), o={**GYM, 'score': ['BLUE WINS', 'FINAL']}, crowds=STANDS(26, 'cheer', ('star', 'joy')),
      fx=[FX('flash', 0.5, 0.2), FX('confetti', 0.52), FX('burst', 0.52, on='sam', dy=4)], hud={1: H("BLUE:", "6", bg='#3a8bff', pos='top2'), 2: H("RED:", "0", bg='#e0283a', pos='top3')},
      cards=[CARD('BLUE WINS!', 0.6, dur=1.8, color='#7fd4ff')])

# ---------- ACT 5: payoff ----------
st.sc('court', "His team lifted him so high he touched the *banner.*",
      sam(0, 0.6, 'cheer', 'laughcry', y=2.6), *team(BLUE, [-1.4, 1.4], 0.4, 'cheer', 'joy'), o={**GYM, 'score': ['BLUE WINS', 'FINAL']}, crowds=STANDS(26, 'cheer'),
      fx=[FX('confetti', 0)], hud={0: H("DODGES:", "73", bg='#ff8a3d'), 1: None, 2: None})
st.sc('court', "The next Friday, the gym teacher picked captains. And for the first time ever... Sam was picked *first.*",
      sam(0, 1.6, 'idle', 'star'), *team(BLUE, [-3, -1, 1, 3], -3, 'point', 'happy'), o={**GYM, 'score': ['PICK TEAMS', '']},
      hud={0: H("PICKED:", "FIRST", at=0.6, bg='#3ecf6e', size=52)}, fx=[FX('sparkle', 0.6, on='sam')])
st.sc('court', "Turns out, five sisters and a thousand pillows is the best training in *Blockhaven.*",
      sam(0, 1, 'laugh', 'joy'), *[A('kid', x, -0.6, 'wave', 'happy', look={'shirt': c, 'hair': '#5a3a24', 'hairType': ht}, ry=-0.15 * x) for x, c, ht in [(-4, '#ff5fa2', 'long'), (-2.4, '#c9a6ff', 'buns'), (2.4, '#ffcd1f', 'bun'), (4, '#3ecf6e', 'long')]],
      o={**GYM, 'score': ['BLUE WINS', 'FINAL']}, fx=[FX('hearts', 0.4, x=.5, y=.45, r=220)], cam=cam((0, 4.4, 12), (0, 3.8, 1.4), to=(0, 4.4, 10)), autoShots=False)

st.save()
