import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('020', 'zero-stars', 'The Kid With Zero Stars', 'epic', 'Underdog',
    "Everyone Has Stars Over Their Head… He Had ZERO ⭐ #shorts",
    "In Blockhaven, every kid has a star counter. Rex had 999. Sam had zero. Then a mystery hero started fixing the whole town at night… 👀⭐\n\nWho do you think the Night Fixer was? Comment before the end!",
    "#shorts #blockhaven #underdog #animation #animatedstory #storytime #3danimation #mystery")

SAMLOOK = {'shirt': '#ff8a3d', 'hair': '#5a3a24', 'shoes': '#ffcd1f', 'pants': '#3a3a6a'}
HOODLOOK = {'shirt': '#2a2a3a', 'hood': '#1d1d2a', 'hair': '#5a3a24', 'shoes': '#ffcd1f', 'pants': '#2a2a3a'}
MAYOR = {'shirt': '#2b3a7a', 'sleeve': '#2b3a7a', 'hair': '#cfcfd8', 'hairType': 'short'}
def sam(x=0, z=0, anim='idle', face=None, **kw): return A('kid', x, z, anim, face, id='sam', look=SAMLOOK, **kw)
SAMB = dict(bg='#7a4cff')
REXB = dict(bg='#ffb020')

# ---------- ACT 1: the rule ----------
st.sc('street', "In Blockhaven, every kid has a number over their head. It counts their *stars.*",
      A('milo', -3, 1, 'walk', ry=RIGHT, to=(3, 1)), A('pia', 3.5, 0.5, 'wave', 'happy', ry=-0.4),
      o={'welcome': [0, -1.6]}, crowd=CR(8, [-14, 14, -2.5, 1.5], 'walk', ry=RIGHT, to=[4, 0]),
      cam=cam((0, 5, 22), (0, 3.6, -1.6), to=(0, 4.6, 17), fov=40), autoShots=False,
      hud={0: H("MILO:", "41 ★", at=0.45, bg='#3a8bff')})
st.sc('street', "Help a shop, earn a star. *Ding.*",
      A('milo', 0, 0.8, 'cheer', 'star'), A('npc', 3, 0.5, 'talk', 'happy', ry=-0.7, look={'shirt': '#ff9ec1', 'hairType': 'bun', 'hair': '#8a4a2a'}),
      props=[P('crate', -1.6, 2.6, 1.8, s=1.2)], o={'shops': shops('BAKERY')},
      crowd=CR(10, [-16, 16, -3, 1.6], 'walk', ry=LEFT, to=[-4, 0]),
      fx=[FX('sparkle', 0.55, 1.6, on='milo')], hud={0: H("MILO:", "{n} ★", frm=41, to=42, delay=2.2, bg='#3a8bff')})
st.sc('street', "Rex had nine hundred ninety-nine. And he never let anyone *forget* it.",
      A('bully', 0, 0.6, 'laugh', 'smug'),
      crowd=CR(14, [-9, 9, -2.8, 3.8], 'cheer', lookAt=[0, 0.6], exprs=['love', 'star', 'happy']),
      o={'shops': shops('ARCADE'), 'theme': 'festival'}, fx=[FX('burst', 0.1, 2.2, on='bully', dy=3)],
      hud={0: H("REX:", "{n} ★", frm=900, to=999, count=1.4, **REXB)})
st.sc('street', "And then there was Sam. Sam had *zero.*",
      sam(0, 0.6, 'sad', 'sad'), crowd=CR(10, [-14, 14, -2.8, 2], 'walk', ry=RIGHT, to=[3, 0]),
      o={'shops': shops('POST OFFICE')}, fx=[FX('zoom', 0.5, 1.2)],
      hud={0: H("SAM:", "0 ★", at=0.4, **SAMB)})
st.sc('street', "Not because he didn't try. Sam tried *everything.*",
      sam(-2, 0.6, 'run', 'worried', ry=RIGHT, to=(3, 0.6)), o={'shops': shops('BAKERY')},
      fx=[FX('speed', 0, dir='h')], cards=[CARD('ATTEMPT #1', 0.15, sub='THE BAKERY', dur=2.2)])

# ---------- ACT 2: the fails ----------
st.sc('street', "At the bakery, he carried a giant cake... and *sneezed.*",
      sam(0, 1, 'walk', 'worried', at=[[2.8, 'shock', 'shock']]), A('npc', 3.2, 0.4, 'idle', 'smile', ry=-0.6, look={'shirt': '#ffffff', 'hairType': 'bun', 'hair': '#3a2a20'}),
      props=[P('cake', 0, 2.6, 2.1, scale=1.3)],
      o={'shops': shops('BAKERY')}, fx=[FX('flash', 0.82, 0.3)], shake=0,
      hud={1: H("FAILS:", "{n}", frm=0, to=1, delay=3.2, bg='#ff3b6b')})
st.sc('street', "Twelve customers. Covered in frosting.",
      crowd=CR(12, [-7, 7, -2, 3], 'shock', exprs=['shock', 'angry', 'cry'], ry=0, look={}),
      props=[P('box', -2, 0.2, 2.5, w=3, h=.4, d=2, color='#ffb3d0'), P('box', 3, 0.2, 1, w=2, h=.3, d=2, color='#ffffff')],
      o={'shops': shops('BAKERY')}, cam=cam((0, 6, 15), (0, 3, 0), to=(0, 5, 12)), fx=[FX('tint', 0, color='#ff6fa8', s=.12)])
st.sc('street', "At the ice cream shop, he pulled the wrong lever. It would *not* stop.",
      sam(0, 1, 'scared', 'scared'), props=[P('box', x, .5 + (i % 2) * .4, -0.5 + (i % 3) * .7, w=1.2, h=1, d=1.2, color=['#ffd6e8', '#fff6d6', '#c9f2ff'][i % 3], hop=3)
                                          for i, x in enumerate([-3, -2, -1.2, 1.4, 2.2, 3.1, -2.6, 2.8])],
      o={'shops': shops('ICE CREAM')}, fx=[FX('speed', 0.2)], cards=[CARD('ATTEMPT #2', 0, sub='ICE CREAM', dur=1.5)],
      hud={1: H("FAILS:", "{n}", frm=1, to=2, delay=2.4, bg='#ff3b6b')})
st.sc('street', "At the post office, the wind stole two hundred letters. Rex filmed *everything.*",
      sam(-1.5, 0.8, 'shock', 'shock'), A('bully', 3.5, 1.4, 'laugh', 'evil', ry=-0.7),
      props=[P('letter', -1 + (i % 5) * .6, 3 + (i % 3) * .5, 1, to=[-6 + i * 1.8, 7 + (i % 4), -2 - (i % 3)], spin=4) for i in range(9)] + [P('phone', 2.9, 3.6, 2.1, rot=[0, -0.7, 0])],
      o={'shops': shops('POST OFFICE')}, cards=[CARD('ATTEMPT #3', 0, sub='THE MAIL', dur=1.5)],
      hud={1: H("FAILS:", "{n}", frm=2, to=3, delay=2.0, bg='#ff3b6b')})
st.sc('street', "He called it Zero Stars Sam. Four thousand likes by dinner.",
      A('bully', 0, 0.6, 'laugh', 'laughcry'), crowd=CR(12, [-8, 8, -2.6, 3.4], 'laugh', lookAt=[0, 0.6], exprs=['laughcry', 'joy']),
      o={'shops': shops('ARCADE'), 'time': 'golden'}, props=[P('tv', 0, 7.4, -5.6, lines=['ZERO STARS SAM', '♥ 4,000'], bg='#ff3b6b')],
      hud={1: None, 2: H("LIKES:", "{n}", frm=0, to=4000, count=2.4, bg='#ff3b6b', pos='top2')})
st.sc('room', "That night, Sam didn't cry. He stared at the ceiling... and made a *plan.*",
      sam(-4.5, 0, 'sleep', 'neutral', y=1.55, at=[[3.2, 'sleep', 'smug']], noClose=True), o={'night': True, 'furniture': ['bed', 'desk', 'poster', 'rug', 'lamp'], 'blanket': '#ff8a3d', 'wall': '#9fb8e0'},
      cam=cam((-4.5, 8.2, -1.6), (-4.5, 2, -4.4), to=(-4.5, 7.2, -2.4), fov=40), props=[I('bulb', -3.4, 3.8, -3.6, at=0.75)],
      hud={2: None}, fx=[FX('vignette', 0)])

# ---------- ACT 3: the mystery ----------
st.sc('street', "Then something *strange* started happening in Blockhaven.",
      A('pia', -1.5, 0.8, 'shock', 'shock'), A('milo', 1.5, 0.8, 'shock', 'shock', ry=-0.3),
      o={'welcome': [0, -2.2], 'time': 'morning'}, cards=[CARD('THE NEXT MORNING', 0.05, dur=1.8)],
      crowd=CR(6, [-12, 12, -1, 2], 'idle', lookAt=[0, -2.2], exprs=['shock']))
st.sc('street', "The faded welcome sign? Freshly painted. Bright *yellow.*",
      o={'welcome': [0, -1.2]}, cam=cam((0, 4.4, 19), (0, 3.4, -1.2), to=(0, 4, 15), fov=40), autoShots=False,
      props=[P('sparkles', 0, 1.5, -0.8, r=3.5, color='#fff27a'), P('rays', 0, 3.2, -2.4, s=18, o=.55)],
      crowd=CR(5, [-9, 9, 1, 3], 'point', lookAt=[0, -1.2], exprs=['shock', 'star']),
      hud={1: H("MYSTERY FIXES:", "{n}", frm=0, to=1, delay=1.8, bg='#22b8a8')}, fx=[FX('sparkle', 0.4, on=None, x=.5, y=.38, r=260)])
st.sc('park', "The broken swings? Fixed. Gus's wobbly fence? *Fixed.*",
      A('gus', -18, -4, 'shock', 'shock', ry=0.4), A('kid', -21, -6.5, 'cheer', 'happy', ry=0.3),
      cam=cam((-15, 5, 9), (-20, 3, -6), to=(-16.5, 4.6, 6.5)), autoShots=False, hud={1: H("MYSTERY FIXES:", "{n}", frm=1, to=3, delay=1.0, count=2.0, bg='#22b8a8')},
      fx=[FX('sparkle', 0.2, x=.35, y=.45, r=200)])
st.sc('street', "The fountain that hadn't worked in fifty years? *Splashing.*",
      A('gus', -3.4, 1.2, 'cheer', 'laughcry', ry=0.5), crowd=CR(12, [-12, 12, -3, -1], 'cheer', lookAt=[0, -1], exprs=['star', 'happy', 'love'], clearW=4.5),
      o={'plaza': [0, -1], 'shops': shops('FLOWERS')}, props=[P('sparkles', 0, 2.5, -1, r=3, color='#bfe9ff')],
      fx=[FX('burst', 0.3, 1.8, x=.5, y=.4)], hud={1: H("MYSTERY FIXES:", "{n}", frm=3, to=4, delay=1.6, bg='#22b8a8')})
st.sc('street', "Every morning, something new. And *nobody* knew who did it.",
      crowd=CR(18, [-12, 12, -2.6, 4.5], 'idle', lookAt=[0, 8], exprs=['worried', 'shock', 'neutral'], icon='?'),
      o={'shops': shops('CAFE')}, cam=cam((0, 7, 18), (0, 3, 0), to=(0, 6, 14)),
      hud={1: H("MYSTERY FIXES:", "{n}", frm=4, to=9, delay=.4, count=3, bg='#22b8a8')})
st.sc('room', "The news called them *The* *Night* *Fixer.*",
      A('dad', -1.5, 0.5, 'sit', 'shock', ry=3.14, y=0.5), A('mom', 1.5, 0.5, 'shock', 'shock', ry=3.14),
      o={'furniture': ['sofa', 'tv', 'lamp', 'plant', 'frames'], 'tvX': 0, 'tvLines': ['WHO IS THE', 'NIGHT FIXER?'], 'sofaZ': 1.2, 'wall': '#ffe2b8'},
      cam=cam((0, 6, -1.5), (0, 4.4, -5.8), to=(0, 5.4, -2.8), fov=46), autoShots=False, cards=[CARD('THE NIGHT FIXER', 0.6, dur=2.4, color='#e9ff4f')])
st.sc('street', "Pia wanted answers. At midnight, she hid behind the mailbox.",
      A('pia', -3.6, -1.9, 'scared', 'worried'), o={'time': 'sunset', 'toTime': 'night', 'timeEnd': 0.7},
      cam=cam((-1, 4.2, 9), (-3.4, 3, -2), to=(-2, 3.8, 6)), fx=[FX('vignette', 0.4)], cards=[CARD('11:59 PM', 0.75, dur=1.6, band=False, y=.22)])
st.sc('street', "At two A.M., a hooded figure appeared. Toolbox. *Flashlight.*",
      A('kid', 7, 1.2, 'walk', ry=-2.4, look=HOODLOOK, to=(2.5, -1.8), id='hood', noClose=True), A('pia', -3.6, -1.9, 'shock', 'shock', ry=0.6),
      props=[P('glow', 7.6, 2.2, 1.8, to=[3.1, 2.2, -1.2], r=.25, color='#fff2b0', i=26)], o={'time': 'night'},
      cam=cam((-5, 3.4, 4), (4.5, 3, -0.5), to=(-4.6, 3.6, 3.2), fov=42), autoShots=False, fx=[FX('vignette', 0)])
st.sc('street', "She followed. But around the corner... *gone.*",
      A('pia', -2, 0.8, 'walk', 'worried', ry=RIGHT, to=(1.5, 0.8), at=[[2.6, 'shock', 'shock']]), o={'time': 'night', 'shops': shops('TOY SHOP')},
      fx=[FX('vignette', 0)], props=[I('?', 1.5, 6, 0.8, at=0.7)])

# ---------- ACT 4: the festival ----------
st.sc('street', "Then came the festival. Whoever helped the town most wins the *Golden* *Star.*",
      o={'time': 'dusk', 'theme': 'festival', 'plaza': [0, -1], 'shops': shops('PIZZA')},
      crowd=CR(22, [-13, 13, -2.6, 3], 'cheer', exprs=['happy', 'star', 'joy', 'love'], lookAt=[0, -1]),
      cam=cam((0, 9, 22), (0, 3, 0), to=(0, 7, 17), fov=40), cards=[CARD('GOLDEN STAR FESTIVAL', 0.12, dur=2.4, color='#ffcd1f')],
      fx=[FX('confetti', 0.1)], hud={1: None})
st.sc('stage', "Will the Night Fixer please step forward? the mayor asked.",
      A('teacher', 0, -5, 'talk', 'smile', y=1.2, look=MAYOR, id='mayor'), props=[P('trophy', 2.2, 1.2, -5, scale=1.4, spin=1)],
      o={'banner': 'GOLDEN STAR', 'seats': True}, crowd=CR(20, [-11, 11, 3.2, 11], 'idle', layout='rows', ry=BACK, exprs=['neutral']),
      cam=cam((0, 6, 20), (0, 3.6, -5), to=(0, 5.2, 15), fov=36))
st.sc('stage', "Nobody moved. Then Rex walked on stage. It was *me,* he said.",
      A('bully', -1, -4.6, 'talk', 'smug', y=1.2), A('teacher', 2, -5, 'shock', 'shock', y=1.2, ry=-0.5, look=MAYOR),
      o={'banner': 'GOLDEN STAR', 'seats': True}, crowd=CR(20, [-11, 11, 3.2, 11], 'shock', layout='rows', ry=BACK, exprs=['shock']),
      fx=[FX('zoom', 0.55, 1.2)])
st.sc('stage', "The crowd went *wild.* Rex's counter climbed.",
      A('bully', 0, -4.6, 'cheer', 'evil', y=1.2), o={'banner': 'GOLDEN STAR', 'seats': True},
      crowd=CR(22, [-11, 11, 3.2, 11], 'cheer', layout='rows', ry=BACK, exprs=['happy']),
      fx=[FX('confetti', 0)], hud={0: H("REX:", "{n} ★", frm=999, to=1150, count=2.5, **REXB)},
      cam=cam((0, 2.6, 2), (0, 5.4, -4.6), to=(0, 2.8, 0.5), fov=46), autoShots=False)
st.sc('stage', "In the back, Sam said nothing. He just looked at his yellow-stained *sneakers.*",
      sam(12.8, 8, 'sad', 'sad', ry=-0.3), o={'banner': 'GOLDEN STAR', 'seats': True},
      crowd=CR(18, [-11, 11, 3.2, 8.4], 'cheer', layout='rows', ry=BACK, exprs=['happy']),
      shots=[{'at': 0, 'cam': cam((10, 5.2, 18), (12.8, 3.6, 8), to=(10.6, 5, 15.5), fov=40)},
             {'at': 0.5, 'cam': cam((12.0, 4.9, 13.4), (12.8, 4.4, 8), to=(12.2, 4.8, 12.6), fov=40)}],
      hud={0: H("SAM:", "0 ★", **SAMB)})

# ---------- ACT 5: the twist ----------
st.sc('stage', "Then the festival lights *died.* Every single one.",
      A('bully', 0, -4.6, 'scared', 'scared', y=1.2), o={'banner': 'GOLDEN STAR', 'seats': True, 'lightsN': .05, 'bg': '#05030a', 'spots': []},
      crowd=CR(20, [-11, 11, 3.2, 11], 'scared', layout='rows', ry=BACK, exprs=['scared']),
      fx=[FX('flash', 0, 0.25, color='#000'), FX('vignette', 0)], cam=cam((0, 5, 14), (0, 3.5, -4.6), to=(0, 4.6, 11), fov=40))
st.sc('stage', "Night Fixer, fix it! Rex froze. He didn't even know where the fuse box *was.*",
      A('bully', 0, -4.6, 'scared', 'scared', y=1.2, ry=-0.3), A('teacher', 2.4, -5, 'point', 'angry', y=1.2, ry=-0.9, look=MAYOR),
      props=[I('sweat', 0.8, 7.4, -4.6, at=0.6)], o={'banner': 'GOLDEN STAR', 'seats': True, 'lightsN': .15, 'bg': '#05030a', 'spots': []}, fx=[FX('vignette', 0)])
st.sc('stage', "Sam stood up. Walked to the panel. Two wires. One *twist.*",
      sam(6, 3, 'walk', 'smug', ry=-2.6, to=(8.6, -1.2)), props=[P('box', 9.6, 2.6, -2, w=1.4, h=2, d=.4, color='#555566'), P('glow', 9.6, 2.8, -1.7, r=.15, color='#ffcd1f', i=8)],
      o={'banner': 'GOLDEN STAR', 'seats': True, 'lightsN': .15, 'bg': '#05030a', 'spots': []}, fx=[FX('vignette', 0)],
      cam=cam((1, 5, 16), (8, 3, 0), to=(2, 4.8, 14), fov=40), autoShots=False)
st.sc('street', "*Click.* Every light in Blockhaven came on at once.",
      sam(0, 0.8, 'cheer', 'star'), o={'time': 'night', 'theme': 'festival', 'plaza': [0, -1.5], 'shops': shops('PIZZA')},
      props=[P('rays', 0, 3.5, -0.5, s=20)], crowd=CR(20, [-12, 12, -2.6, 5], 'shock', lookAt=[0, 0.8], exprs=['shock', 'star']),
      fx=[FX('flash', 0, 0.45), FX('burst', 0.05, 2.2, on='sam', dy=4), FX('sparkle', 0.1)], cam=cam((0, 4.5, 11), (0, 4, 0), to=(0, 4.4, 8.5), fov=42))
st.sc('street', "Pia saw it. A flashlight in his pocket. Yellow paint on his shoes. It's *him.*",
      A('pia', -2, 1, 'point', 'star', ry=0.5), sam(1.8, 0.6, 'idle', 'worried', ry=-0.4),
      o={'time': 'night', 'theme': 'festival', 'shops': shops('PIZZA')}, crowd=CR(10, [-12, 12, -2.6, 4], 'idle', lookAt=[1.8, 0.6], exprs=['shock']),
      props=[P('glow', 2.4, 0.3, 1.2, r=.25, color='#ffcd1f', i=14)], fx=[FX('ring', 0.75, 1.2, on='sam', dy=2)])
st.sc('street', "Sam was the Night *Fixer.*",
      sam(0, 0.6, 'idle', 'smile'), A('pia', -3, 0.8, 'cheer', 'love', ry=0.6), A('milo', 3, 0.8, 'shock', 'star', ry=-0.6),
      o={'time': 'night', 'theme': 'festival', 'shops': shops('PIZZA')}, crowd=CR(14, [-12, 12, -2.6, 5], 'cheer', lookAt=[0, 0.6], exprs=['star', 'love']),
      fx=[FX('sparkle', 0, on='sam')], cards=[CARD('THE NIGHT FIXER', 0.45, dur=2, color='#e9ff4f')])

# ---------- ACT 6: payoff ----------
st.sc('stage', "Rex's counter dropped to zero. Fair is *fair.*",
      A('bully', 0, -4.6, 'sad', 'cry', y=1.2), o={'banner': 'GOLDEN STAR', 'seats': True},
      crowd=CR(14, [-11, 11, 3.2, 11], 'idle', layout='rows', ry=BACK, exprs=['angry']),
      hud={0: H("REX:", "{n} ★", frm=1150, to=0, count=1.6, delay=1.2, **REXB)}, fx=[FX('tint', 0, color='#3a4aff', s=.12)])
st.sc('street', "Grandpa Gus gave Sam a star. Then Milo. Then Pia.",
      sam(0, 0.6, 'idle', 'shock'), A('gus', -2.6, 0.9, 'wave', 'joy', ry=0.6), A('milo', 2.6, 1, 'cheer', 'happy', ry=-0.6), A('pia', 4.6, 1.6, 'cheer', 'happy', ry=-0.7),
      o={'time': 'night', 'theme': 'festival', 'shops': shops('BAKERY')},
      hud={0: H("SAM:", "{n} ★", frm=0, to=3, count=2.6, delay=.8, **SAMB)}, fx=[FX('sparkle', 0.2, on='sam')])
st.sc('street', "Then the baker. The mail lady. The *whole* town lined up.",
      sam(-4, 0.4, 'laughcry', 'laughcry', ry=0.9), crowd=CR(24, [-2, 14, -2.4, 4.6], 'cheer', lookAt=[-4, 0.4], exprs=['happy', 'love', 'star', 'joy']),
      o={'time': 'night', 'theme': 'festival', 'shops': shops('ICE CREAM')}, cam=cam((-7, 6, 14), (3, 3, 0), to=(-6, 5.4, 11)),
      hud={0: H("SAM:", "{n} ★", frm=3, to=640, count=3.5, delay=.3, **SAMB)}, fx=[FX('hearts', 0, x=.5, y=.5, r=300)])
st.sc('street', "By midnight: twelve hundred and four stars. The exact population of *Blockhaven.*",
      sam(0, 0.8, 'cheer', 'star'), o={'time': 'night', 'welcome': [0, -1.8], 'theme': 'festival'},
      crowd=CR(20, [-13, 13, -1, 5], 'cheer', lookAt=[0, 0.8], exprs=['happy', 'love', 'star']),
      props=[P('rays', 0, 4, -1.2, s=22, o=.6)], fx=[FX('confetti', 0), FX('burst', 0.55, on='sam', dy=4)],
      hud={0: H("SAM:", "{n} ★", frm=640, to=1204, count=3.2, delay=.2, size=46, **SAMB)},
      cam=cam((0, 4.6, 14), (0, 4.4, -1.8), to=(0, 4.4, 10.5), fov=40))
st.sc('street', "The kid with zero stars had been lighting up the whole town all *along.*",
      sam(0, 0.6, 'cheer', 'joy'), props=[P('trophy', 0, 5.6, 1.2, spin=1.2, scale=.9), P('rays', 0, 4, -0.6, s=16)],
      o={'time': 'night', 'theme': 'festival', 'plaza': [0, -2.2], 'shops': shops('BAKERY')}, crowd=CR(16, [-12, 12, -2.6, 5], 'cheer', lookAt=[0, 0.6]),
      fx=[FX('sparkle', 0), FX('confetti', 0)], cam=cam((0, 4.2, 9), (0, 4.6, 0), to=(0, 4.4, 7), fov=42), autoShots=False)

st.save()
