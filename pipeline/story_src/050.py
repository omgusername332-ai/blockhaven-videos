import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *
import sb as _sb
def cam(frm=None, look=None, to=None, k=1.3, **kw):
    f = lambda p: [look[i] + (p[i] - look[i]) * k for i in range(3)]
    return _sb.cam(f(frm), look, to=f(to) if to else None, **kw)
def scam(*a, **kw): return cam(*a, k=1.0, **kw)

# v5. Premise: every lie becomes a goblin that follows you forever. Max (47 goblins) lies to be liked (flaw).
# Rival Stella: zero goblins, suspiciously big backpack (setup). Flip: Max tells the truth at the debate, goblins pop.
# Twist: Stella's backpack bursts with 900 goblins. Button: "I'll never lie again" -> a new goblin.
st = Story('050', 'lie-goblins', 'Every Lie Becomes a Goblin', 'funny', 'Supernatural',
    "In This World Every LIE Becomes a Goblin… I Had 47 👺😂 #shorts",
    "In this world every lie you tell turns into a little goblin that follows you. Forever. I had 47. The class president had zero... and a suspiciously big backpack. 👺\n\nHow many goblins would YOU have?",
    "#shorts #blockhaven #goblin #goblinmode #funny #animation #animatedstory #storytime #meme",
    voice='am_echo*0.6+bm_fable*0.4', speed=1.24)

MAX = {'hairType': 'messy', 'hair': '#e8b030', 'shirt': '#22b8a8', 'stripe': '#ffffff', 'pants': '#3a2a20', 'hat': 'beanie', 'hatColor': '#e0483c', 'hatBand': '#ffffff'}
def mx(x, z, anim='talk', face='smug', **kw): return A('kid', x, z, anim, face, id='max', look={**MAX, **kw.pop('look', {})}, **kw)
STELLA = {'hairType': 'long', 'hair': '#24182e', 'shirt': '#ffffff', 'stripe': '#ff5fa2', 'pants': '#ff5fa2', 'tag': 'PRESIDENT'}
def stella(x, z, anim='idle', face='smile', bag=1.0, **kw):
    return A('mom', x, z, anim, face, id='stella', scale=0.86, look={**STELLA, **kw.pop('look', {})}, **kw)
def backpack(x, z, y=1.9, s=1.0, ry=0, **kw):  # huge bag on Stella's back: wider and taller than her, so it shows around her
    return P('box', x + 0.2, y * s + 1.6, z - 0.7, w=3.8 * s, h=5.6 * s, d=1.2 * s, color='#ff5fa2', rot=[0, ry, 0], **kw)
GOB = {'skin': '#7ac74f', 'shirt': '#6b4a2a', 'stripe': '#6b4a2a', 'sleeve': '#6b4a2a', 'pants': '#4a3a22', 'shoes': '#4a3a22', 'hairType': 'bald', 'hair': '#7ac74f'}
def gob(x, z, anim='sneak', face='evil', name=None, s=0.38, **kw):
    look = {**GOB, **({'tag': name} if name else {}), **kw.pop('look', {})}
    return A('npc', x, z, anim, face, scale=s, look=look, keep=True, **kw)
def GOBS(n, area, anim='sneak', **kw): return CR(n, area, anim, char='npc', scale=0.38, look=GOB, exprs=['evil', 'smug', 'laugh'], gap=0.9, clear=False, **kw)
def COUNT(n, **kw): return {0: H("MY GOBLINS:", str(n), bg='#3a8a2a', **kw)}
BED = lambda **o: {'furniture': ['bed', 'lamp', 'poster', 'rug', 'shelf'], 'blanket': '#22b8a8', **o}
SCHOOL = lambda **o: {'wall': '#ffe7a8', 'furniture': ['lockers', 'clock', 'banner'], 'bannerText': o.pop('banner', 'VOTE!'), **o}

# ---------------- HOOK ----------------
st.sc('street', "In this world, every lie you tell turns into a little *goblin.* And it follows you. Forever. I have forty-*seven.*",
      mx(0, 1.4, 'walk', 'smug', ry=0, to=(0, 2.6)), o={'shops': shops('ARCADE'), 'time': 'morning'}, hud=COUNT(47),
      crowd=GOBS(14, [-3.2, 3.2, -3.6, 0.2], 'sneak'), sfx=[[5.6, 'boom', .9]],
      cam=cam((0, 4.6, 12), (0, 2.8, 0), to=(0, 4.2, 10.4), fov=48), autoShots=False)
st.sc('room', "Say you're five minutes away while you're still in bed? *Goblin.*",
      mx(0, 0.4, 'sleep', 'smug', y=1.75, look={'hat': None}), gob(2.2, 1.6, 'cheer', 'laugh'),
      o=BED(bedX=0), sfx=[[3.0, 'pop', .8]], fx=[FX('bubble', 1.02, pos=[0, 3.6, -1.4], text="5 mins away!", size=32), FX('burst', 0.7, x=.75, y=.7)],
      cam=cam((0.8, 6, 9), (0.6, 2, -1.2), to=(0.8, 5.8, 8.2), fov=50), autoShots=False)
st.sc('room', "Tell your teacher the dog ate your homework? *Goblin.* Plus now the dog's mad at you.",
      mx(1.2, 1, 'talk', 'smug', ry=-0.5), A('teacher', -1.4, 0.4, 'idle', 'worried', ry=0.5), gob(0.2, 2.4, 'cheer', 'evil'),
      P('dog', 3.2, 0, 2, rot=[0, -2.4, 0], color='#8a6a4a', s=1), o=SCHOOL(banner='HOMEWORK DUE'), sfx=[[1.9, 'pop', .8], [4.0, 'boom', .6]],
      fx=[FX('bubble', 4.0, pos=[3.2, 3.4, 2], text='GRRR.', size=32)], cam=cam((0.8, 4.4, 11), (0.8, 3, 0.8), to=(0.8, 4.2, 10), fov=48), autoShots=False)
st.sc('street', "Say I'm fine when you're not fine? That one's the biggest goblin. And he never *talks.*",
      mx(-0.8, 0.6, 'idle', 'sad', ry=0.3), gob(0.9, 1.6, 'idle', 'blank', s=0.75, name='I\'M FINE'), o={'shops': shops('ARCADE'), 'time': 'dusk'},
      sfx=[[3.6, 'boom', .6]], cam=cam((0.3, 4.4, 11), (0.3, 3.2, 0.6), to=(0.3, 4.2, 10), fov=48, k=1.5), autoShots=False)

# ---------------- WHO I AM + FLAW ----------------
st.sc('street', "I'm Max. And my goblins have names. That's Gary. He's from when I said I could do a *backflip.* I can't.",
      mx(-1, 1, 'talk', 'happy', ry=0.4), gob(1.2, 1.4, 'wave', 'laugh', s=0.45, name='GARY'), o={'shops': shops('ARCADE'), 'time': 'afternoon'}, hud=COUNT(47),
      crowd=GOBS(8, [-4, 4, -3.4, -1.2], 'idle'), sfx=[[5.4, 'scratch', .6]],
      cam=cam((0, 4.2, 10.4), (0, 3, 0.6), to=(0, 4, 9.4), fov=48), autoShots=False)
st.sc('room', "I don't lie to be mean. I lie so people *like* me. And it works. Kind of. Until you count the *goblins.*",
      mx(0, 1, 'cheer', 'joy'), A('kid', -2.6, 0.2, 'laugh', 'laughcry', ry=0.6, look={'shirt': '#ff5fa2'}), A('kid', 2.6, 0, 'cheer', 'star', ry=-0.6, look={'shirt': '#3a8bff'}), gob(-1.2, 2.4, 'dance', 'laugh'), gob(1.3, 2.6, 'dance', 'evil'),
      o=SCHOOL(), crowd=GOBS(12, [-5, 5, -4.6, -2.4], 'dance'), sfx=[[5.2, 'sad', .45]], fx=[FX('zoom', 0.75, 0.6)],
      cam=cam((0, 4.6, 11), (0, 3.2, 0), to=(0, 4.4, 10), fov=50), autoShots=False)

# ---------------- RIVAL (setup: the backpack) ----------------
st.sc('room', "Then there's Stella. Class president. *Zero* goblins. Teachers love her. Her backpack is... *suspiciously* *large.*",
      stella(-0.4, 1.2, 'wave', 'smile', ry=0.35), backpack(-0.4, 1.2, s=0.86, ry=0.35), A('teacher', 2.4, -0.4, 'cheer', 'love', ry=-0.5), mx(2.2, 1.6, 'idle', 'worried', ry=-0.7), gob(2.9, 2.2, 'sneak', 'evil'),
      o=SCHOOL(banner='STELLA FOR PRESIDENT'), sfx=[[6.4, 'boom', .7]], fx=[FX('sparkle', 1.4, on='stella', r=140), FX('zoom', 6.2, 0.6)],
      extraHud=[H("STELLA'S GOBLINS:", "0", bg='#ff5fa2', pos='top2')],
      cam=cam((0.4, 4.4, 11), (0.4, 3.2, 0), to=(0.4, 4.2, 10), fov=50), autoShots=False)
st.sc('room', "And this year, I ran against her. For president. Debate on *Friday.*",
      P('sign', -0.9, 0, 0.6, lines=['ELECTION', 'MAX vs STELLA', 'FRIDAY'], lift=1.6, w=2.6, h=2.2, bg='#fff6dc', ink='#1d1630'), mx(1.6, 1.2, 'point', 'smug', ry=-0.5),
      o=SCHOOL(banner='VOTE!'), crowd=GOBS(6, [0, 5, -3.6, -1.6], 'cheer'), sfx=[[3.4, 'ding', .6]],
      cam=cam((0, 4, 10), (0, 3, 0.8), to=(0, 3.8, 9), fov=48), autoShots=False)

# ---------------- ESCALATION ----------------
st.sc('street', "So I campaigned. I promised free pizza Fridays. *Goblin.* A pool on the roof. *Goblin.* I said Stella was secretly a robot. Big *goblin.*",
      mx(0, 1, 'talk', 'evil'), P('sign', -1.5, 0, -0.4, lines=['FREE PIZZA', 'FRIDAYS!'], lift=1.8, w=2.4, h=1.4, bg='#ffcd1f'), gob(1.6, 2, 'cheer', 'laugh'), gob(-1.4, 2.6, 'dance', 'evil'), gob(2.6, 0, 'sneak', 'evil', s=0.6),
      o={'shops': shops('PIZZA'), 'time': 'afternoon'}, hud={0: H("MY GOBLINS:", "{n}", frm=47, to=50, delay=1.2, dur=6, bg='#3a8a2a')},
      sfx=[[2.2, 'pop', .7], [4.4, 'pop', .7], [7.4, 'boom', .7]], fx=[FX('bubble', 4.4, pos=[1.6, 3.4, 2], text='ROOF POOL!', size=30), FX('bubble', 7.4, pos=[2.6, 4, 0], text='STELLA = ROBOT', size=30)],
      cam=cam((0, 4.4, 11), (0, 3, 0.6), to=(0, 4.2, 10), fov=50), autoShots=False)
st.sc('room', "By Thursday, I couldn't fit through the door. Fifty goblins. Mom had to pass me dinner over a goblin *pile.*",
      mx(0, 0, 'sad', 'worried', ry=0.2), A('mom', 2.8, 1.4, 'hold', 'worried', ry=-0.7, hold={'type': 'sandwich', 'scale': .5, 'off': [0, -2.1, .5]}),
      o=BED(), crowd=GOBS(18, [-4, 4, -1, 3], 'sneak'), hud=COUNT(50), sfx=[[5.2, 'sad', .5]],
      cam=cam((0.4, 6, 12), (0.4, 2.6, 0), to=(0.4, 5.6, 11), fov=52), autoShots=False)

# ---------------- MENTOR ----------------
st.sc('room', "My little sister June looked at me. <<af_sky|Just say the true thing. Even if it's boring.>> She has zero goblins. She's *six.*",
      A('pia', -1.2, 1.2, 'talk', 'neutral', scale=0.7, ry=0.5, look={'hairType': 'buns', 'shirt': '#ffcd1f'}), mx(1.4, 0.8, 'sit', 'sad', ry=-0.5),
      o=BED(time='dusk'), crowd=GOBS(6, [-5, 5, -4.6, -3], 'idle'), fx=[FX('sparkle', 0.8, pos=[-1.2, 2.6, 1.2], r=90)],
      cam=cam((0, 3.8, 9.6), (0, 2.6, 0.8), to=(0, 3.6, 8.6), fov=46), autoShots=False)

# ---------------- DEBATE (FLIP) ----------------
st.sc('stage', "Debate night. Stella went first. Perfect answers. Perfect hair. Not one goblin.",
      stella(-2.2, -3.2, 'talk', 'smile', y=1.2), backpack(-2.2, -3.2, y=1.2 + 1.9, s=0.86), mx(2.4, -4.4, 'idle', 'worried', y=1.2, ry=-0.4),
      o={'banner': 'CLASS DEBATE', 'seats': False}, crowd=CR(16, [-11, 11, 8.5, 12.5], 'idle', layout='rows', ry=BACK, exprs=['joy']),
      sfx=[[4.8, 'ding', .5]], cam=scam((0, 11, 19), (0, 3, -4), to=(0, 9.6, 16.6), fov=44), autoShots=False)
st.sc('stage', "Then it was my turn. Fifty goblins behind me. I opened my mouth to promise free pizza. And instead I said... the *true* thing.",
      mx(0, -3.6, 'idle', 'worried', y=1.2), crowd=GOBS(20, [-3.5, 3.5, -7.5, -4.8], 'sneak', y=1.2), o={'banner': 'CLASS DEBATE', 'seats': False},
      sfx=[[7.4, 'boom', .8]], fx=[FX('vignette', 0)], cam=scam((0, 6.4, 7), (0, 3, -4), to=(0, 6, 5.8), fov=50), autoShots=False)
st.sc('stage', "I can't do a backflip. *Pop.* There's no pool. *Pop.* Stella's not a robot. *Pop.* And I'm not fine. I lied because I thought nobody would like the *real* me.",
      mx(0, -3.6, 'talk', 'cry', y=1.2), gob(1.6, -3, 'wave', 'shock', y=1.2, s=0.45, name='GARY', show=[0, .18]), gob(-1.6, -3, 'idle', 'blank', y=1.2, s=0.75, name="I'M FINE", show=[0, .72]), crowd=GOBS(12, [-6, 6, -9, -5.2], 'shock', y=1.2),
      o={'banner': 'CLASS DEBATE', 'seats': False}, hud={0: H("MY GOBLINS:", "{n}", frm=50, to=0, delay=0.8, dur=9, bg='#3a8a2a')},
      sfx=[[1.4, 'pop', .9], [3.0, 'pop', .9], [4.6, 'pop', .9], [7.0, 'pop', .9], [7.3, 'pop', .9], [7.6, 'pop', .9]],
      fx=[FX('burst', 1.4, x=.8, y=.78), FX('confetti', 3.0, dur=2), FX('confetti', 7.0)],
      cam=scam((0, 4.8, 8.6), (0, 3.6, -4), to=(0, 4.6, 7.4), fov=50), autoShots=False)
st.sc('stage', "Every goblin popped. Into *confetti.* And the gym was quiet. Then someone started clapping. Then *everyone.*",
      mx(0, -3.6, 'idle', 'shock', y=1.2, at=[[3.4, 'cheer', 'joy']]), o={'banner': 'CLASS DEBATE', 'seats': False}, hud=COUNT(0),
      crowd=CR(16, [-11, 11, 8.5, 12.5], 'idle', layout='rows', ry=BACK, exprs=['joy'], anims=['idle', 'cheer', 'cheer']),
      sfx=[[3.2, 'cheer', .9]], fx=[FX('confetti', 0)], cam=scam((0, 11, 19), (0, 3, -4), to=(0, 6, 13), fov=44), autoShots=False)

# ---------------- TWIST ----------------
st.sc('stage', "Stella stood up. <<af_nicole|Well, I have never told a single lie.>> And her backpack... *unzipped.*",
      stella(-0.6, -3.2, 'talk', 'smug', y=1.2), backpack(-0.6, -3.2, y=1.2 + 1.9, s=0.86, show=[0, .8]), P('box', -0.4, 2.2, -4.2, w=2.4, h=.6, d=1.6, color='#ff5fa2', show=[.8, 1.01], rot=[0.6, 0, 0]),
      mx(2.8, -4, 'idle', 'worried', y=1.2, ry=-0.5), o={'banner': 'CLASS DEBATE', 'seats': False}, sfx=[[7.0, 'scratch', 1]], fx=[FX('zoom', 6.8, 0.6)],
      cam=scam((0.6, 4.6, 7.4), (0.6, 3.6, -4), to=(0.6, 4.4, 6.4), fov=50), autoShots=False)
st.sc('stage', "Nine *hundred* goblins. She'd been stuffing them in there since *first* *grade.*",
      stella(-0.6, -4.2, 'scared', 'shock', y=1.2), crowd=GOBS(30, [-8, 8, -8, -2.4], 'run', y=1.2), o={'banner': 'CLASS DEBATE', 'seats': False}, shake=1.0,
      extraHud=[H("STELLA'S GOBLINS:", "{n}", frm=0, to=900, delay=0.2, dur=2.6, bg='#ff5fa2', pos='top2')], sfx=[[0.2, 'boom', 1], [0.8, 'gasp', 1]],
      cam=scam((0, 7, 12), (0, 3, -4), to=(0, 6.4, 10.6), fov=50), autoShots=False)
st.sc('stage', "Stella's face? *Priceless.* She went full goblin *mode.* I won by four hundred votes.",
      stella(-1.0, -4.2, 'shock', 'cry', y=1.2, look={'skin': '#7ac74f'}), mx(1.6, -4, 'cheer', 'joy', y=1.2), P('trophy', 3.0, 1.2, -4.4),
      crowd=GOBS(12, [-3.5, 0.5, -7, -3], 'dance', y=1.2), o={'banner': 'NEW PRESIDENT: MAX', 'seats': False}, sfx=[[2.0, 'boom', .8], [3.4, 'bong', .7], [3.8, 'cheer', .8]],
      fx=[FX('confetti', 3.4)], cam=scam((0, 5, 9.6), (0, 3.4, -4), to=(0, 4.8, 8.6), fov=50), autoShots=False)

# ---------------- BUTTON ----------------
st.sc('street', "And I made one promise. I said, I will *never* lie again. And then... *Gary* came back.",
      mx(-0.8, 1, 'talk', 'happy', ry=0.3, at=[[4.4, 'shock', 'shock']]), gob(1.4, 1.6, 'wave', 'evil', s=0.45, name='GARY', show=[.6, 1.01]),
      o={'shops': shops('ARCADE'), 'time': 'sunset'}, hud={0: H("MY GOBLINS:", "{n}", frm=0, to=1, delay=4.4, dur=0.2, bg='#3a8a2a')}, sfx=[[4.4, 'pop', .9], [4.8, 'boom', .8]], fx=[FX('zoom', 4.3, 0.6)],
      cam=cam((0.3, 4.2, 10), (0.3, 3, 0.8), to=(0.3, 4, 9), fov=48), autoShots=False)

st.save()
