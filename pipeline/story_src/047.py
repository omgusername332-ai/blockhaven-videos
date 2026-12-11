import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *
import sb as _sb
def cam(frm, look, to=None, k=1.35, **kw):
    # portrait frames are narrow: pull manual cameras back from the look point
    f = lambda p: [look[i] + (p[i] - look[i]) * k for i in range(3)]
    return _sb.cam(f(frm), look, to=f(to) if to else None, **kw)

# v5 style (owner refs 2026-12-11): "In this town, X" hook + rapid rule montage, named rival, flaw -> payoff,
# meme lines, character voice lines (<<voice|...>>), meme SFX, running visual gag = aura score over every head.
st = Story('047', 'aura-town', 'Minus 49,999 Aura', 'funny', 'Supernatural',
    "In This Town Everyone Has an AURA Score… Mine Was -47,000 💀✨ #shorts",
    "In Blockhaven, a number floats over your head. Do something cool: plus aura. Do something cringe: minus aura. Hit minus fifty thousand and you become an NPC. Forever. I was at minus forty-seven thousand... 💀\n\nWhat would YOUR aura be?",
    "#shorts #blockhaven #aura #funny #meme #npc #animation #animatedstory #storytime",
    voice='am_echo*0.6+bm_fable*0.4', speed=1.24)

ME = {'hairType': 'messy', 'hair': '#2a1a14', 'shirt': '#ff7a1f', 'stripe': '#ffcd1f', 'pants': '#2f3a5a', 'hat': 'beanie', 'hatColor': '#3ecf6e', 'hatBand': '#ffffff'}
def me(x, z, anim='idle', face='worried', aura=-47000, **kw): return A('kid', x, z, anim, face, id='me', aura=aura, look={**ME, **kw.pop('look', {})}, **kw)
CHAD = {'hairType': 'spiky', 'hair': '#f0c040', 'shirt': '#ffffff', 'stripe': '#ffffff', 'pants': '#1d1630', 'shoes': '#ffffff'}
def chad(x, z, anim='idle', face='smug', aura=1000000, **kw): return A('bully', x, z, anim, face, id='chad', aura=aura, look={**CHAD, **kw.pop('look', {})}, **kw)
def pia(x, z, anim='idle', face='neutral', aura=0, **kw): return A('pia', x, z, anim, face, id='pia', aura=aura, **kw)
NPC = {'shirt': '#9aa0b4', 'stripe': '#9aa0b4', 'pants': '#6a7088', 'hair': '#6a7088', 'skin': '#d8d8e0'}
def npc(x, z, anim='walk', face='blank', **kw): return A('npc', x, z, anim, face, aura='NPC', look={**NPC, **kw.pop('look', {})}, keep=True, **kw)
def AURA(v, **kw): return {0: H("MY AURA:", v, bg='#e0283a' if str(v).startswith('-') else '#1d9a5a', **kw)}
TOWN = lambda **o: {'shops': shops('CAFE'), **o}
SCHOOL = lambda **o: {'wall': '#bfe0ff', 'furniture': ['lockers', 'clock', 'banner'], 'bannerText': o.pop('banner', 'AURA WEEK!'), **o}
FAIR = lambda **o: {'theme': 'festival', 'time': 'golden', 'ambient': False, **o}

# ---------------- HOOK: the world rule, stated as fact in the first seconds ----------------
st.sc('street', "In this town, everyone has an *aura* score floating over their head. Mine is minus forty-seven *thousand.*",
      me(0, 1, 'idle', 'worried', at=[[2.4, 'facepalm', 'worried']]), A('mom', -3.2, 0.2, 'walk', 'smile', aura=12400, ry=RIGHT, to=(-1.6, 0.2)), A('dad', 3.4, -0.4, 'idle', 'happy', aura=8800, ry=-0.4),
      o=TOWN(time='morning'), cam=cam((0.6, 5.2, 15), (0, 4.6, 0), to=(0.3, 5.4, 9.5), fov=44), autoShots=False, sfx=[[2.9, 'boom', .8]],
      fx=[FX('zoom', 2.8, 0.6)])
st.sc('street', "Carry someone's groceries? Plus five hundred. Trip over *nothing?* Minus two thousand.",
      A('gus', -1.6, 0.4, 'carry', 'joy', aura=500, auraTo=1000, auraAt=[.05, .3], hold={'type': 'crate', 'w': 1.4, 'h': 1, 'd': 1, 'off': [0, -2, 1]}, ry=RIGHT, to=(0, 0.4)), A('kid', -3.6, -1.6, 'cheer', 'smile', aura=300, ry=0.8, look={'shirt': '#3a8bff'}),
      A('npc', 2.6, -1.2, 'walk', 'smile', aura=1200, auraTo=-800, auraAt=[.6, .8], ry=-0.3, look={'shirt': '#7a4cff'}, at=[[2.4, 'sleep', 'dizzy']]),
      o=TOWN(), shots=[{'at': 0, 'cam': cam((-0.6, 5.2, 12), (-0.6, 4, 0), to=(-0.2, 5.2, 11))}, {'at': .52, 'cam': cam((3.6, 4.6, 10), (2.6, 2.4, -1.2), to=(3.4, 4.6, 9.2), fov=46)}],
      sfx=[[0.6, 'ding', .7], [2.6, 'crunch', .8]])
st.sc('room', "Say you too when the waiter says enjoy your meal? *Minus* *five* *thousand.* Wave back at someone who wasn't waving at you? Ten thousand. Gone.",
      A('kid', -1.4, 0.4, 'wave', 'smile', aura=2000, auraTo=-8000, auraAt=[.55, .85], ry=0.5, look={'shirt': '#22b8a8'}, at=[[2.6, 'idle', 'worried'], [3.8, 'wave', 'happy'], [5.2, 'facepalm', 'sad']]),
      A('teacher', 2, -0.6, 'hold', 'neutral', aura=3000, ry=-0.5, hold={'type': 'cake', 'scale': .45, 'off': [0, -2.1, .5]}),
      o={'wall': '#f0e0b0', 'furniture': ['counter', 'clock', 'frames', 'plant'], 'counterZ': -4}, sfx=[[1.7, 'pop', .6], [4.8, 'sad', .55]],
      fx=[FX('bubble', 1.05, pos=[2, 7.4, -0.6], text='Enjoy your meal!', size=32), FX('bubble', 1.6, pos=[-1.4, 7.4, 0.4], text='You too!', size=32)])

# ---------------- WHO I AM + FLAW (tries way too hard) ----------------
st.sc('room', "I'm Nico. In second grade, I called my teacher *Mom.* In front of everyone. Minus ten thousand. It's been downhill ever since.",
      me(0.6, 1, 'talk', 'happy', aura=0, auraTo=-10000, auraAt=[.32, .5], look={'hat': None}, scale=0.8, at=[[2.4, 'shock', 'shock']]),
      A('teacher', -2.4, -1.2, 'idle', 'shock', aura=4000, ry=0.4),
      o={'wall': '#ffe7a8', 'furniture': ['board', 'clock'], 'boardText': '2nd GRADE'}, cards=[CARD('2ND GRADE', 0, dur=1.2, y=.14)],
      sfx=[[2.3, 'scratch', .7]], fx=[FX('bubble', 1.6, on='me', text='Thanks, Mom!', size=34), FX('tint', 0, color='rgba(255,200,120,.12)')],
      cam=cam((0.4, 4.6, 10.4), (-0.6, 3.4, -0.4), to=(0.5, 4.4, 9.2), fov=46), autoShots=False, crowd=CR(8, [-6, 6, 2.6, 5.4], 'laugh', ry=BACK, exprs=['laughcry', 'laugh']))
st.sc('street', "My problem? I try *way* too hard. Sunglasses at night? Minus three thousand. I walked into a pole.",
      me(-1.2, 0.2, 'walk', 'smug', aura=-44000, auraTo=-47000, auraAt=[.6, .75], ry=0.5, to=(0.6, 1), look={'goggles': True}, at=[[2.7, 'sleep', 'dizzy']]),
      P('lamp', 1.3, 0, 0.6), P('torch', -2.8, 0, -1.2),
      o=TOWN(time='night'), sfx=[[2.6, 'crunch', 1]], fx=[FX('ring', 2.6, .8, x=.5, y=.5, color='#ffcd1f')],
      cam=cam((0.2, 4.4, 9.6), (0.4, 3.4, 1), to=(0.4, 4.2, 8.6), fov=46), autoShots=False, hud={})

# ---------------- RIVAL + STAKES ----------------
st.sc('room', "And then there's Chad. Aura: one *million.* Chad doesn't even try. He just leans on stuff and the wind blows his hair.",
      chad(-0.6, -4.2, 'idle', 'smug', ry=0.5, rz=0.12), A('kid', -3.4, 0.4, 'cheer', 'love', aura=900, ry=0.6, look={'shirt': '#ff5fa2', 'hairType': 'ponytail'}),
      me(2.4, 1.6, 'idle', 'angry', ry=-0.6), o=SCHOOL(), fx=[FX('sparkle', 1.2, on='chad', r=150), FX('speed', 2.6, 1.6, dir='h')],
      cards=[CARD('CHAD', 0.2, sub='AURA FARMER', dur=1.6, color='#ffd23a', y=.14)], sfx=[[3.0, 'whoosh', .7]],
      cam=cam((0.4, 4.8, 10), (0.2, 4, -2.4), to=(0.3, 4.8, 9), fov=50), autoShots=False)
st.sc('street', "But here's the scary part. Hit minus *fifty* *thousand,* and you become an NPC. Forever.",
      A('kid', 0, 0.6, 'idle', 'shock', aura=-49990, auraTo='NPC', auraAt=[.6, .62], look={'shirt': '#3ecf6e'}, at=[[3.0, 'walk', 'blank']]), npc(-3.2, -1, 'walk', ry=0.6, to=(-2.2, 0)), npc(3.2, -1.2, 'walk', ry=-0.6, to=(2.4, 0), look={'shirt': '#a8a8b8'}),
      o=TOWN(time='dusk'), fx=[FX('tint', 0, color='rgba(80,80,120,.25)'), FX('vignette', 0), FX('flash', 2.9, 0.3, color='#c8c8d8')], sfx=[[2.9, 'boom', .8]],
      cam=cam((0, 5, 14), (0, 4.2, 0), to=(0, 5, 12.4), fov=46), autoShots=False)
st.sc('street', "They walk in circles all day, saying the same thing. <<am_onyx|Nice weather.>> <<am_onyx|Nice weather.>> That was Mr. Dale. He told one bad joke at a *funeral.*",
      npc(1.2, -2, 'walk', ry=FRONT, to=(1.2, 1.0), look={'hairType': 'bald'}), me(-1.4, 1.4, 'scared', 'scared', ry=0.5),
      o=TOWN(time='dusk'), fx=[FX('bubble', 1.02, pos=[1.2, 7.3, 0], text='Nice weather.', size=34), FX('tint', 0, color='rgba(80,80,120,.2)')],
      cards=[CARD('FUNERAL JOKE', 4.4, sub='-50,000', dur=1.2, y=.14)],
      cam=cam((0, 4.6, 10.5), (0, 4, 0), to=(0, 4.6, 9.4), fov=44), autoShots=False)

# ---------------- PLAN: 7 days ----------------
st.sc('room', "So I made a plan. Seven days. Get my aura positive before Founders Day. Step one: a skateboard trick.",
      me(-0.4, 1, 'think', 'smug', aura=-47000), pia(-2.6, 0.4, 'idle', 'neutral', ry=0.4, hold={'type': 'cup', 'off': [0, -2.1, .5]}),
      P('sign', 1.8, 0, -2.6, lines=['AURA PLAN', 'DAY 1 / 7', '1. SKATEBOARD'], lift=2.8, w=2.8, h=2.0, bg='#fff6dc', ink='#1d1630'),
      o={'night': False, 'furniture': ['bed', 'desk', 'poster', 'rug', 'shelf'], 'blanket': '#ff7a1f'}, hud={1: H("DAY", "1/7", bg='#1d1630', pos='top2')},
      cam=cam((0.2, 4.6, 10.6), (0, 4, -1), to=(0.2, 4.6, 9.6), fov=48), autoShots=False)
st.sc('park', "I landed it. On my *face.* Minus fifteen hundred.",
      me(-0.8, 0.6, 'fly', 'shock', aura=-47000, auraTo=-48500, auraAt=[.45, .7], spinZ=3, y=1.2, to=(1.4, 0, 0.6), at=[[1.2, 'sleep', 'dizzy']]),
      P('box', -1.4, 0.2, 0.8, w=1.8, h=.15, d=.6, color='#e0483c', to=[2.6, 0.08, 1.8], rotTo=[0, 2.4, 0.3]), P('crate', -3.2, 0.4, 0.8, w=2, h=.8, d=1.2),
      o={'time': 'afternoon'}, sfx=[[1.2, 'crunch', 1], [1.6, 'sad', .5]], hud={1: H("DAY", "2/7", bg='#1d1630', pos='top2')},
      cam=cam((1.6, 4.4, 9.4), (0.6, 2.4, 0.6), to=(1.4, 4.2, 8.6), fov=48), autoShots=False)
st.sc('room', "Day four, I wrote my crush Maya a love letter. I read it out loud. Over the school *speakers.* By *accident.*",
      me(1.2, 1, 'hold', 'love', ry=-0.5, aura=-48500, auraTo=-49800, auraAt=[.6, .8], hold={'type': 'letter', 'scale': 1.4, 'off': [0, -2.2, .6]}, at=[[3.2, 'shock', 'shock']]),
      A('kid', -1.8, 0.2, 'idle', 'shock', aura=21000, ry=0.6, look={'hairType': 'ponytail', 'hair': '#7a3a20', 'shirt': '#c9a6ff', 'tag': 'MAYA'}, at=[[3.4, 'laugh', 'laughcry']]),
      P('speaker', 3.6, 6.2, -5.4, color='#ff4f6d'), o=SCHOOL(banner='AURA WEEK!'), hud={1: H("DAY", "4/7", bg='#1d1630', pos='top2')},
      sfx=[[3.0, 'scratch', .9], [4.2, 'sad', .5]], fx=[FX('bubble', 1.05, on='me', text='Dear Maya...', size=34), FX('bubble', 3.3, pos=[3.6, 8.2, -5.4], text='♪ DEAR MAYA ♪', size=34)],
      cam=cam((0.2, 4.8, 11), (0.4, 4, -0.6), to=(0.3, 4.8, 10), fov=48), autoShots=False)
st.sc('street', "Minus forty-nine thousand, eight hundred. Two hundred points from NPC. I could hear it already. <<am_onyx|Nice weather.>>",
      me(0, 1, 'sad', 'cry', aura=-49800), npc(-3.4, -0.6, 'walk', ry=RIGHT, to=(-1.4, -0.6)), npc(3.6, -1.2, 'walk', ry=LEFT, to=(1.8, -1.2)),
      o=TOWN(time='dusk'), fx=[FX('rain', 0), FX('vignette', 0)], sfx=[[0.2, 'boom', .6]],
      cam=cam((0, 5, 11), (0, 4.2, 0), to=(0, 5.2, 9.6), fov=44), autoShots=False)

# ---------------- MENTOR LINE (sets up the flip) ----------------
st.sc('park', "My best friend Pia has zero aura. Exactly zero. She says <<af_kore|Bro. Aura isn't farmed. It's what you do when you forget everyone's watching.>>",
      pia(-1.2, 0.4, 'talk', 'neutral', ry=0.5, hold={'type': 'cup', 'off': [0, -2.1, .5]}), me(1.6, 0.8, 'sit', 'sad', y=0.6, ry=-0.6, aura=-49800), P('bench', 1.6, 0, 0.4),
      o={'time': 'sunset'}, fx=[FX('sparkle', 0.9, on='pia', r=120)])
st.sc('park', "Then she put ketchup on her ice cream. I didn't trust her.",
      pia(0.6, 1, 'hold', 'joy', hold={'type': 'cup', 'scale': 1.4, 'off': [0, -2.1, .5], 'color': '#e0283a'}), me(2.8, 1.4, 'facepalm', 'worried', ry=-0.7, aura=-49800),
      o={'time': 'sunset'}, sfx=[[1.4, 'scratch', .5]], cam=cam((1.4, 4, 9.6), (1.4, 3.2, 1), to=(1.3, 4, 8.8), fov=44), autoShots=False)

# ---------------- CLIMAX: Founders Day ----------------
st.sc('street', "Founders Day. The whole town at the fair. And Chad, going for the biggest aura move in history.",
      chad(0, -2, 'wave', 'smug'), P('ferris', 2, 0, -10, r=7),
      me(5.4, 4.4, 'idle', 'worried', ry=-2.6, aura=-49800), o=FAIR(), hud={1: H("DAY", "7/7", bg='#1d1630', pos='top2')},
      cam=cam((0, 6, 22), (1, 6, -6), to=(0, 6.4, 18), fov=50), autoShots=False, sfx=[[0.2, 'cheer', .6]], crowd=CR(18, [-11, 11, 1.4, 6], 'cheer', ry=BACK, exprs=['joy', 'star'], auras=[300, 1200, -400, 5600, 80, 999]))
# wheel at z=-6, center y=8.5, r=7: top cabin bottom ~ y 14.3, z -6.8. Chad hangs one-handed ('fly' = right arm up).
WH = lambda: P('ferris', 0, 0, -6, r=7, wspin=0)
st.sc('street', "He climbed to the top of the Ferris wheel. Struck a pose. The wind hit his hair perfectly.",
      WH(), chad(0, -6.8, 'wave', 'smug', y=15.5, aura=1000000, auraTo=1500000, auraAt=[.6, .9]),
      o=FAIR(), cam=cam((2, 7, 18), (0, 15.5, -6), to=(1.4, 8.5, 15), fov=50), autoShots=False, fx=[FX('sparkle', 2.2, on='chad', r=170), FX('speed', 2.4, 1.2, dir='h')], sfx=[[2.4, 'ding', .6]])
st.sc('street', "Then the bolt snapped. Chad slipped. And now he was hanging off a cabin. Forty feet up. Screaming.",
      WH(), chad(0.35, -5.7, 'fly', 'scared', y=7.9, aura=1500000, keep=True), o=FAIR(), shake=1.2, sfx=[[0.4, 'crunch', 1], [1.2, 'gasp', .9]],
      fx=[FX('bubble', 2.6, on='chad', text='MOMMYYY!', size=40)], cam=cam((1, 9, 9), (0.2, 12, -5.8), to=(0.8, 10, 7.6), fov=50), autoShots=False)
st.sc('street', "Everyone pulled out their phones. Filming. Nobody moved. Because helping looks *uncool.*",
      WH(), chad(0.35, -5.7, 'fly', 'scared', y=7.9, aura=1500000),
      A('npc', -3, 1.6, 'hold', 'shock', aura=2200, ry=2.0, hold={'type': 'phone', 'off': [0, -2.3, .5]}), A('kid', 2.6, 2.4, 'hold', 'neutral', aura=640, ry=-2.0, hold={'type': 'phone', 'off': [0, -2.3, .5]}, look={'shirt': '#3a8bff'}),
      o=FAIR(), cam=cam((-7, 5, 9), (0.4, 6, -3), to=(-6, 5.2, 8), fov=52), autoShots=False)

# ---------------- THE FLIP: flaw becomes the move ----------------
st.sc('street', "And I forgot. I forgot the aura. I forgot everyone was watching. I just *ran.*",
      me(1.4, -3, 'run', 'angry', ry=FRONT, to=(1.2, 3.6), aura=-49800, keep=True), A('npc', -2.6, 1.4, 'shock', 'shock', aura=2200, ry=0.8), A('kid', 4.4, 1.0, 'shock', 'shock', aura=640, ry=-0.8, look={'shirt': '#3a8bff'}), WH(),
      o=FAIR(), fx=[FX('speed', 0, 2.2)], sfx=[[0.2, 'whoosh', .8]], cam=cam((1.2, 4.6, 13), (1.2, 3.8, 0), to=(1.2, 4.4, 11), fov=50), autoShots=False)
st.sc('street', "Halfway up, I slipped. The number dropped. Minus forty-nine thousand, nine hundred and *ninety-nine.*",
      WH(), me(-2.2, -5.3, 'fly', 'scared', y=5.2, aura=-49800, auraTo=-49999, auraAt=[.25, .7], keep=True),
      o=FAIR(), sfx=[[0.6, 'crunch', .7], [3.4, 'boom', .9]], shake=0.5,
      cam=cam((-1, 8.4, 9), (-2, 8.8, -5.3), to=(-1.6, 9, 7.6), fov=46), autoShots=False, fx=[FX('glitch', 3.3, 0.5)])
st.sc('street', "One point from NPC. I grabbed Chad's hand. Pulled with everything I had. And my pants *ripped.* Down the middle. In front of the *whole* *town.*",
      WH(), me(-1.0, -5.0, 'carry', 'angry', y=9.8, ry=RIGHT, aura=-49999, keep=True), chad(1.0, -5.0, 'carry', 'cry', y=8.4, ry=LEFT, aura=1500000, to=(1.0, 9.6, -5.0), keep=True),
      o=FAIR(), shake=0.6, sfx=[[3.6, 'scratch', 1], [4.1, 'gasp', 1]], fx=[FX('flash', 3.6, 0.25)],
      cam=cam((1.6, 12.4, 6.4), (0, 12.4, -5), to=(1.2, 12.6, 5.2), fov=48), autoShots=False)
st.sc('street', "Dinosaur underwear. *Everyone* *saw.* I closed my eyes and waited for the nice weather.",
      me(0, 0.6, 'idle', 'worried', aura=-49999, look={'pants': '#3ecf6e'}), chad(-2.4, 0.2, 'cry', 'cry', aura=1500000, ry=0.5),
      o=FAIR(time='sunset'), cam=cam((0.6, 4.4, 9), (0, 3.4, 0.6), to=(0.4, 4.6, 7.8), fov=44), autoShots=False, crowd=CR(14, [-9, 9, 3.4, 8], 'shock', ry=BACK, exprs=['shock']))

# ---------------- TWIST + PAYOFF ----------------
st.sc('street', "Then the numbers started *spinning.* Saving someone while looking THAT uncool? Turns out that's the most aura thing you can *ever* *do.*",
      me(0, 0.6, 'shock', 'star', aura=-49999, auraTo=1000000, auraAt=[.15, .7], look={'pants': '#3ecf6e'}),
      o=FAIR(time='sunset'),       sfx=[[0.4, 'bong', .8], [1.8, 'cheer', .9]], fx=[FX('burst', 0.2), FX('confetti', 1.6), FX('sparkle', 2.4, on='me', r=120)], crowd=CR(16, [-10, 10, 3, 8], 'cheer', ry=BACK, exprs=['joy', 'star']))
st.sc('street', "Plus one *million.* And Chad? He hugged me and said, <<am_puck|Thanks, Mom.>>",
      me(0.8, 0.6, 'hug', 'joy', ry=-0.7, aura=1000000, look={'pants': '#3ecf6e'}), chad(-0.8, 0.6, 'hug', 'cry', ry=0.7, aura=1500000, auraTo=1490000, auraAt=[.75, .9]),
      o=FAIR(time='sunset'), sfx=[[3.0, 'boom', .9]], fx=[FX('hearts', 0)],
      cam=cam((0, 4.6, 8), (0, 4, 0.6), to=(0, 4.8, 7), fov=42), autoShots=False)
st.sc('street', "Chad? Minus ten thousand for calling me Mom. *Karma.* Then Mr. Dale walked by and said nice weather. And he winked.",
      chad(-2.2, 0.2, 'facepalm', 'cry', ry=0.4, aura=1500000, auraTo=1490000, auraAt=[.1, .3]), npc(2.0, 0.6, 'idle', ry=-0.4, look={'hairType': 'bald'}, face='smile'), me(0, 1.6, 'laugh', 'laughcry', aura=1000000, look={'pants': '#3ecf6e'}),
      o=FAIR(time='sunset'), sfx=[[1.2, 'boom', .8], [4.6, 'ding', .7]], fx=[FX('bubble', 3.2, pos=[2.0, 7.3, 0.6], text='Nice weather. ;)', size=34)],
      cam=cam((0, 4.6, 10.4), (0, 4, 0.6), to=(0, 4.6, 9.4), fov=46), autoShots=False)
st.sc('street', "And Pia? Still zero. She says numbers are for nerds. Then she put ketchup on her *cotton* *candy.*",
      pia(0.6, 1, 'hold', 'joy', hold={'type': 'cup', 'scale': 1.4, 'off': [0, -2.1, .5], 'color': '#ff7ab0'}), me(2.8, 1.4, 'facepalm', 'laughcry', ry=-0.7, aura=1000000, look={'pants': '#3ecf6e'}),
      cam=cam((1.4, 4, 9.6), (1.4, 3.2, 1), to=(1.3, 4, 8.8), fov=44), autoShots=False,
      o=FAIR(time='dusk'), sfx=[[3.2, 'sad', .45]], fx=[FX('zoom', 3.1, 0.6)])

st.save()
