import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('036', 'gravity-sneeze', 'The Gravity Sneeze', 'epic', 'Superpower',
    "Every Time She Sneezed, Gravity FLIPPED for 10 Seconds 🤧🙃 #shorts",
    "Pia's superpower: every sneeze flips gravity for 10 seconds. Allergy season turned Blockhaven upside down, and the town banned her from the festival. Then the Ferris wheel broke. 🎡🤧\n\nWould you want this power?",
    "#shorts #blockhaven #superpower #funny #animation #animatedstory #storytime #3danimation")

FLIP = 3.14
def pia(x, z, anim='idle', face='smile', **kw): return A('pia', x, z, anim, face, id='pia', **kw)
def floater(ch, x, z, y0, y1, face='shock', look=None, **kw): return A(ch, x, z, 'scared', face, y=y0, to=(x, y1, z), rz=FLIP, look=look, **kw)
def G(v, bg='#3a8bff', **kw): return {0: H("GRAVITY:", v, bg=bg, **kw)}
def SN(frm, to=None, **kw): return {1: H("SNEEZES:", "{n}", frm=frm, to=frm if to is None else to, bg='#ff5fa2', pos='top2', **kw)}
ACHOO = lambda at, on='pia': [FX('bubble', at, on=on, text='ACHOO!', size=46, dur=1.2), FX('flash', at, 0.25), FX('zoom', at, 0.8)]
CLASS = {'furniture': ['board', 'desks', 'clock', 'plant', 'frames'], 'boardText': 'ALLERGY SEASON!', 'wall': '#fff1c9'}
FEST = {'time': 'night', 'theme': 'festival', 'clear': [2, -8, 9], 'playground': False}
WHEEL = P('ferris', 2, 0, -10, r=7)

# ---------- ACT 1 ----------
st.sc('street', "Pia had the weirdest superpower in Blockhaven. Every time she sneezed... gravity *flipped.* For ten seconds.",
      pia(0, 0.8, 'idle', 'worried', at=[[3, 'shock', 'shock']]), *[floater('npc', x, z, 6.5, 12, look={'shirt': c}) for x, z, c in [(-4, -1, '#3aa7c9'), (4, -0.6, '#ffcd1f'), (-7, 1, '#3ecf6e')]],
      o={'shops': shops('FLOWERS')}, fx=ACHOO(0.48), hud=G('NORMAL'), cam=cam((0, 6, 17), (0, 6, 0), to=(0, 5.6, 15), fov=48), cam2=cam((0, 6, 17), (0, 6, 0), fov=48), extraHud=[H("GRAVITY:", "UPSIDE DOWN", at=0.5, bg='#d9364a', slot=0)])
st.sc('room', "The first time, she sneezed in math class. Twenty desks. Twenty kids. One teacher. All stuck to the *ceiling.*",
      *[floater('kid', x, z, 7, 8.6, face=f, look={'shirt': c}) for x, z, c, f in [(-4.5, 1, '#3ecf6e', 'shock'), (0, 1, '#ff9ec1', 'laughcry'), (4.5, 1, '#ffcd1f', 'dizzy'), (-2.2, 4, '#7fd4ff', 'shock')]],
      floater('teacher', 3, -3, 7, 8.4, face='angry'), pia(-1, 3.6, 'laugh', 'laughcry'), o=CLASS, hud={**G('UPSIDE DOWN', '#d9364a'), **SN(0, 1, delay=.4)},
      cam=cam((0, 4, 12), (0, 5.6, 0), to=(0, 4.2, 10), fov=50), autoShots=False)
st.sc('street', "Then came allergy season. Pollen everywhere. Sneeze after *sneeze.*",
      pia(0, 0.8, 'idle', 'cry'), P('sparkles', 0, 1, 0, r=6, color='#ffe066', n=60), o={'shops': shops('FLOWERS'), 'time': 'morning'}, fx=[FX('sparkle', 0, color='#ffe066')],
      hud={**SN(1, 37, count=3, delay=.4), 2: H("POLLEN:", "EXTREME", bg='#ffb020', pos='top3')})
st.sc('street', "Cakes on the bakery ceiling. Mail floating down Maple Street. Grandpa Gus's birds flying *upside* *down.*",
      floater('gus', -3, 0.8, 6.5, 11, face='dizzy'), *[P('letter', -6 + i * 1.6, 2 + i * .6, 1 - (i % 2), to=[-6 + i * 1.6, 12 + i, 0], spin=3) for i in range(8)],
      *[P('bird', -2 + i * 2, 8, -3, rot=[FLIP, 0, 0], color='#4aa3ff', bob=.4) for i in range(4)], P('cake', 3, 4, 1, to=[3, 11, 1], rot=[FLIP, 0, 0]),
      o={'shops': shops('BAKERY')}, hud={**G('UPSIDE DOWN', '#d9364a'), **SN(37), 2: None}, cam=cam((0, 7, 17), (0, 7.5, -1), to=(0, 7, 15), fov=50), autoShots=False, fx=[FX('speed', 0, dir='v', rev=True, n=20)])
st.sc('street', "The town held a meeting. The vote was ninety-nine to one. No Pia at the summer festival. Not until allergy season was *over.*",
      A('dad', 0, 0.6, 'talk', 'neutral', look={'shirt': '#2b3a7a', 'sleeve': '#2b3a7a', 'hair': '#cfcfd8'}), crowd=CR(16, [-12, 12, 1, 5], 'idle', ry=BACK, exprs=['angry']),
      o={'shops': shops('POST OFFICE')}, hud={0: H("BAN VOTE:", "99 - 1", bg='#d9364a'), 1: None}, cards=[CARD('BANNED', 0.75, dur=1.6, color='#ff3b3b', tilt=-.1)])

# ---------- ACT 2: the festival ----------
st.sc('room', "So on festival night, Pia watched from her window. Lights. Music. The giant Ferris wheel. *Everyone* was there.",
      pia(0, 1, 'sad', 'cry', ry=BACK), P('glow', 3.5, 5.2, -5.2, r=.8, color='#ff9ec1', i=10), o={'night': True, 'furniture': ['bed', 'rug', 'lamp', 'poster'], 'blanket': '#ff5fa2'},
      cam=cam((2.2, 5, -3.6), (0, 4.6, 1), to=(2, 5, -3), fov=44), autoShots=False, hud={0: None})
st.sc('park', "At the very top of the Ferris wheel sat Theo. Waving. Having the best night of his *life.*",
      WHEEL, A('kid', 2, -0.4, 'wave', 'joy', y=14.4, scale=.6, noClose=True), o=FEST, crowd=CR(20, [-12, 12, -1, 6], 'cheer', exprs=['happy', 'joy'], clearW=3),
      cam=cam((2, 10, 20), (2, 9, -10), to=(2, 10, 17)), autoShots=False, fx=[FX('confetti', 0)])
st.sc('park', "Then... *CRACK.* The wheel jerked. And Theo's cart snapped *loose.*",
      P('ferris', 2, 0, -10, r=7, wspin=0), P('box', 2, 15, -9, w=1.4, h=1.2, d=1.4, color='#ffcd1f', to=[3.4, 13.4, -8], rot=[0, 0, 0], rotTo=[0, 0, 0.8]),
      o=FEST, crowd=CR(20, [-12, 12, -1, 6], 'scared', exprs=['scared', 'shock'], lookAt=[2, -10], clearW=3), shake=99,
      cam=cam((4, 10, 8), (2, 14, -9), to=(4, 10.4, 6)), autoShots=False, fx=[FX('flash', 0.25, 0.2), FX('vignette', 0)])
st.sc('park', "Theo was hanging by one hand. Forty feet up. Nobody could *reach* him.",
      A('kid', 0, 0, 'scared', 'cry', y=12, id='theo'), P('box', 0, 17.6, 0, w=1.4, h=1.2, d=1.4, color='#ffcd1f'), o=FEST,
      cam=cam((0, 14, 12), (0, 15.6, 0), to=(0, 14.4, 10.6)), autoShots=False, hud={0: H("HEIGHT:", "40 FT", bg='#d9364a')}, fx=[FX('vignette', 0)])

# ---------- ACT 3: twist ----------
st.sc('street', "Pia ran out of the house. But it was night. No pollen. No sneeze. Her power... *wouldn't* *come.*",
      pia(-6, 1, 'run', 'scared', ry=1.57, to=(4, 1)), o={'time': 'night', 'shops': shops('PIZZA')}, fx=[FX('speed', 0, dir='h')],
      cam=cam((-6, 4.6, 13), (-6, 3.4, 1), to=(4, 4.4, 12), lookTo=(4, 3.4, 1)), autoShots=False, hud={0: H("POLLEN:", "ZERO", bg='#1d1630')})
st.sc('park', "Then she saw it. Grandpa Gus's food stand. A giant shaker of black *pepper.*",
      pia(0, 1, 'idle', 'evil'), A('gus', 2.6, 0.2, 'shock', 'shock', ry=-0.6), P('stand', 2.6, 0, -1.6, sign='HOT DOGS', price='$2', color='#ffcd1f'), P('box', 0.8, 3.2, 1.6, w=.4, h=.8, d=.4, color='#1d1630'),
      o=FEST, fx=[FX('burst', 0.6, 1.4, on='pia', dy=4)])
st.sc('park', "She took one huge sniff. *ACHOO!*",
      pia(0, 1, 'shock', 'shock'), o=FEST, fx=ACHOO(0.45) + [FX('burst', 0.45, 1, x=.5, y=.4)], hud={0: H("GRAVITY:", "UPSIDE DOWN", at=0.48, bg='#d9364a'), 1: H("SNEEZES:", "38", bg='#ff5fa2', pos='top2', at=.48)})
st.sc('park', "Theo stopped falling... and floated *up.* Gently. Like a balloon. Ten seconds. Then she sneezed again.",
      A('kid', 2, -6, 'fly', 'star', y=10, to=(2, 13, -6), rz=FLIP, id='theo'), WHEEL, o=FEST, crowd=CR(20, [-12, 12, -1, 6], 'shock', exprs=['shock', 'star'], lookAt=[2, -10], clearW=3),
      cam=cam((2, 6, 12), (2, 10, -6), to=(2, 7, 10)), autoShots=False, hud={2: H("FLIP TIMER:", "0:{n}", frm=10, to=0, count=4, delay=.6, bg='#1d1630', pos='top3')}, fx=[FX('sparkle', 0.2, on='theo')])
st.sc('park', "Up. Down. Up. Down. Sneeze by sneeze, she lowered Theo like an elevator. Forty feet. Twenty. *Ten.*",
      pia(-4, 1, 'idle', 'angry', ry=0.5), A('kid', 2, -2, 'fly', 'joy', y=12, to=(2, 1, -2)), o=FEST, crowd=CR(18, [-12, 12, 2, 6], 'cheer', exprs=['star', 'joy'], lookAt=[2, -2], clearW=4),
      hud={0: H("HEIGHT:", "{n} FT", frm=40, to=0, count=4, delay=.3, bg='#3ecf6e'), 1: H("SNEEZES:", "{n}", frm=38, to=44, count=4, delay=.3, bg='#ff5fa2', pos='top2'), 2: None},
      fx=[FX('flash', 0.2, 0.15), FX('flash', 0.45, 0.15), FX('flash', 0.7, 0.15)], cam=cam((-2, 7, 17), (0, 7, -2), to=(-1.6, 6, 15), fov=52), autoShots=False)
st.sc('park', "Theo's sneakers touched the grass. The whole festival went *silent.*",
      A('kid', 0, 0.6, 'idle', 'cry', id='theo'), pia(-2.6, 1, 'idle', 'worried', ry=0.6), o=FEST, crowd=CR(16, [-12, 12, -1, 6], 'idle', lookAt=[-1, 1], exprs=['shock']),
      hud={0: H("HEIGHT:", "0 FT", bg='#3ecf6e')})

# ---------- ACT 4: payoff ----------
st.sc('park', "Then they *roared.* The same town that banned her... lifted her onto their shoulders.",
      pia(0, 0.8, 'cheer', 'laughcry', y=2.4), crowd=CR(22, [-12, 12, -1, 6], 'cheer', lookAt=[0, 0.8], exprs=['star', 'joy', 'love'], clearW=2), o=FEST, props=[WHEEL],
      fx=[FX('confetti', 0), FX('burst', 0.2, on='pia', dy=4)], hud={0: None, 1: None})
st.sc('park', "The mayor gave her a medal. And a lifetime supply of *tissues.*",
      pia(0, 0.8, 'idle', 'star'), A('dad', 2.6, 0.6, 'talk', 'joy', ry=-0.6, look={'shirt': '#2b3a7a', 'sleeve': '#2b3a7a', 'hair': '#cfcfd8'}), P('trophy', 0, 4.8, 1.6, scale=.5, spin=1.5),
      *[P('box', -3 + i * .9, 0.5 + (i % 2) * 1, 1.4, w=.8, h=.9, d=.8, color='#7fd4ff') for i in range(5)], o=FEST, fx=[FX('sparkle', 0.3)])
st.sc('park', "She said thank you. Then she smelled the hot dogs. And... *ACHOO.*",
      pia(0, 0.8, 'idle', 'shock', at=[[2.6, 'shock', 'shock']]), o=FEST, fx=ACHOO(0.62))
st.sc('park', "The whole festival floated. And honestly? It was the best ten seconds of the *summer.*",
      *[floater('npc', x, z, 6.5, 12, face=['laughcry', 'joy', 'star'][i % 3], look={'shirt': ['#3aa7c9', '#ffcd1f', '#3ecf6e', '#ff9ec1', '#c9a6ff'][i % 5]}) for i, (x, z) in enumerate([(-6, -1), (-3, 1), (0, -2), (3, 1), (6, -1), (-4.5, 3), (4.5, 3)])],
      pia(0, 4, 'laugh', 'laughcry'), WHEEL, o=FEST, cam=cam((0, 5, 18), (0, 8, -2), to=(0, 5.6, 15)), autoShots=False,
      hud={0: H("GRAVITY:", "WHO CARES", bg='#ff5fa2')}, fx=[FX('confetti', 0), FX('sparkle', 0)])

st.save()
