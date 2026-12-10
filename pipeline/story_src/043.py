import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('043', 'shadow-dance', 'His Shadow Moved First', 'mystery', 'Supernatural',
    "His Shadow Started Moving On Its Own… It Wanted ONE Thing 👤🕺 #shorts",
    "Sam was the shyest kid in Blockhaven. Then his shadow started waving at people. Pointing at things. Signing his name on sheets. And one night... it stood up off the wall. 👤\n\nWhat would YOUR shadow do?",
    "#shorts #blockhaven #supernatural #shadow #talentshow #animation #animatedstory #storytime")

def sam(x, z, anim='idle', face='worried', **kw): return A('kid', x, z, anim, face, id='sam', **kw)
def shade(x, z, anim='idle', face='smile', **kw): return A('shadow', x, z, anim, face, id='shade', **kw)
def MOVES(n, **kw): return {0: H("SHADOW MOVES:", str(n), bg='#1d1630', **kw)}
SCHOOL = lambda **o: {'wall': '#bfe0ff', 'furniture': ['lockers', 'board', 'clock', 'banner'], 'bannerText': 'TALENT SHOW FRIDAY!', **o}
STAGE = lambda **o: {'banner': 'TALENT SHOW', 'seats': True, **o}
AUD = lambda anim='idle', ex='neutral': CR(22, [-11, 11, 3.2, 11], anim, layout='rows', ry=BACK, exprs=[ex])

# ---------- ACT 1 ----------
st.sc('room', "Sam was the shyest kid in Blockhaven. When the talent show sign-up went around... he passed it on *without* *writing* *a* *thing.*",
      sam(1.4, 0.6, 'idle', 'worried', ry=-0.4), A('pia', -1.8, 0.4, 'talk', 'happy', ry=0.5), P('letter', 0, 3.6, 1.6, scale=1.6), o=SCHOOL(),
      cards=[CARD('TALENT SHOW', 0.2, sub='SIGN UP TODAY!', dur=1.6)])
st.sc('room', "But at home, with the door locked, Sam danced. Every night. Spins. Slides. The *moonwalk.* Nobody ever saw. Except his *shadow.*",
      sam(0, 0.6, 'cheer', 'joy', spin=1), shade(0, -5.2, 'cheer', 'joy', scale=1.3), o={'night': True, 'furniture': ['bed', 'lamp', 'poster', 'rug'], 'blanket': '#3ecf6e'},
      fx=[FX('sparkle', 1.4, x=.5, y=.5, r=160)])
st.sc('street', "Monday morning, Mrs. Lopez waved at Sam. Sam was too shy to wave back. But his shadow on the wall... *waved.*",
      sam(0, 1.4, 'idle', 'shock', ry=-0.4), shade(-0.6, -1.4, 'wave', 'smile'), A('mom', 3.4, 2, 'wave', 'smile', ry=-0.6), o={'time': 'morning', 'shops': shops('BAKERY')}, hud=MOVES(1),
      fx=[FX('ring', 2.6, 1.2, x=.42, y=.48, color='#7a4cff')])

# ---------- ACT 2: escalation ----------
st.sc('room', "Tuesday, in class, it pointed at the answer on the board. Wednesday, it *high-fived* *Pia's* *shadow.*",
      sam(0, 1, 'idle', 'shock'), shade(-1.4, -5.2, 'point', 'happy', scale=1.2), o=SCHOOL(), hud={0: H("SHADOW MOVES:", "{n}", frm=1, to=5, delay=0.4, bg='#1d1630')},
      cards=[CARD('TUESDAY', 0, dur=1), CARD('WEDNESDAY', 2.2, dur=1)])
st.sc('room', "And at lunch, it did the *worm* across the cafeteria wall. Everyone turned and stared at *Sam.*",
      shade(-1.2, -4.8, 'fly', 'joy', y=1.6, scale=1.2, spin=1), sam(2.6, 3, 'facepalm', 'worried', ry=-2.6), A('npc', -5.6, 0.6, 'laugh', 'laugh', ry=0.6), A('pia', 5.4, 0, 'shock', 'shock', ry=-0.8), A('bully', -4.2, 2.6, 'point', 'laugh', ry=0.9), o=SCHOOL(),
      hud=MOVES(9), fx=[FX('speed', 0.4, 1.4, dir='h')],
      cam=cam((-0.6, 6.4, 13), (-0.6, 3.6, -4), to=(-0.4, 6.2, 12), fov=50), autoShots=False)
st.sc('room', "Then Sam checked the sign-up sheet. At the very bottom, in wobbly shadow-gray letters, was his *name.*",
      P('sign', 0, 0, 1.2, lines=['TALENT SHOW', '1. PIA - SINGING', '2. REX - JOKES', '3. SAM - DANCE'], lift=3.4, w=2.6, h=2.2, bg='#fff6dc', ink='#1d1630', posts=False), o=SCHOOL(),
      cam=cam((0, 4.6, 8.6), (0, 4.5, 1.2), to=(0, 4.6, 7.6), fov=40), autoShots=False, hud=MOVES(10), fx=[FX('ring', 1.8, 1.4, x=.5, y=.62, color='#ff3b3b')])
st.sc('room', "Sam ran home and pulled the curtains. NO talent show! he yelled at the wall. The shadow just... *crossed* *its* *arms.*",
      sam(-1.4, 1.4, 'point', 'angry', ry=-0.3), shade(1.6, -5.2, 'idle', 'angry', ry=0, scale=1.2), o={'night': True, 'furniture': ['bed', 'lamp', 'poster'], 'blanket': '#3ecf6e'},
      fx=[FX('bubble', 1.2, pos='sam', text='NO!', size=50)])

# ---------- ACT 3: it stands up ----------
st.sc('room', "That night, Sam woke up. The lamp was off. But his shadow was still there. And then it *peeled* *off* *the* *wall.*",
      shade(0, -4.4, 'walk', 'creepy', to=(0, -1.6), scale=1.15), sam(-2.6, 1.6, 'scared', 'scared', ry=0.6), o={'night': True, 'furniture': ['bed', 'poster'], 'blanket': '#3ecf6e'},
      fx=[FX('vignette', 0), FX('glitch', 1.6, 0.5)])
st.sc('room', "Sam pulled the blanket over his head. Something tapped his shoulder. *Tap.* *Tap.*",
      sam(0, 0.4, 'sleep', 'scared'), o={'night': True, 'furniture': ['bed', 'lamp', 'poster'], 'blanket': '#3ecf6e'}, cam=cam((1.6, 4.4, 4.6), (0, 2.4, 0), fov=38), autoShots=False,
      fx=[FX('vignette', 0), FX('zoom', 1.4, 0.4), FX('zoom', 2.2, 0.4)])
st.sc('room', "He peeked out. The shadow was holding a drawing. A stage. A spotlight. And two dancers. One kid... and one *shadow.*",
      shade(0, -0.6, 'idle', 'happy', scale=1.1), P('sign', 0, 0, 0.9, lines=['☆ STAGE ☆', '🕺 + 👤'], lift=3, w=2, h=1.5, bg='#fff6dc', ink='#1d1630', posts=False),
      o={'night': True, 'furniture': ['bed', 'lamp', 'poster'], 'blanket': '#3ecf6e'}, cam=cam((0, 4.6, 8), (0, 4.6, 0), to=(0, 4.6, 7)), autoShots=False, fx=[FX('sparkle', 0.8, x=.5, y=.6, r=120)])

# ---------- ACT 4: why ----------
st.sc('street', "The next day, Sam told Grandpa Gus everything. Gus didn't laugh. He nodded slowly, like he'd heard it *before.*",
      A('gus', 1.6, 0.6, 'sit', 'neutral', ry=-0.5), sam(-1.6, 1, 'talk', 'worried', ry=0.5), P('bench', 1.6, 0, 0), o={'time': 'afternoon', 'shops': shops('CAFE')})
st.sc('street', "Shadows remember everything you were too scared to do, Gus said. Every dance you did alone. It's been practicing *with* *you.*",
      A('gus', 0, 1, 'talk', 'smile'), o={'time': 'afternoon', 'shops': shops('CAFE')}, fx=[FX('sparkle', 2, x=.5, y=.4, r=150)])
st.sc('street', "It doesn't want to scare you. It wants to be *seen.* Just *once.*",
      sam(0, 1, 'idle', 'sad'), shade(1.2, -1.6, 'idle', 'sad'), o={'time': 'golden', 'shops': shops('CAFE')}, fx=[FX('vignette', 1)])

# ---------- ACT 5: the show ----------
st.sc('stage', "Friday. Three hundred people. Sam stood in the spotlight... and *froze.*",
      sam(0, -4.6, 'frozen', 'scared', y=1.2), o=STAGE(), crowd=AUD('idle', 'neutral'), hud={0: H("APPLAUSE:", "{n}%", frm=0, to=0, bg='#ff3b6b')},
      fx=[FX('vignette', 0)], cards=[CARD('FRIDAY', 0, dur=1)])
st.sc('stage', "Somebody coughed. Somebody giggled. Sam's legs were shaking so hard his shoes *squeaked.*",
      A('bully', 0, 4, 'laugh', 'smug', ry=BACK), o=STAGE(), crowd=AUD('laugh', 'laugh'), fx=[FX('bubble', 1.2, pos=[0, 9, 4], text='hehehe', size=36)])
st.sc('stage', "Then the spotlight flickered... and a GIANT shadow rose up on the curtain behind him. It *bowed.*",
      shade(0, -6, 'wave', 'joy', y=1.2, scale=2.4), sam(0, -3.6, 'shock', 'shock', y=1.2), o=STAGE(back='#f4e2b8'), crowd=AUD('shock', 'shock'),
      cam=cam((0, 9.4, 18), (0, 7, -6), to=(0, 9.2, 16), fov=48), autoShots=False, fx=[FX('flash', 0.3, 0.3), FX('burst', 0.6, color='#ffcd1f')])
st.sc('stage', "And then it started to *dance.* Spin. Slide. Moonwalk. Exactly like Sam did in his room. Sam took one breath... and *danced* *with* *it.*",
      shade(0, -6, 'cheer', 'joy', y=1.2, scale=2.4, spin=1), sam(0, -3.6, 'cheer', 'joy', y=1.2, spin=1), o=STAGE(back='#f4e2b8'), crowd=AUD('cheer', 'happy'),
      hud={0: H("APPLAUSE:", "{n}%", frm=0, to=100, delay=0.6, bg='#ff3b6b')}, fx=[FX('sparkle', 0.4), FX('speed', 2, 1.6)])
st.sc('stage', "Perfect sync. Every move. The crowd jumped out of their seats. Even Rex was *clapping.*",
      sam(0, -3.6, 'cheer', 'joy', y=1.2), o=STAGE(), crowd=AUD('cheer', 'joy'), hud={0: H("APPLAUSE:", "100%", bg='#3ecf6e')},
      fx=[FX('confetti', 0.4), FX('burst', 1.6, color='#7a4cff')])
st.sc('stage', "First place. Sam held the trophy up high. And his shadow held up a shadow trophy right *beside* *it.*",
      sam(-0.6, -4.6, 'cheer', 'joy', y=1.2), P('trophy', 0.4, 5.4, -4.6, scale=1.2, spin=1), shade(1.6, -6.2, 'cheer', 'joy', y=1.2, scale=1.4), o=STAGE(back='#f4e2b8'),
      crowd=AUD('cheer', 'happy'), hud={0: H("WINNER:", "SAM 🏆", bg='#ffcd1f', ink='#1d1630')}, fx=[FX('confetti', 0), FX('sparkle', 0.6)])

# ---------- ending sting ----------
st.sc('street', "After that, Sam's shadow went back to normal. Copying him. Being a regular, boring *shadow.*",
      sam(0, 1, 'wave', 'happy'), shade(-0.6, -1.4, 'wave', 'happy'), o={'time': 'sunset', 'shops': shops('CAFE')}, hud={0: H("SHADOW MOVES:", "0", bg='#3ecf6e')})
st.sc('room', "But on Monday, Pia, the girl who never sings out loud... noticed *her* shadow was *humming.*",
      A('pia', 0, 1, 'idle', 'shock'), A('shadow', -1.4, -5.2, 'talk', 'joy', look={'hairType': 'buns'}, scale=1.2), o=SCHOOL(),
      fx=[FX('bubble', 1.6, pos=[-1.4, 7, -5.2], text='♪ ♫ ♪', size=44), FX('zoom', 2.4, 1)], hud={0: H("SHADOW MOVES:", "1", bg='#1d1630')})

st.save()
