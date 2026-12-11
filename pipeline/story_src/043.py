import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('043', 'shadow-dance', 'His Shadow Moved First', 'mystery', 'Supernatural',
    "His Shadow Started Moving On Its Own… It Wanted ONE Thing 👤🕺 #shorts",
    "Sam was the shyest kid in Blockhaven. Then his shadow started waving at people. Pointing at things. Signing his name on sheets. And one night... it stood up off the wall. 👤\n\nWhat would YOUR shadow do?",
    "#shorts #blockhaven #supernatural #shadow #talentshow #animation #animatedstory #storytime")

def sam(x, z, anim='idle', face='worried', **kw): return A('kid', x, z, anim, face, id='sam', look={'hairType': 'messy', 'hair': '#e8b030', 'hat': 'beanie', 'hatColor': '#ff7a1f', 'hatBand': '#ffcd1f', **kw.pop('look', {})}, **kw)
def shade(x, z, anim='idle', face='smile', **kw): return A('shadow', x, z, anim, face, id='shade', **{'flat': True, 'noFace': True, 'keep': True, **kw})
def wall(x, anim='idle', scale=1.2, **kw): return shade(x, -5.85, anim, scale=scale, **kw)
def ground(x, z, anim='idle', **kw): return shade(x, z - 0.1, anim, y=0.2, rx=-1.57, **kw)
def MOVES(n, **kw): return {0: H("SHADOW MOVES:", str(n), bg='#1d1630', **kw)}
SCHOOL = lambda **o: {'wall': '#bfe0ff', 'furniture': ['lockers', 'board', 'clock', 'banner'], 'bannerText': 'TALENT SHOW FRIDAY!', **o}
SWALL = lambda **o: {'wall': '#bfe0ff', 'furniture': ['clock', 'frames'], **o}  # clear wall for the shadow
STAGE = lambda **o: {'banner': 'TALENT SHOW', 'seats': True, **o}
AUD = lambda anim='idle', ex='neutral': CR(22, [-11, 11, 3.2, 11], anim, layout='rows', ry=BACK, exprs=[ex])

# ---------- ACT 1 ----------
st.sc('room', "My shadow signed me up for the talent show. *I* *didn't.* I'm Sam. The shyest kid in Blockhaven. And Rex says I dance like a *broken* *robot.*",
      sam(1.6, 0.8, 'shock', 'shock', ry=-0.5), wall(-1, 'point', scale=1.3), P('sign', -2.4, 0, -5.4, lines=['TALENT SHOW', '3. SAM - DANCE'], lift=3.4, w=2.4, h=1.4, bg='#fff6dc', ink='#1d1630', posts=False),
      A('bully', 3.4, 2.2, 'laugh', 'smug', ry=-0.8, look={'tag': 'REX'}), o=SWALL(), cam=cam((0.6, 5.6, 13.4), (0.4, 3.8, -2.2), to=(0.6, 5.4, 12.4), fov=54), autoShots=False,
      cards=[CARD('TALENT SHOW', 3.2, sub='SIGN UP TODAY!', dur=1.6, y=.14)], fx=[FX('bubble', 4.6, pos=[3.4, 7.4, 2.2], text='beep boop ROBOT', size=34)])
st.sc('room', "But at home, with the door locked, I danced. Every night. Spins. Slides. The *moonwalk.* Nobody ever saw. Except my *shadow.*",
      sam(0, 0.6, 'cheer', 'joy', spin=1), wall(0, 'cheer', scale=1.3), o={'night': True, 'furniture': ['bed', 'lamp', 'poster', 'rug'], 'blanket': '#3ecf6e'},
      fx=[FX('sparkle', 1.4, x=.5, y=.5, r=160)])
st.sc('street', "Monday morning, Mrs. Lopez waved at me. I was too shy to wave back. But my shadow on the sidewalk... *waved.*",
      sam(0, 1.4, 'idle', 'shock', ry=-0.4), ground(0, 1.4, 'wave'), A('mom', 3.4, 2, 'wave', 'smile', ry=-0.6), cam=cam((1.6, 13.5, 6), (0, 0, -1.4), to=(1.4, 13, 5.4), fov=52), autoShots=False, o={'time': 'morning', 'shops': shops('BAKERY')}, hud=MOVES(1),
      fx=[FX('ring', 2.6, 1.2, x=.42, y=.48, color='#7a4cff')])

# ---------- ACT 2: escalation ----------
st.sc('room', "Tuesday, in class, it pointed at the answer on the board. Wednesday, it *high-fived* *Pia's* *shadow.*",
      sam(0, 1, 'idle', 'shock'), wall(-1.4, 'point'), o=SWALL(), hud={0: H("SHADOW MOVES:", "{n}", frm=1, to=5, delay=0.4, bg='#1d1630')},
      cards=[CARD('TUESDAY', 0, dur=1), CARD('WEDNESDAY', 2.2, dur=1)])
st.sc('room', "And at lunch, it did the *worm* across the cafeteria wall. Everyone turned and stared at *me.*",
      wall(-1.2, 'fly', y=1.6), sam(2.6, 3, 'facepalm', 'worried', ry=-2.6), A('npc', -5.6, 0.6, 'laugh', 'laugh', ry=0.6), A('pia', 5.4, 0, 'shock', 'shock', ry=-0.8), A('bully', -4.2, 2.6, 'point', 'laugh', ry=0.9), o=SWALL(),
      hud=MOVES(9), fx=[FX('speed', 0.4, 1.4, dir='h')],
      cam=cam((-0.6, 6.4, 13), (-0.6, 3.6, -4), to=(-0.4, 6.2, 12), fov=50), autoShots=False)
st.sc('room', "Then I checked the sign-up sheet. At the very bottom, in wobbly shadow-gray letters, was my *name.*",
      P('sign', 0, 0, 1.2, lines=['TALENT SHOW', '1. PIA - SINGING', '2. REX - JOKES', '3. SAM - DANCE'], lift=3.4, w=2.6, h=2.2, bg='#fff6dc', ink='#1d1630', posts=False), o=SCHOOL(),
      cam=cam((0, 4.6, 8.6), (0, 4.5, 1.2), to=(0, 4.6, 7.6), fov=40), autoShots=False, hud=MOVES(10), fx=[FX('ring', 1.8, 1.4, x=.5, y=.62, color='#ff3b3b')])
st.sc('room', "I ran home and pulled the curtains. NO talent show! I yelled at the wall. My shadow just... *crossed* *its* *arms.*",
      sam(-1.4, 1.4, 'point', 'angry', ry=-0.3), wall(1.6, 'idle'), o={'night': True, 'furniture': ['bed', 'lamp', 'poster'], 'blanket': '#3ecf6e'},
      fx=[FX('bubble', 1.2, pos='sam', text='NO!', size=50)])

# ---------- ACT 3: it stands up ----------
st.sc('room', "That night, I woke up. The lamp was off. But my shadow was still there. And then it *peeled* *off* *the* *wall.*",
      shade(0, -4.4, 'walk', 'creepy', to=(0, -1.6), scale=1.15, flat=False, noFace=False), sam(-2.6, 1.6, 'scared', 'scared', ry=0.6), o={'night': True, 'furniture': ['bed', 'poster'], 'blanket': '#3ecf6e'},
      fx=[FX('vignette', 0), FX('glitch', 1.6, 0.5)])
st.sc('room', "I pulled the blanket over my head. Something tapped my shoulder. *Tap.* *Tap.*",
      sam(0, 0.4, 'sleep', 'scared'), o={'night': True, 'furniture': ['bed', 'lamp', 'poster'], 'blanket': '#3ecf6e'}, cam=cam((1.6, 4.4, 4.6), (0, 2.4, 0), fov=38), autoShots=False,
      fx=[FX('vignette', 0), FX('zoom', 1.4, 0.4), FX('zoom', 2.2, 0.4)])
st.sc('room', "I peeked out. My shadow was holding a drawing. A stage. A spotlight. And two dancers. One kid... and one *shadow.*",
      shade(0, -0.6, 'idle', 'happy', scale=1.1, flat=False, noFace=False), P('sign', 0, 0, 0.9, lines=['☆ STAGE ☆', '🕺 + 👤'], lift=3, w=2, h=1.5, bg='#fff6dc', ink='#1d1630', posts=False),
      o={'night': True, 'furniture': ['bed', 'lamp', 'poster'], 'blanket': '#3ecf6e'}, cam=cam((0, 4.6, 8), (0, 4.6, 0), to=(0, 4.6, 7)), autoShots=False, fx=[FX('sparkle', 0.8, x=.5, y=.6, r=120)])

# ---------- ACT 4: why ----------
st.sc('street', "The next day, I told Grandpa Gus everything. Gus didn't laugh. He nodded slowly, like he'd heard it *before.*",
      A('gus', 1.6, 0.6, 'sit', 'neutral', ry=-0.5), sam(-1.6, 1, 'talk', 'worried', ry=0.5), P('bench', 1.6, 0, 0), o={'time': 'afternoon', 'shops': shops('CAFE')})
st.sc('street', "Shadows remember everything you were too scared to do, Gus said. Every dance you did alone. It's been practicing *with* *you.*",
      A('gus', 0, 1, 'talk', 'smile'), o={'time': 'afternoon', 'shops': shops('CAFE')}, fx=[FX('sparkle', 2, x=.5, y=.4, r=150)])
st.sc('street', "It doesn't want to scare you. It wants to be *seen.* Just *once.*",
      sam(0, 1, 'idle', 'sad'), ground(0, 1, 'sad'), cam=cam((1.6, 13.5, 6), (0, 0, -1.4), to=(1.4, 13, 5.4), fov=52), autoShots=False, o={'time': 'golden', 'shops': shops('CAFE')}, fx=[FX('vignette', 1)])

# ---------- ACT 5: the show ----------
st.sc('stage', "Friday. Three hundred people. I stood in the spotlight... and *froze.*",
      sam(0, -4.6, 'frozen', 'scared', y=1.2), o=STAGE(), crowd=AUD('idle', 'neutral'), hud={0: H("APPLAUSE:", "{n}%", frm=0, to=0, bg='#ff3b6b')},
      fx=[FX('vignette', 0)], cards=[CARD('FRIDAY', 0, dur=1)])
st.sc('stage', "Somebody coughed. Rex yelled, beep boop, *robot!* My legs were shaking so hard my shoes *squeaked.*",
      A('bully', 0, 4, 'laugh', 'smug', ry=BACK, look={'tag': 'REX'}), o=STAGE(), crowd=AUD('laugh', 'laugh'), cam=cam((0.4, 6.2, -3.4), (0, 4.6, 5), to=(0.2, 6, -3), fov=48), autoShots=False,
      fx=[FX('bubble', 1.2, pos=[0, 7.6, 4], text='beep boop ROBOT!', size=36)])
st.sc('stage', "Then the spotlight flickered... and a GIANT shadow rose up on the curtain behind me. It *bowed.*",
      shade(0, -10.1, 'wave', 'joy', y=1.2, scale=1.9), sam(0, -3.6, 'shock', 'shock', y=1.2), o=STAGE(back='#f4e2b8', banner=False), crowd=AUD('shock', 'shock'),
      cam=cam((0, 9.4, 18), (0, 7, -6), to=(0, 9.2, 16), fov=48), autoShots=False, fx=[FX('flash', 0.3, 0.3), FX('burst', 0.6, color='#ffcd1f')])
st.sc('stage', "And then it started to *dance.* Spin. Slide. Moonwalk. Exactly like I did in my room. I took one breath... and *danced* *with* *it.*",
      shade(0, -10.1, 'dance', 'joy', y=1.2, scale=1.9), sam(0, -3.6, 'dance', 'joy', y=1.2), o=STAGE(back='#f4e2b8', banner=False), crowd=AUD('cheer', 'happy'),
      hud={0: H("APPLAUSE:", "{n}%", frm=0, to=100, delay=0.6, bg='#ff3b6b')}, fx=[FX('sparkle', 0.4), FX('speed', 2, 1.6)])
st.sc('stage', "Perfect sync. Every move. The crowd jumped out of their seats. And Rex? Rex was *clapping.* Like a *broken* *robot.*",
      sam(0, -3.6, 'cheer', 'joy', y=1.2), A('bully', 1.6, 4, 'cheer', 'shock', ry=BACK, look={'tag': 'REX'}), o=STAGE(), crowd=AUD('cheer', 'joy'), hud={0: H("APPLAUSE:", "100%", bg='#3ecf6e')},
      cam=cam((1.2, 6.2, -3.2), (1.6, 4.8, 4), to=(1, 6, -3), fov=44), cam2=cam((0, 6, 14), (0, 4, -4), fov=46), autoShots=False, fx=[FX('confetti', 0.4)])
st.sc('stage', "First place. I held the trophy up high. And my shadow held up a shadow trophy right *beside* *it.*",
      sam(-0.6, -4.6, 'cheer', 'joy', y=1.2), P('trophy', 0.4, 5.4, -4.6, scale=1.2, spin=1), shade(1.6, -10.1, 'cheer', 'joy', y=1.2, scale=1.8), o=STAGE(back='#f4e2b8', banner=False),
      crowd=AUD('cheer', 'happy'), hud={0: H("WINNER:", "SAM 🏆", bg='#ffcd1f', ink='#1d1630')}, fx=[FX('confetti', 0), FX('sparkle', 0.6)])

# ---------- ending sting ----------
st.sc('street', "After that, my shadow went back to normal. Copying me. Being a regular, boring *shadow.*",
      sam(0, 1, 'wave', 'happy'), ground(0, 1, 'wave'), cam=cam((1.6, 13.5, 6), (0, 0, -1.4), to=(1.4, 13, 5.4), fov=52), autoShots=False, o={'time': 'sunset', 'shops': shops('CAFE')}, hud={0: H("SHADOW MOVES:", "0", bg='#3ecf6e')})
st.sc('room', "But on Monday, Pia, the girl who never sings out loud... noticed *her* shadow was *humming.*",
      A('pia', 0, 1, 'idle', 'shock'), A('shadow', -1.4, -5.85, 'talk', 'joy', look={'hairType': 'buns'}, scale=1.2, flat=True, noFace=True, keep=True), o=SWALL(),
      fx=[FX('bubble', 1.6, pos=[-1.4, 7, -5.2], text='♪ ♫ ♪', size=44), FX('zoom', 2.4, 1)], hud={0: H("SHADOW MOVES:", "1", bg='#1d1630')})

st.save()
