import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *
import sb as _sb
def cam(frm=None, look=None, to=None, k=1.3, **kw):
    f = lambda p: [look[i] + (p[i] - look[i]) * k for i in range(3)]
    return _sb.cam(f(frm), look, to=f(to) if to else None, **kw)
def scam(*a, **kw): return cam(*a, k=1.0, **kw)

# v5 funny/heartwarming. Premise: everyone has a theme song that plays when they walk into a room. Owen's = sad trombone.
# Flaw: Owen avoids entering rooms (climbs through windows). Rival Brayden: epic fanfare. Mentor Grandpa: off-key banjo, walks in proud.
# Flip: at the Winter Dance Owen walks in the front door and dances to his trombone; the DJ remixes it. Twist: Lily's song is a sad trombone too.
st = Story('053', 'theme-song', 'My Theme Song Is a Sad Trombone', 'funny', 'Funny',
    "Everyone Has a Theme Song That Plays When They Walk In… Mine Is a SAD TROMBONE 🎺😭 #shorts",
    "In Blockhaven, everyone has a theme song that plays when they walk into a room. Brayden gets an epic movie trailer. The principal gets the shark music. I get... wah wah wah waaah. 🎺\n\nWhat would YOUR theme song be?",
    "#shorts #blockhaven #funny #themesong #meme #wholesome #animation #animatedstory #storytime",
    voice='am_echo*0.6+bm_fable*0.4', speed=1.24)

OWEN = {'hairType': 'messy', 'hair': '#8a4a2a', 'shirt': '#3a8bff', 'stripe': '#ffffff', 'pants': '#2f3a5a', 'hat': 'beanie', 'hatColor': '#ff7a1f', 'hatBand': '#ffffff'}
def owen(x, z, anim='idle', face='worried', **kw): return A('kid', x, z, anim, face, id='owen', look={**OWEN, **kw.pop('look', {})}, **kw)
BRAY = {'hairType': 'spiky', 'hair': '#f0c040', 'shirt': '#ffffff', 'stripe': '#ffcd1f', 'pants': '#1d1630', 'shoes': '#ffffff'}
def bray(x, z, anim='idle', face='smug', **kw): return A('bully', x, z, anim, face, id='bray', look={**BRAY, **kw.pop('look', {})}, **kw)
def lily(x, z, anim='idle', face='smile', **kw): return A('pia', x, z, anim, face, id='lily', look={'hairType': 'long', 'hair': '#e8b030', 'shirt': '#c9a6ff', **kw.pop('look', {})}, **kw)
NOTE = lambda at, text, pos=None, on=None, **kw: FX('bubble', at, text='♪ ' + text + ' ♪', size=30, **({'pos': pos} if pos else {'on': on}), **kw)
SCHOOL = lambda **o: {'wall': '#bfe0ff', 'furniture': ['lockers', 'clock', 'banner'], 'bannerText': o.pop('banner', 'GO BLOCKHAVEN!'), **o}
DANCE = lambda **o: {'banner': 'WINTER DANCE', 'seats': False, 'bg': '#1a1040', **o}
DOOR = lambda x=0, z=-5.75: P('door', x, 2.2, z, scale=1.15)

# ---------------- HOOK ----------------
st.sc('room', "In this town, everyone has a theme song. It plays every time you walk into a room. And mine is... a sad *trombone.*",
      owen(0, 1, 'walk', 'worried', ry=0, to=(0, 2.2)), DOOR(), A('kid', -2.6, -0.6, 'laugh', 'laughcry', ry=0.6, look={'shirt': '#ff5fa2'}), A('kid', 2.6, -0.8, 'laugh', 'laughcry', ry=-0.6),
      o=SCHOOL(), sfx=[[5.0, 'sad', 1]], fx=[NOTE(5.0, 'wah wah wah waaah', on='owen'), FX('zoom', 4.9, 0.6)],
      cam=cam((0, 4.4, 11), (0, 3.6, 0.6), to=(0, 4.2, 10), fov=48), autoShots=False)
st.sc('room', "Brayden walks in and gets an epic movie *trailer.* The principal gets the *shark* music.",
      bray(-1.2, 0.6, 'wave', 'smug', ry=0.3), A('teacher', 1.6, 0.2, 'walk', 'angry', ry=-0.3, to=(1.4, 1.4), look={'hair': '#555566', 'tag': 'PRINCIPAL'}),
      o=SCHOOL(), sfx=[[0.4, 'fanfare', .9], [3.4, 'jaws', 1]], fx=[NOTE(0.5, 'EPIC TRAILER', on='bray', dur=1.4), NOTE(3.4, 'dun dun... dun dun', on='teacher'), FX('sparkle', 0.4, on='bray', r=130)],
      shots=[{'at': 0, 'cam': cam((-1.2, 4.6, 10), (-1.2, 4, 0.6), to=(-1.2, 4.4, 9))}, {'at': .5, 'cam': cam((1.4, 4.6, 10), (1.4, 4, 1), to=(1.4, 4.4, 9))}])
st.sc('room', "The lunch lady gets elevator music. Even my dog has a song. It's a *kazoo.*",
      A('mom', -1.2, 0.4, 'hold', 'neutral', ry=0.3, look={'shirt': '#ffffff', 'hat': 'top', 'hatColor': '#ffffff'}, hold={'type': 'soup', 'off': [0, -2.1, .5]}), P('dog', 1.6, 0, 1, rot=[0, -1.57, 0], color='#c8975a', s=1.1, tongue=True),
      o={'wall': '#f0e0b0', 'furniture': ['counter', 'clock', 'frames'], 'cakes': False}, sfx=[[0.4, 'elevator', 1], [3.0, 'pop', .6]],
      fx=[NOTE(0.4, 'smooth jazz', on='mom'), NOTE(3.0, 'bzzzz bzz', pos=[1.6, 3.6, 1])],
      cam=cam((0.2, 4.2, 10), (0.2, 3.2, 0.6), to=(0.2, 4, 9), fov=48), autoShots=False)

# ---------------- WHO I AM + FLAW ----------------
st.sc('street', "I'm Owen. And I've found a way to never trigger my song. I just never walk in. I climb through *windows.*",
      owen(4.6, -4.4, 'point', 'smug', y=1.2, ry=-1.0, keep=True), P('crate', 4.6, 0.6, -4.4, w=1.6, h=1.2, d=1.2), P('box', 3.4, 3.2, -5.79, w=1.4, h=1.4, d=.1, color='#9fd4ff'),
      o={'shops': False, 'time': 'afternoon'}, sfx=[[5.8, 'whoosh', .6]],
      cam=cam((6.4, 5.6, 4), (3.6, 4.6, -5), to=(6, 5.4, 3.2), fov=50), autoShots=False)
st.sc('room', "Gym class? Window. Birthday party? Window. My own *house?* Chimney. I've been doing this for *three* years.",
      owen(0, 1, 'sneak', 'worried'), P('box', 0, 7.6, -5.8, w=3.4, h=2.4, d=.1, color='#9fd4ff'),
      o={'wall': '#ffd9b8', 'furniture': ['sofa', 'lamp', 'frames', 'clock', 'rug', 'plant']}, hud={0: H("WINDOWS CLIMBED:", "{n}", frm=1, to=1095, delay=0.4, dur=5.6, bg='#ff7a1f')},
      sfx=[[5.6, 'crunch', .6]], cam=cam((0, 4.2, 10), (0, 3.4, 0.6), to=(0, 4, 9), fov=48), autoShots=False)

# ---------------- STAKES ----------------
st.sc('room', "Then Lily asked me to the Winter Dance. The dance has *one* door. No windows. Everyone walks in. One. At. A. *Time.*",
      lily(-1.2, 0.6, 'talk', 'love', ry=0.5), owen(1.4, 1, 'shock', 'love', ry=-0.5), P('sign', 2.8, 0, -2, lines=['WINTER DANCE', 'ONE DOOR', 'NO WINDOWS'], lift=2.6, w=2.6, h=2, bg='#1d1630', ink='#ffcd1f', border='#ff4f6d'),
      o=SCHOOL(banner='WINTER DANCE FRIDAY'), hud={0: None}, sfx=[[1.4, 'ding', .7], [8.6, 'boom', .8]], fx=[FX('hearts', 1.2, dur=2)],
      cam=cam((1.2, 4.4, 11), (1.2, 3.6, 0), to=(1.2, 4.2, 10), fov=50), autoShots=False)
st.sc('room', "Brayden laughed. <<am_puck|Can't wait to hear your entrance, Trombone Boy.>>",
      bray(-0.8, 0.6, 'laugh', 'evil', ry=0.4), owen(1.4, 1, 'sad', 'sad', ry=-0.5), o=SCHOOL(), sfx=[[3.6, 'sad', .5]],
      fx=[FX('bubble', 1.02, pos=[-0.8, 7.2, 0.6], text='TROMBONE BOY!', size=32)],
      cam=cam((0.3, 4.4, 10.4), (0.3, 3.8, 0.6), to=(0.3, 4.2, 9.4), fov=48), autoShots=False)

# ---------------- MENTOR ----------------
st.sc('street', "Grandpa's song is a banjo. *Off-key.* But every time, he walks in like he's a rock star. <<bm_george|Kid. It's not the song. It's how you walk in.>>",
      A('gus', 0, 1, 'walk', 'smug', ry=0, to=(0, 2.4)), owen(2.8, 1.2, 'idle', 'shock', ry=-0.6), o={'time': 'golden'},
      sfx=[[0.4, 'banjo', 1]], fx=[NOTE(0.5, 'twang twonk', pos=[0, 6.6, 1.6]), FX('sparkle', 0.2, on='gus', r=110)],
      cam=cam((0.6, 4.4, 11), (0.6, 3.6, 0.8), to=(0.6, 4.2, 10), fov=48), autoShots=False)

# ---------------- DANCE (CLIMAX) ----------------
st.sc('stage', "Dance night. Brayden walked in first. *Fireworks.* Confetti. A girl *fainted.*",
      bray(0, -3.6, 'wave', 'smug', y=1.2), o=DANCE(), crowd=CR(16, [-11, 11, 8.5, 12.5], 'cheer', layout='rows', ry=BACK, exprs=['star', 'love']),
      sfx=[[0.3, 'fanfare', 1], [1.6, 'cheer', .9]], fx=[FX('confetti', 0.3), FX('sparkle', 0.3, on='bray', r=160)],
      cam=scam((0, 11, 19), (0, 3, -4), to=(0, 9.6, 16.6), fov=44), autoShots=False)
st.sc('stage', "Then it was my turn. I looked at the window. It was painted *shut.* Brayden painted it. I could hear him *giggling.*",
      owen(-1.0, -3.6, 'idle', 'scared', y=1.2, ry=0.4), P('sign', 2.4, 0, -9.6, lines=['WINDOW', 'PAINTED SHUT'], lift=4, w=2.6, h=1.6, bg='#ff4f6d', ink='#ffffff', posts=False), bray(2.2, -4.4, 'laugh', 'evil', y=1.2, ry=-0.6),
      o=DANCE(), sfx=[[4.6, 'scratch', .6]], fx=[FX('vignette', 0)],
      cam=scam((0.6, 5, 8), (0.6, 4, -4.4), to=(0.6, 4.8, 7), fov=50), autoShots=False)
st.sc('stage', "So I did what Grandpa does. I walked in. Through the *front* *door.* Like a rock star.",
      owen(0, -3.4, 'walk', 'smug', y=1.2, ry=0, to=(0, 1.2, -2.6)), DOOR(0, -6.2), o=DANCE(), sfx=[[4.8, 'boom', .8]], fx=[FX('zoom', 4.6, 0.6)],
      cam=scam((0, 5.2, 10), (0, 4.4, -4.4), to=(0, 5, 8.6), fov=48), autoShots=False)
st.sc('stage', "*Wah.* *Wah.* *Wah.* *Waaah.* The whole gym went silent.",
      owen(0, -2.6, 'idle', 'smug', y=1.2), o=DANCE(), crowd=CR(16, [-11, 11, 8.5, 12.5], 'idle', layout='rows', ry=BACK, exprs=['shock']),
      sfx=[[0.2, 'sad', 1.1]], fx=[NOTE(0.2, 'wah wah wah waaah', on='owen')],
      cam=scam((0, 11, 19), (0, 3, -3), to=(0, 7, 12), fov=44), autoShots=False)
st.sc('stage', "And I didn't climb out. I *danced.* To my own sad trombone. The worst dance in Blockhaven history.",
      owen(0, -2.6, 'dance', 'joy', y=1.2), o=DANCE(), sfx=[[0.4, 'sad', .9], [3.0, 'sad', .9]], fx=[FX('sparkle', 1, on='owen', r=140)],
      cam=scam((0, 4.6, 6), (0, 4, -3), to=(0, 4.4, 5), fov=48), autoShots=False)
st.sc('stage', "Then the DJ did something. He *remixed* it. Sad trombone. With a *beat* *drop.*",
      A('dad', 3.6, -5.6, 'dance', 'star', y=1.2, ry=-0.4, look={'shirt': '#1d1630', 'hat': 'beanie', 'hatColor': '#ff4f6d', 'tag': 'DJ'}), P('speaker', 2.2, 1.2, -6, color='#ff4f6d'), P('speaker', 5, 1.2, -6, color='#5ff3ff'),
      owen(0, -2.6, 'dance', 'star', y=1.2), o=DANCE(), sfx=[[2.6, 'remix', 1.1]], fx=[FX('zoom', 2.5, 0.6), FX('confetti', 2.8)],
      cam=scam((1.6, 5, 9), (1.6, 4, -4.4), to=(1.6, 4.8, 8), fov=50), autoShots=False)
st.sc('stage', "And the whole gym went *wild.* Bro turned a fail sound into a *banger.*",
      owen(0, -2.6, 'dance', 'joy', y=1.2), o=DANCE(), crowd=CR(18, [-11, 11, 8.5, 12.5], 'dance', layout='rows', ry=BACK, exprs=['joy', 'star']),
      sfx=[[0.1, 'remix', .9], [1.0, 'cheer', .9], [3.4, 'boom', .7]], fx=[FX('confetti', 0)],
      cam=scam((0, 11, 19), (0, 3, -3), to=(0, 9, 15.4), fov=44), autoShots=False)

# ---------------- TWIST + BUTTON ----------------
st.sc('stage', "Then Lily walked in. And her song played. A sad trombone. *Exactly* like mine. She'd been climbing through windows *too.*",
      lily(-1.6, -2.8, 'walk', 'love', y=1.2, ry=0.2, to=(-1.6, 1.2, -2.4)), owen(1.4, -2.6, 'shock', 'love', y=1.2, ry=-0.5), o=DANCE(),
      sfx=[[1.8, 'sad', 1]], fx=[NOTE(1.8, 'wah wah waaah', pos=[-1.6, 7.4, -2.4]), FX('hearts', 5.6)],
      cam=scam((0, 4.8, 9), (0, 4, -3), to=(0, 4.6, 8), fov=48), autoShots=False)
st.sc('stage', "So we danced. A sad trombone *duet.* And Brayden? His fanfare glitched. Into a *sad* *trombone.* Brayden's face? *Priceless.*",
      lily(-0.6, -2.8, 'dance', 'joy', y=1.2), owen(1.0, -2.6, 'dance', 'joy', y=1.2), bray(2.8, -4.4, 'sad', 'cry', y=1.2, ry=-0.5), o=DANCE(),
      sfx=[[0.2, 'remix', .8], [5.0, 'sad', 1], [7.6, 'boom', .8]], fx=[NOTE(5.0, 'wah wah waaah', on='bray'), FX('hearts', 0.3)],
      cam=scam((1.2, 5, 9.4), (1.2, 4, -3.6), to=(1.2, 4.8, 8.4), fov=50), autoShots=False)

st.save()
