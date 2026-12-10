import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('030', 'benchwarmer', 'The Benchwarmer', 'epic', 'Underdog',
    "He Sat on the Bench for 47 Games… Then Got 2 Free Throws to Win It All 🏀 #shorts",
    "Ben was the smallest kid on the Blockhaven Bears. 47 games on the bench. 0 points. But every night, the janitor secretly unlocked the gym for him. Then came the championship. 3 seconds left. 🏀\n\nWould you have taken the shot?",
    "#shorts #blockhaven #underdog #basketball #animation #animatedstory #storytime #sports")

BEN = {'shirt': '#7a4cff', 'stripe': '#ffffff', 'pants': '#7a4cff', 'hair': '#5a3a24', 'hairType': 'short', 'skin': '#e8b48a'}
BENF = {'expr': 'worried', 'glasses': True}
def ben(x, z, anim='idle', expr='worried', **kw): return A('kid', x, z, anim, {**BENF, 'expr': expr}, look=BEN, id='ben', **kw)
JANITOR = {'shirt': '#5a7a8a', 'sleeve': '#5a7a8a', 'pants': '#3a4a5a'}
def gus(x, z, anim='idle', expr='joy', **kw): return A('gus', x, z, anim, expr, look=JANITOR, id='gus', **kw)
HOME = {'shirt': '#7a4cff', 'stripe': '#ffffff', 'pants': '#7a4cff'}
AWAY = {'shirt': '#e0283a', 'stripe': '#ffffff', 'pants': '#e0283a'}
def player(x, z, team, anim='idle', expr='smug', **kw): return A('kid', x, z, anim, expr, look={**team, 'hair': ['#1f1a1a', '#e8b030', '#8a4a2a'][int(abs(x)) % 3]}, **kw)
def STANDS(n=22, anim='cheer', exprs=('happy', 'star', 'joy'), **kw):
    return [CR(n // 2, [-14, 14, -9.6, -9.6], anim, y=0.9, ry=0, exprs=list(exprs), seed=1, clear=False, gap=1.6, **kw),
            CR(n - n // 2, [-14, 14, -13.2, -13.2], anim, y=2.7, ry=0, exprs=list(exprs), seed=2, clearW=2.2, gap=1.6, **kw)]
COURT = {'score': ['HOME 48 - 49 AWAY', 'FINAL 0:03']}
GYM_NIGHT = {'lightsN': .75, 'bg': '#0c0a18', 'score': ['HOME 0 - 0 AWAY', '-:--']}
def BENCH(n, **kw): return {0: H("GAMES ON BENCH:", "{n}", frm=n, to=n, bg='#7a4cff', **kw)}

# ---------- ACT 1 ----------
st.sc('court', "Ben was the smallest kid on the Blockhaven Bears. Forty-seven games. Forty-seven games on the *bench.*",
      ben(0, 1.6, 'sit', 'sad', y=0.2), P('bench', 0, 0, 1.1), player(-3, 0.4, HOME, 'cheer', 'happy', ry=-0.3), player(3, 0.6, HOME, 'cheer', 'happy', ry=0.3),
      o={**COURT, 'score': ['HOME 31 - 20 AWAY', 'Q3 4:12']}, crowds=STANDS(), hud={0: H("GAMES ON BENCH:", "{n}", frm=0, to=47, count=2.4, delay=1.8, bg='#7a4cff')},
      cam=cam((0, 4, 11), (0, 2.8, 0), to=(0, 3.8, 9)))
st.sc('court', "Points scored all season? *Zero.* The other kids called him the Water Boy.",
      ben(0, 1.6, 'sit', 'sad', y=0.2), P('bench', 0, 0, 1.1), A('bully', 3.4, 2.4, 'laugh', 'evil', ry=-0.6, look=AWAY), o=COURT,
      hud={**BENCH(47), 1: H("POINTS:", "0", bg='#d9364a', pos='top2')}, props=[P('box', -1.4, 1.6, 1.4, w=.4, h=.7, d=.4, color='#7fd4ff')])
st.sc('court', "Coach only kept him for one reason. Ben never, ever missed *practice.*",
      ben(-1.4, 0.8, 'idle', 'smile'), A('dad', 2, 0.6, 'idle', 'neutral', ry=-0.5, look={'shirt': '#2a2a3a', 'sleeve': '#2a2a3a', 'cap': '#7a4cff', 'capLogo': '#ffcd1f'}),
      o={**COURT, 'score': ['PRACTICE', '']}, hud={1: H("PRACTICES MISSED:", "0", bg='#3ecf6e', pos='top2')})

# ---------- ACT 2: the secret ----------
st.sc('court', "What nobody knew was this. Every night at nine, the janitor unlocked the gym. *Just* for Ben.",
      gus(-6, 2, 'wave', 'joy', ry=0.6), ben(-2, 1, 'idle', 'happy', ry=-0.4), o=GYM_NIGHT, hud={0: None, 1: None}, cards=[CARD('9:00 PM', 0, dur=1.2)],
      fx=[FX('vignette', 0)])
st.sc('court', "The janitor was Grandpa Gus. And every night, Ben shot free throws. Five hundred. *Every* *night.*",
      ben(9.6, 0, 'idle', 'neutral', ry=1.57), P('ball', 10.2, 3.6, 0, to=[14.3, 6.6, 0], arc=2.4, toAt=0.15, toEnd=.45), P('ball', 10.2, 3.6, 0.1, to=[14.3, 6.6, 0], arc=2.4, toAt=.55, toEnd=.85),
      o=GYM_NIGHT, cam=cam((4.6, 4.6, 8), (11.4, 4.6, 0), to=(5.4, 4.6, 7), fov=46), autoShots=False,
      hud={0: H("FREE THROWS MADE:", "{n}", frm=0, to=9998, count=4, delay=.3, bg='#ffb020')}, fx=[FX('vignette', 0)])
st.sc('court', "Gus sat on the bleachers and said the same thing every night. Bend your knees. Breathe. Then *let* *go.*",
      gus(-3, -9.4, 'sit', 'smile', y=0.9, talk=[0, 6]), o=GYM_NIGHT, cam=cam((-2, 4.4, -3), (-3, 3.8, -9.4), to=(-2.4, 4.4, -4.4)), autoShots=False,
      hud={0: H("FREE THROWS MADE:", "9998", bg='#ffb020')})

# ---------- ACT 3: the championship ----------
st.sc('court', "Then came the championship. Bears versus the Ridgeview Rockets. The biggest crowd in *history.*",
      *[player(x, z, HOME if i % 2 else AWAY, 'run', 'angry', ry=1.57 if i % 2 else -1.57) for i, (x, z) in enumerate([(-6, -1), (-3, 2), (0, -2), (3, 1), (6, -1), (-1, 3)])],
      P('ball', -2, 2, 0, to=[4, 2, 1], arc=1.5), o={**COURT, 'score': ['HOME 40 - 44 AWAY', 'Q4 2:10']}, crowds=STANDS(24),
      cam=cam((0, 9, 18), (0, 2, -2), to=(0, 8, 15)), cards=[CARD('CHAMPIONSHIP', 0.05, dur=1.6, color='#ffcd1f')], fx=[FX('speed', 0, dir='h', n=20)])
st.sc('court', "The Bears fought back. But one by one, they fouled out. Or got *hurt.*",
      player(-2, 1.2, HOME, 'sad', 'cry', ry=0.4), player(2, 1, HOME, 'sad', 'cry', ry=-0.4), o={**COURT, 'score': ['HOME 48 - 49 AWAY', 'Q4 0:20']}, crowds=STANDS(20, 'shock', ('shock', 'worried')),
      hud={0: H("BEARS PLAYERS LEFT:", "{n}", frm=5, to=4, delay=1.6, bg='#d9364a')})
st.sc('court', "Three seconds left. Down by one. And Coach looked down the bench. There was only one player *left.*",
      ben(0, 1.6, 'sit', 'shock', y=0.2), P('bench', 0, 0, 1.1), o=COURT, hud={0: H("TIME LEFT:", "0:03", bg='#d9364a'), 1: H("SCORE:", "48 - 49", bg='#1d1630', pos='top2')},
      fx=[FX('zoom', 0.55, 1.2)])
st.sc('court', "The whole gym groaned. Rex laughed so loud everyone heard it. *The* *Water* *Boy?*",
      A('bully', 0, 1, 'laugh', 'laughcry', look=AWAY), crowds=STANDS(22, 'facepalm', ('sad', 'neutral')), o=COURT,
      fx=[FX('bubble', 0.6, on='bully', text='THE WATER BOY?!')])
st.sc('court', "Ben ran for the hoop. Rex slammed into him. *Whistle.* Foul. Two free throws.",
      ben(4, 0.6, 'run', 'scared', ry=1.57, to=(8, 0.6), at=[[2.2, 'shock', 'dizzy']]), A('bully', 10, 0.4, 'run', 'evil', ry=-1.57, look=AWAY, to=(8.6, 0.4)),
      o=COURT, crowds=STANDS(20, 'shock', ('shock',)), fx=[FX('flash', 0.5, 0.2), FX('speed', 0, dir='h', n=24)], shake=0, cards=[CARD('FOUL!', 0.55, dur=1.4, color='#ff3b3b')])

# ---------- ACT 4: the free throws ----------
st.sc('court', "Two shots. Make both, the Bears win. Miss one... they *lose.*",
      ben(9.6, 0, 'idle', 'scared', ry=1.57), o=COURT, crowds=STANDS(24, 'scared', ('worried', 'scared')),
      cam=cam((6, 3.6, 3), (12, 5, 0), to=(6.8, 3.8, 2.2), fov=44), autoShots=False, hud={0: H("FREE THROWS NEEDED:", "2", bg='#d9364a')}, fx=[FX('vignette', 0)])
st.sc('court', "The gym went silent. And then, from the top row, one old voice. Bend your knees, *Ben.*",
      gus(0, -13.2, 'idle', 'smile', y=2.7, talk=[0, 5]), crowds=STANDS(22, 'idle', ('worried',)), o=COURT,
      cam=cam((0, 8.4, -5.6), (0, 6.4, -13.2), to=(0, 8, -6.6), fov=40), autoShots=False, fx=[FX('bubble', 0.55, on='gus', text='BEND YOUR KNEES.')])
st.sc('court', "Ben breathed. First shot... *swish.* Forty-nine, forty-nine.",
      ben(9.6, 0, 'idle', 'neutral', ry=1.57, at=[[2.2, 'cheer', 'shock']]), P('ball', 10.2, 3.6, 0, to=[14.3, 6.6, 0], arc=2.4, toAt=.15, toEnd=.5),
      o={**COURT, 'score': ['HOME 49 - 49 AWAY', '0:03']}, cam=cam((4.6, 4.6, 8), (11.4, 4.6, 0), to=(5.4, 4.6, 7), fov=46), autoShots=False,
      hud={0: H("FREE THROWS MADE:", "{n}", frm=9998, to=9999, delay=1.8, bg='#ffb020'), 1: H("SCORE:", "49 - 49", at=0.55, bg='#1d1630', pos='top2')}, fx=[FX('ring', 0.5, 1, x=.8, y=.3)])
st.sc('court', "Second shot. Ten thousand free throws. Every single night. It all came down to *this.*",
      ben(9.6, 0, 'idle', 'neutral', ry=1.57), o={**COURT, 'score': ['HOME 49 - 49 AWAY', '0:03']}, crowds=STANDS(22, 'scared', ('scared',)),
      cam=cam((13, 5, 3.6), (9.6, 4.6, 0), to=(12.4, 4.9, 3), fov=40), autoShots=False, fx=[FX('vignette', 0), FX('bars', 0)])
st.sc('court', "He let go. The ball spun. Hit the rim... rolled around once... and dropped. *SWISH.*",
      ben(9.6, 0, 'idle', 'neutral', ry=1.57, at=[[3.6, 'cheer', 'star']]), P('ball', 10.2, 3.6, 0, to=[14.3, 6.6, 0], arc=2.4, toAt=.1, toEnd=.6),
      o={**COURT, 'score': ['HOME 50 - 49 AWAY', 'FINAL']}, cam=cam((11, 5.6, 5), (14, 6.2, 0), to=(12, 6, 3.4), fov=40), autoShots=False,
      hud={0: H("FREE THROWS MADE:", "{n}", frm=9999, to=10000, delay=3.4, bg='#ffb020', size=50)}, fx=[FX('flash', 0.72, 0.3), FX('burst', 0.72, x=.65, y=.35)])

# ---------- ACT 5: payoff ----------
st.sc('court', "Fifty to forty-nine. The Bears won. And the gym *exploded.*",
      ben(0, 0.6, 'cheer', 'laughcry'), *[player(x, z, HOME, 'cheer', 'star', ry=-0.3 * x / 2) for x, z in [(-3, 1.6), (3, 1.6), (-1.6, 3), (1.6, 3)]],
      o={**COURT, 'score': ['HOME 50 - 49 AWAY', 'FINAL']}, crowds=STANDS(24, 'cheer', ('star', 'joy', 'love')), fx=[FX('confetti', 0), FX('burst', 0.2, on='ben', dy=4)],
      hud={1: H("BEN'S POINTS:", "{n}", frm=0, to=2, count=.6, delay=.4, bg='#3ecf6e', pos='top2'), 0: H("WINNER:", "BEARS", bg='#7a4cff')}, cards=[CARD('CHAMPIONS', 0.3, dur=2, color='#ffcd1f')])
st.sc('court', "The team lifted him on their shoulders. But Ben was looking at the top row. At an old man in a janitor's *uniform.*",
      ben(0, 0.6, 'cheer', 'love', y=2.4), *[player(x, z, HOME, 'cheer', 'joy') for x, z in [(-1, 0.6), (1, 0.6)]], gus(0, -13.2, 'wave', 'cry', y=2.7),
      o={**COURT, 'score': ['HOME 50 - 49 AWAY', 'FINAL']}, crowds=STANDS(20, 'cheer'), shots=[{'at': 0, 'cam': cam((0, 4.4, 10), (0, 5, 0.6), to=(0, 4.8, 8.4))}, {'at': .5, 'cam': cam((0, 5, -5), (0, 6.6, -13.2), to=(0, 5.6, -6.6), fov=40)}])
st.sc('court', "That night, Ben walked the game ball up the bleachers. And gave it to the man who unlocked the door. *Every* *night.*",
      ben(-1, -9.6, 'idle', 'cry', y=0.9, ry=0.6), gus(1.2, -9.6, 'idle', 'cry', y=0.9, ry=-0.6), P('ball', 0.2, 4.6, -8.8), o=GYM_NIGHT,
      cam=cam((0, 5.6, -4), (0, 4.4, -9.6), to=(0, 5.4, -5.2), fov=42), autoShots=False, hud={0: None, 1: None}, fx=[FX('hearts', 0.4, x=.5, y=.45, r=200), FX('vignette', 0)])
st.sc('court', "Turns out, the smallest player had the biggest coach in Blockhaven. He just carried a *mop.*",
      ben(-1, -9.6, 'idle', 'joy', y=0.9, ry=0.6), gus(1.2, -9.6, 'laugh', 'joy', y=0.9, ry=-0.6), P('box', 2.6, 2.4, -9.2, w=.15, h=3, d=.15, color='#8a5a36'),
      o=GYM_NIGHT, cam=cam((0, 5.4, -3), (0, 4.4, -9.6), to=(0, 5.2, -4.4), fov=44), autoShots=False, fx=[FX('sparkle', 0.2)])

st.save()
