import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('029', 'snow-messages', 'Messages in the Snow', 'warm', 'Heartwarming',
    "Every Morning, a New Message Appeared in the Snow Outside His Hospital Window 🥹❄️ #shorts",
    "Theo broke his leg and got stuck in the hospital for the whole winter festival. Then, every morning, giant letters appeared in the snow below his window. Nobody knew who wrote them… until one night. 💛\n\nWho do you think it was?",
    "#shorts #blockhaven #heartwarming #wholesome #winter #animation #animatedstory #storytime")

HOSP = {'furniture': ['bed', 'plant', 'frames', 'lamp'], 'blanket': '#9fd4ff', 'wall': '#e8f4f4', 'floor': '#b8c8d8', 'bedX': -4.5, 'winX': 3.5}
def theo(anim='sit', face='sad', **kw): return A('kid', -4.5, -1.8, anim, face, y=1.0, id='theo', noClose=kw.pop('noClose', False), **kw)
CAST = P('box', -4.1, 1.75, -0.1, w=.6, h=.6, d=1.8, color='#ffffff')
SNOWPARK = lambda **o: {'theme': 'snow', 'time': 'morning', 'playground': False, **o}
WINDOW_VIEW = cam((0, 15, 15), (0, 0, -1.5), to=(0, 14.4, 13.6), fov=42)
def DAYS(frm, to=None, **kw): return {0: H("DAYS IN HOSPITAL:", "{n}", frm=frm, to=to if to is not None else frm, bg='#3a8bff', **kw)}
def MSGS(frm, to, **kw): return {1: H("SNOW MESSAGES:", "{n}", frm=frm, to=to, bg='#22b8a8', pos='top2', **kw)}
REXH = {'shirt': '#2a2a3a', 'hood': '#1d1d2a', 'pants': '#2a2a3a'}

# ---------- ACT 1 ----------
st.sc('park', "On the first snow day of the year, Theo took the sled down Dead Man's Hill. He did *not* make it to the bottom.",
      A('kid', -6, -4, 'scared', 'scared', y=3, to=(4, 0, 2), ry=0.9, id='theo0'), P('box', -6, 2.6, -4, w=2.6, h=.3, d=1.2, color='#e0483c', to=[4, -0.4, 2]),
      o=SNOWPARK(), fx=[FX('snow', 0), FX('speed', 0, dir='h'), FX('flash', 0.85, 0.3)], cam=cam((9, 5, 14), (-1, 2.4, -1), to=(8, 4.6, 12.4)), autoShots=False, shake=0)
st.sc('room', "Broken leg. Three weeks in the hospital. He'd miss the Winter Festival. The *whole* thing.",
      theo(), CAST, o=HOSP, hud=DAYS(1), cards=[CARD('WINTER FESTIVAL: 14 DAYS', 0.55, dur=2, color='#7fd4ff')], fx=[FX('snow', 0, n=30)])
st.sc('room', "Nobody visited. His friends were all out sledding. All he could see was the empty park below his *window.*",
      theo(face='cry'), CAST, o=HOSP, hud=DAYS(1, 3, count=1.4, delay=.6), cam=cam((-1, 5.4, 5), (-4.5, 4, -1.8), to=(-1.6, 5, 3.6)))
st.sc('park', "Then, on the third morning, Theo looked out the window... and *froze.*",
      o=SNOWPARK(), props=[P('snowtext', 0, 0, -2.6, text='HI\nTHEO', w=8, h=7)], cam=WINDOW_VIEW, autoShots=False, fx=[FX('window', 0), FX('snow', 0, n=50)])
st.sc('room', "Someone had stamped giant letters in the snow. HI THEO. Thirty feet *wide.*",
      theo(face='shock', at=[[2.6, 'sit', 'star']]), CAST, o=HOSP, hud={**DAYS(3), **MSGS(0, 1, delay=1)}, fx=[FX('sparkle', 0.4, on='theo')])

# ---------- ACT 2: the mystery ----------
st.sc('park', "The next morning, a new one. GET WELL SOON. With a snowman army *waving.*",
      *[P('snowman', x, 0, z) for x, z in [(-8, -6), (-5, -7), (5, -7), (8, -6), (-11, -4), (11, -4)]], o=SNOWPARK(),
      props=[P('snowtext', 0, 0, -2.6, text='GET\nWELL', w=8, h=7)], cam=WINDOW_VIEW, autoShots=False, hud={**DAYS(4), **MSGS(1, 2, delay=.4)}, fx=[FX('window', 0)])
st.sc('park', "Then a giant sled. Then a smiley face. Then the words: *Don't* *give* *up.*",
      o=SNOWPARK(time='afternoon'), props=[P('snowtext', 0, 0, -2.6, text="DON'T\nGIVE UP", w=8, h=6)], cam=WINDOW_VIEW, autoShots=False,
      hud={**DAYS(4, 9, count=2.4, delay=.2), **MSGS(2, 7, count=2.4, delay=.2)}, fx=[FX('window', 0), FX('snow', 0, n=40)])
st.sc('room', "Every morning, Theo woke up early just to see the snow. The nurses started coming to look *too.*",
      theo(face='joy'), CAST, A('mom', 1.8, 1, 'idle', 'love', ry=-0.6, look={'shirt': '#ffffff', 'sleeve': '#ffffff', 'hairType': 'bun', 'hair': '#3a2a20'}),
      A('mom', 3.6, 0.2, 'point', 'happy', ry=-1.2, look={'shirt': '#9fd4ff', 'sleeve': '#9fd4ff', 'hairType': 'short', 'hair': '#8a4a2a'}), o=HOSP,
      fx=[FX('hearts', 0.4, x=.6, y=.45, r=200)])
st.sc('room', "When Milo finally visited, Theo asked: Who is *doing* this? Milo had no idea.",
      theo(face='happy'), CAST, A('milo', -1.4, 0.6, 'idle', 'shock', ry=-0.7), o=HOSP, hud={**DAYS(10), 1: None})
st.sc('park', "So that night, Milo hid behind a tree in the park. And waited. Eleven. Twelve. *Two* *A.M.*",
      A('milo', -5.6, -3, 'idle', 'worried', ry=0.6), o=SNOWPARK(time='night'), cam=cam((-9, 3.4, 4), (-4, 3, -4), to=(-8.4, 3.4, 3)),
      hud={0: H("TIME:", "11:00 PM", bg='#1d1630')}, extraHud=[H("TIME:", "12:00 AM", at=0.33, bg='#1d1630', slot=0), H("TIME:", "2:00 AM", at=0.66, bg='#d9364a', slot=0)], fx=[FX('vignette', 0), FX('snow', 0, n=40)])
st.sc('park', "A figure in a dark hoodie stomped into the park with a shovel. And started *writing.*",
      A('kid', 1, -1, 'walk', ry=-0.8, look=REXH, to=(-2, 1), noClose=True, id='hood'), P('box', 2, 1.8, -1.6, w=.2, h=3.2, d=.2, color='#8a5a36', to=[-1, 1.8, 0.4]),
      A('milo', -5.6, -3, 'idle', 'shock', ry=0.6), o=SNOWPARK(time='night'), cam=cam((-9, 3.4, 4), (-1, 3, -1), to=(-8.4, 3.4, 3)), fx=[FX('vignette', 0)])
st.sc('park', "Milo tiptoed closer. The hood fell back. Spiky red hair. It was *Rex.*",
      A('bully', 0, 0, 'shock', 'shock', ry=-0.5), A('milo', -3, 1.8, 'shock', 'shock', ry=1.2), o=SNOWPARK(time='night'),
      props=[P('snowtext', 2, 0, -3, text='7 MORE\nDAYS', w=7, h=5)], fx=[FX('zoom', 0.6, 1.2), FX('vignette', 0)])

# ---------- ACT 3: the confession ----------
st.sc('park', "Rex looked at his boots. I dared him to take that hill. I pushed his sled. It's my *fault.*",
      A('bully', 0, 0, 'sad', 'cry', talk=[0, 5]), A('milo', -3, 1.8, 'idle', 'sad', ry=1.2), o=SNOWPARK(time='night'), fx=[FX('snow', 0, n=40)])
st.sc('park', "I was too scared to visit. So I just... wrote. Every night. Since day *one.*",
      A('bully', 0, 0, 'sad', 'cry'), o=SNOWPARK(time='night'), props=[P('snowtext', 0, 0, -3.6, text='7 MORE\nDAYS', w=7, h=5)],
      cam=cam((0, 5, 7), (0, 3.4, 0), to=(0, 4.6, 5.6)), autoShots=False)
st.sc('park', "Milo thought for a moment. Then he grabbed a shovel. The festival's in seven days, he said. Let's make it *big.*",
      A('bully', -1.4, 0, 'idle', 'shock', ry=0.4), A('milo', 1.6, 0.6, 'talk', 'smug', ry=-0.5), P('box', 2.6, 1.8, 0.6, w=.2, h=3.2, d=.2, color='#8a5a36'),
      o=SNOWPARK(time='night'), fx=[FX('burst', 0.6, 1.6, x=.5, y=.4)])

# ---------- ACT 4: the festival comes to him ----------
st.sc('room', "Festival night. Theo sat alone, listening to the music far away. Then the nurse turned off his *lights.*",
      theo(face='sad'), CAST, o={**HOSP, 'night': True}, hud=DAYS(17), fx=[FX('fade', 0.8, 0.7, out=True, color='#000')])
st.sc('park', "Outside, three hundred lanterns lit up all at once. Spelling one *word.*",
      *[P('lantern', x * .55 - 3.4, 0.3, z * .7 - 5, color=['#ffd27a', '#ff9ec1', '#7fd4ff'][(x + z) % 3]) for x, z in
        [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (-1, 0), (1, 0), (3, 0), (3, 1), (3, 2), (3, 3), (3, 4), (4, 2), (5, 0), (5, 1), (5, 2), (5, 3), (5, 4),
         (7, 0), (7, 1), (7, 2), (7, 3), (7, 4), (8, 0), (8, 2), (8, 4), (10, 0), (10, 1), (10, 2), (10, 3), (10, 4), (11, 0), (11, 4), (12, 0), (12, 1), (12, 2), (12, 3), (12, 4)]],
      o=SNOWPARK(time='night'), props=[P('snowtext', 0, 0, -1.6, text='THEO', w=8, h=4, color='rgba(255,210,120,.35)', glowc='#ffb040')],
      crowd=CR(22, [-16, 16, -14, -9], 'cheer', exprs=['happy', 'joy'], lookAt=[0, 40]), cam=WINDOW_VIEW, autoShots=False,
      hud={1: H("LANTERNS:", "{n}", frm=0, to=312, count=2.6, delay=1, bg='#ffb020', pos='top2')}, fx=[FX('window', 0), FX('sparkle', 0.4)])
st.sc('park', "The whole town was down there. Waving up at one window. Singing so loud, Theo could hear every *word.*",
      crowd=CR(24, [-14, 14, -4, 6], 'wave', exprs=['happy', 'love', 'joy'], lookAt=[0, 40]), o=SNOWPARK(time='night', theme='festival'),
      cam=cam((0, 4, 12), (0, 6, -4), to=(0, 4.4, 10), fov=46), fx=[FX('confetti', 0.3), FX('snow', 0, n=40)])
st.sc('room', "Theo pressed his face to the glass. And cried the *happy* kind of tears.",
      theo(face='laughcry'), CAST, P('glow', 3.5, 5, -5.2, r=.8, color='#ffb040', i=20), o={**HOSP, 'night': True}, fx=[FX('hearts', 0.3, on='theo')])

# ---------- ACT 5: payoff ----------
st.sc('room', "The next morning, someone knocked on his door. Rex. Holding two hot cocoas. I'm sorry, he said. It was *me.*",
      theo(face='shock'), CAST, A('bully', -1, 0.8, 'idle', 'cry', ry=-0.7), P('box', -0.3, 2.8, 1.6, w=.4, h=.5, d=.4, color='#ffffff'), o=HOSP, hud={0: None, 1: None})
st.sc('room', "Theo was quiet for a long time. Then he held out a marker. Sign my *cast?*",
      theo(face='smile'), CAST, A('bully', -2.6, 0.6, 'idle', 'shock', ry=-0.9), P('glow', -3.8, 2.6, 0.6, r=.1, color='#3a8bff', i=1), o=HOSP)
st.sc('room', "Rex wrote one word: *Sorry.* And Theo laughed. Next winter, he said, I'm pushing *you* down the hill.",
      theo(face='laughcry'), A('bully', -2.6, 0.6, 'laugh', 'joy', ry=-0.9), P('box', -4.1, 1.75, -0.1, w=.6, h=.6, d=1.8, color='#ffffff'),
      P('sign', -4.1, 2.1, 0.5, lines=['SORRY - REX'], w=1.2, h=.4, lift=0, posts=False, bg='#ffffff', ink='#3a8bff', border='#ffffff', frame='#ffffff', rot=[-1.2, 0, 0]),
      o=HOSP, fx=[FX('sparkle', 0.5, x=.5, y=.5, r=200)], cards=[CARD('BEST FRIENDS SINCE', 0.75, sub='THE WORST SLED RIDE EVER', dur=2.4, color='#ffcd1f')])

st.save()
