import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *
import sb as _sb
def cam(frm=None, look=None, to=None, k=1.3, **kw):
    f = lambda p: [look[i] + (p[i] - look[i]) * k for i in range(3)]
    return _sb.cam(f(frm), look, to=f(to) if to else None, **kw)

# v5 heartwarming. Premise: every house has a porch light that glows as bright as the people inside are loved.
# Mr. Hollis's light is 2%: kids call it the haunted house. Nina believes rumors (flaw: judges before knowing).
# She is dared to knock, gets to know him; twist: he secretly shoveled every driveway for 40 years. Festival night the whole town comes; his light blinds the street.
st = Story('054', 'porch-light', 'The Darkest House on the Street', 'warm', 'Heartwarming',
    "In This Town Your Porch Light Shows How LOVED You Are… His Was at 2% 🥹💡 #shorts",
    "In Blockhaven, every porch light glows as bright as the people inside are loved. Mr. Hollis's light was at 2%. Everybody said his house was haunted. Then I got dared to knock on his door... 💡\n\nTag someone who deserves a brighter light.",
    "#shorts #blockhaven #heartwarming #wholesome #kindness #animation #animatedstory #storytime",
    voice='am_echo*0.6+bm_fable*0.4', speed=1.2)

NINA = {'hairType': 'buns', 'hair': '#1f1a1a', 'shirt': '#ff7a1f', 'stripe': '#ffffff', 'pants': '#2f3a5a', 'scarf': '#3ecf6e'}
def nina(x, z, anim='idle', face='worried', **kw): return A('kid', x, z, anim, face, id='nina', look={**NINA, **kw.pop('look', {})}, **kw)
def hollis(x, z, anim='idle', face='sad', **kw): return A('gus', x, z, anim, face, id='hollis', look={'shirt': '#5a6a8a', 'hat': 'beanie', 'hatColor': '#8a3a3a', **kw.pop('look', {})}, **kw)
KAY = {'hairType': 'long', 'hair': '#f0c040', 'shirt': '#ff5fa2', 'stripe': '#ffffff', 'pants': '#ffffff'}
def kay(x, z, anim='idle', face='smug', **kw): return A('mom', x, z, anim, face, id='kay', scale=0.9, look={**KAY, **kw.pop('look', {})}, **kw)
def LIGHT(x, z, r=0.5, i=12, c='#ffd890', y=4.2):
    dim = r < 0.2
    return P('lantern', x, y, z, color=('#4a4438' if dim else '#ffe066'), light=not dim, scale=max(2.2, r * 5))
METER = lambda v, **kw: {0: H("MR. HOLLIS'S LIGHT:", v, bg='#c08a20', **kw)}
NIGHTST = lambda **o: {'time': 'night', 'theme': 'snow', 'shops': False, 'ambient': False, **o}

# ---------------- HOOK ----------------
st.sc('street', "In this town, every porch light glows as bright as the people inside are *loved.* And one house on my street... is almost *dark.*",
      LIGHT(-10.6, -5.2, 1.0, 40, y=3.4), LIGHT(1.4, -5.2, 0.12, 1.5, '#8a7a5a', y=3.4), LIGHT(13.4, -5.2, 0.9, 36, y=3.4), nina(-1.2, 3, 'idle', 'worried', ry=0.4),
      o=NIGHTST(), hud=METER('2%'), fx=[FX('snow', 0)], sfx=[[7.0, 'boom', .6]],
      cam=_sb.cam((11, 5, 13), (12, 4.2, -5), to=(0.4, 5, 13), lookTo=(0, 4.2, -5), fov=50), autoShots=False)
st.sc('street', "The bakery? *Blinding.* Grandma Rose? You need *goggles* just to say hi.",
      LIGHT(1.0, -5.2, 1.2, 60, y=3.8), A('mom', 0, 0.6, 'wave', 'joy', look={'shirt': '#ffffff', 'hat': 'top', 'hatColor': '#ffffff'}), A('kid', 2.2, 1.2, 'idle', 'smug', ry=-0.4, look={'goggles': True, 'shirt': '#3ecf6e'}),
      o={'time': 'night', 'theme': 'snow', 'shops': shops('BAKERY')}, fx=[FX('snow', 0), FX('sparkle', 0.2, pos=[0, 5, -5.2], r=160)], sfx=[[0.4, 'ding', .6]],
      cam=cam((0.6, 4.6, 11), (0.6, 4, 0), to=(0.6, 4.4, 10), fov=50), autoShots=False)

# ---------------- WHO I AM + FLAW ----------------
st.sc('room', "I'm Nina. And I believed *everything* people said about Mr. Hollis. That he eats *gravel.* That he hasn't smiled since nineteen *eighty.*",
      nina(0.4, 1, 'talk', 'worried'), A('kid', -2.2, 0.2, 'talk', 'evil', ry=0.6, look={'shirt': '#7a4cff'}), A('kid', 2.8, -0.2, 'scared', 'scared', ry=-0.6, look={'shirt': '#3a8bff'}),
      o={'wall': '#bfe0ff', 'furniture': ['lockers', 'clock', 'banner'], 'bannerText': 'WINTER LIGHTS FESTIVAL'}, sfx=[[5.4, 'gasp', .6]],
      fx=[FX('bubble', 2.6, pos=[-2.2, 7, 0.2], text='He eats GRAVEL.', size=30)],
      cam=cam((0.3, 4.4, 11), (0.3, 3.6, 0.4), to=(0.3, 4.2, 10), fov=50), autoShots=False)
st.sc('room', "And then there's Kayleigh. Her porch light is so bright, planes *land* on it. She has two million followers. She says Hollis is *creepy.*",
      kay(-0.6, 0.6, 'hold', 'smug', ry=0.3, hold={'type': 'phone', 'off': [0, -2.1, .4]}), nina(2.0, 1.2, 'idle', 'worried', ry=-0.5),
      o={'wall': '#bfe0ff', 'furniture': ['lockers', 'clock', 'banner'], 'bannerText': 'WINTER LIGHTS FESTIVAL'}, cards=[CARD('KAYLEIGH', 0.2, sub='LIGHT: 100%', dur=1.6, color='#ff5fa2', y=.2)],
      fx=[FX('sparkle', 0.3, on='kay', r=150)], sfx=[[2.6, 'fanfare', .6]],
      cam=cam((0.6, 4.4, 10.4), (0.6, 3.6, 0.6), to=(0.6, 4.2, 9.4), fov=50), autoShots=False)

# ---------------- THE DARE ----------------
st.sc('street', "Kayleigh dared me. <<af_nicole|Knock on the haunted house. Or you're *cringe* forever.>> So I knocked.",
      kay(-1.6, 0.8, 'point', 'evil', ry=0.9), nina(0.6, -3.4, 'sneak', 'scared', ry=1.2, keep=True), LIGHT(0, -5.6, 0.12, 1.5, '#8a7a5a'), P('door', 0, 2.2, -5.9),
      o=NIGHTST(), fx=[FX('snow', 0)], sfx=[[5.6, 'crunch', .9], [6.0, 'crunch', .9], [6.4, 'crunch', .9]],
      cam=cam((3.4, 4.8, 6), (-0.2, 3.8, -3), to=(3.0, 4.6, 5.2), fov=52, k=1.0), autoShots=False)
st.sc('street', "The door creaked open. Mr. Hollis looked at me. And said, <<bm_lewis|Are you... selling cookies?>> I panicked. I said *yes.*",
      hollis(0, -4.2, 'idle', 'shock'), nina(2.2, -1.2, 'idle', 'shock', ry=-2.2), P('door', -1.3, 2.2, -5.4, rot=[0, 1.2, 0]), LIGHT(1.2, -5.6, 0.12, 1.5, '#8a7a5a'),
      o=NIGHTST(), fx=[FX('snow', 0)], sfx=[[7.8, 'boom', .6]],
      cam=cam((-1.2, 4.6, 4.6), (0.2, 4, -4.2), to=(-1, 4.4, 3.8), fov=50, k=1.0), autoShots=False)
st.sc('room', "I didn't have cookies. So he made *us* some. He was terrible at it. We ate them *anyway.* His light went up. To *five* percent.",
      hollis(-1, 0.6, 'hold', 'smile', ry=0.4, hold={'type': 'cake', 'scale': .45, 'off': [0, -2.1, .5]}), nina(1.4, 1, 'laugh', 'laughcry', ry=-0.5), P('candle', 0, 0, 2),
      o={'night': True, 'wall': '#c8a888', 'furniture': ['sofa', 'lamp', 'frames', 'clock', 'rug'], 'sofa': '#6a4a3a'}, hud={0: H("MR. HOLLIS'S LIGHT:", "{n}%", frm=2, to=5, delay=7.6, dur=1, bg='#c08a20')},
      sfx=[[4.4, 'crunch', .5], [8.2, 'ding', .6]], cam=cam((0.2, 4.4, 10), (0.2, 3.6, 0.6), to=(0.2, 4.2, 9), fov=48), autoShots=False)

# ---------------- DEVELOPMENT ----------------
st.sc('room', "So I came back. Every day. He taught me chess. He *cheats* at chess. He showed me photos. Of a wife. Of a dog. Of a *quiet* house.",
      hollis(-1, 0.6, 'sit', 'smile', ry=0.5), nina(1.2, 0.6, 'sit', 'happy', ry=-0.5), P('table', 0, 0, 0.8), P('photo', 0, 5.4, -5.86, scale=1.3), P('sign', 0, 0, 1.6, lines=['CHESS', 'HOLLIS 47', 'NINA 0'], lift=1.6, w=1.4, h=1.1, posts=False),
      o={'wall': '#c8a888', 'furniture': ['lamp', 'frames', 'clock', 'rug', 'plant']}, hud={0: H("MR. HOLLIS'S LIGHT:", "{n}%", frm=5, to=14, delay=1, dur=6, bg='#c08a20'), 1: H("DAY", "{n}", frm=1, to=12, delay=1, dur=6, bg='#7a4cff', pos='top2')},
      sfx=[[3.0, 'pop', .5], [8.6, 'sad', .3]], cam=cam((0, 4.6, 10.4), (0, 3.6, 0), to=(0, 4.4, 9.4), fov=50), autoShots=False)
st.sc('room', "Then I found a box in his garage. Forty years of notebooks. Every page, an address. And one word. *Shoveled.*",
      nina(-0.6, 1, 'hold', 'shock', hold={'type': 'sign', 'lines': ['12 MAPLE ST', 'SHOVELED', '1986'], 'w': 1.6, 'h': 1.3, 'lift': 0, 'posts': False, 'bg': '#fff6dc', 'off': [0.2, -2.3, .9]}),
      P('crate', -2.2, 0.5, 0.8, w=1.6, h=1, d=1.2), P('book', -2.2, 1.15, 0.8, scale=1.4), o={'night': True, 'wall': '#8a8a9a', 'furniture': ['shelf']}, hud={1: None},
      sfx=[[8.4, 'boom', .7]], fx=[FX('zoom', 8.3, 0.6), FX('vignette', 0)], cam=cam((0, 4.2, 9), (0, 3.6, 1), to=(0, 4, 8), fov=46), autoShots=False)
st.sc('street', "Every snowy morning for forty years, someone shoveled the whole street before anyone woke up. Nobody knew who. It was *him.* He didn't eat gravel. He *shoveled* it.",
      hollis(0.6, 1, 'carry', 'smile', y=0, hold={'type': 'box', 'w': .25, 'h': 2.6, 'd': .25, 'color': '#6b4a2a', 'off': [0, -2.4, .9]}), P('snowman', -2.6, 0, -0.6),
      o={'time': 'morning', 'theme': 'snow', 'shops': False}, fx=[FX('snow', 0), FX('sparkle', 7.4, on='hollis', r=130)], sfx=[[7.6, 'bong', .5], [10.4, 'boom', .7]],
      cam=cam((0.2, 4.2, 10), (0.2, 3.4, 0.6), to=(0.2, 4, 9), fov=48), autoShots=False)

# ---------------- CLIMAX ----------------
st.sc('room', "So I did the one thing Kayleigh does best. I *posted.* One photo. One notebook. Forty years. The caption: he never told anyone.",
      nina(0, 1, 'hold', 'happy', hold={'type': 'phone', 'off': [0, -2.1, .4]}), P('sign', 2.0, 0, 2.2, lines=['NEW POST', 'HE NEVER', 'TOLD ANYONE.'], lift=3, w=1.5, h=1.9, posts=False, bg='#1d1630', ink='#7fffb0', border='#555566'),
      o={'night': True, 'furniture': ['bed', 'lamp', 'poster', 'rug'], 'blanket': '#ff7a1f'}, sfx=[[2.6, 'pop', .7], [8.4, 'ding', .7]],
      hud={1: H("LIKES:", "{n}", frm=0, to=48000, delay=6, dur=3, bg='#ff5fa2', pos='top2')}, cam=cam((0.4, 4.2, 9.6), (0.4, 3.6, 1), to=(0.4, 4, 8.6), fov=48), autoShots=False)
st.sc('street', "Festival night, the whole street showed up at his door. Every house he'd ever shoveled. Hundreds of people. *Knocking.*",
      hollis(0, -4.2, 'shock', 'shock'), P('door', -1.3, 2.2, -5.4, rot=[0, 1.2, 0]), LIGHT(1.4, -5.6, 0.3, 6), nina(2.2, -1.6, 'cheer', 'joy', ry=-2.4),
      o=NIGHTST(), crowds=[CR(8, [-8, -2.2, -1.5, 3], 'wave', ry=2.6, exprs=['joy', 'love']), CR(8, [2.6, 8, -1.5, 3], 'wave', ry=-2.6, exprs=['joy', 'love'], seed=3)], hud={0: H("MR. HOLLIS'S LIGHT:", "{n}%", frm=14, to=60, delay=2, dur=5, bg='#c08a20'), 1: None},
      fx=[FX('snow', 0)], sfx=[[1.0, 'cheer', .7]], cam=cam((0, 11, 16), (0, 4, -4.4), to=(0, 10, 14.6), fov=50, k=1.0), autoShots=False)
st.sc('street', "And his porch light went up. And *up.* Until it was the brightest light on the street. Planes could land on *it* now.",
      hollis(-0.6, -3.2, 'cheer', 'cry'), LIGHT(1.4, -5.6, 1.6, 120, y=6.2), nina(1.6, -1.6, 'hug', 'cry', ry=-1.4), o=NIGHTST(),
      hud={0: H("MR. HOLLIS'S LIGHT:", "{n}%", frm=60, to=100, delay=0.4, dur=3, bg='#c08a20')}, sfx=[[3.2, 'bong', .8], [3.6, 'cheer', .8]],
      fx=[FX('snow', 0), FX('sparkle', 1.2, pos=[1.4, 6.2, -5.6], r=170)],
      cam=cam((2.4, 5.6, 6.5), (0.6, 5.2, -4.6), to=(2.0, 5.4, 5.8), fov=52, k=1.0), autoShots=False)

# ---------------- TWIST + BUTTON ----------------
st.sc('street', "And Kayleigh's light? It *flickered.* Turns out two million followers... were *bots.* Kayleigh's light? Four-oh-four. Not found.",
      kay(0, 1, 'facepalm', 'cry', aura='2M BOTS', hold={'type': 'phone', 'off': [0, -2.1, .4]}), LIGHT(1.4, -1.5, 0.15, y=5.4), o=NIGHTST(),
      fx=[FX('glitch', 1.6, 0.8), FX('snow', 0)], sfx=[[1.6, 'scratch', .8], [7.6, 'sad', .6]],
      cam=cam((0.4, 4.4, 10), (0.4, 3.6, 0.4), to=(0.4, 4.2, 9), fov=48), autoShots=False)
st.sc('street', "Now every snowy morning, the street is already shoveled. By *two* people. He still cheats at chess. Bro was the main character the *whole* time.",
      hollis(-1, 1, 'carry', 'joy', hold={'type': 'box', 'w': .25, 'h': 2.6, 'd': .25, 'color': '#6b4a2a', 'off': [0, -2.4, .9]}),
      nina(1.4, 1.2, 'carry', 'joy', ry=-0.4, hold={'type': 'box', 'w': .25, 'h': 2.2, 'd': .25, 'color': '#3a8bff', 'off': [0, -2.3, .8]}), LIGHT(0, -5.6, 1.4, 90, y=4.6),
      o={'time': 'morning', 'theme': 'snow', 'shops': False}, hud=METER('100%'), fx=[FX('snow', 0), FX('hearts', 8.0)], sfx=[[9.4, 'ding', .7]],
      cam=cam((0.2, 4.4, 10.4), (0.2, 3.6, 0.6), to=(0.2, 4.2, 9.4), fov=50), autoShots=False)

st.save()
