import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('046', 'ghost-hotel', 'Our House Is a Ghost Hotel', 'funny', 'Supernatural',
    "My Little Brother Said Our House Was FULL of Ghosts… I Didn't Believe Him 👻😂 #shorts",
    "My 6-year-old brother Bean says our house is full of ghosts. I said he's six. Then I tried on his cardboard ghost goggles... and 40 ghosts with name tags stared back at me. 👻\n\nWould YOU try the goggles?",
    "#shorts #blockhaven #supernatural #ghosts #funny #siblings #animation #animatedstory", voice='am_eric', speed=0.9, v=5)

G = {'skin': '#e6efff', 'shirt': '#d6e2ff', 'stripe': '#eef3ff', 'sleeve': '#d6e2ff', 'pants': '#c8d6ff', 'shoes': '#c8d6ff', 'hair': '#dfe8ff'}
def ghost(x, z, name, anim='idle', face='smile', char='npc', y=0.5, **kw):
    look = {**G, 'tag': name, **kw.pop('look', {})}
    return A(char, x, z, anim, face, y=y, look=look, **kw)
ME = {'hairType': 'messy', 'hair': '#3a2a20', 'shirt': '#3aa7c9', 'tag': None}
def me(x, z, anim='idle', face='smug', **kw): return A('kid', x, z, anim, face, id='me', look={**ME, **kw.pop('look', {})}, **kw)
def bean(x, z, anim='idle', face='happy', **kw): return A('pia', x, z, anim, face, id='bean', scale=0.72, look={'hairType': 'short', 'hair': '#e8b030', 'shirt': '#ffcd1f', 'stripe': '#ff7a1f', 'pants': '#3a4a8a', **kw.pop('look', {})}, **kw)
GOG = {'type': 'box', 'w': 1.1, 'h': .45, 'd': .4, 'color': '#c89058', 'off': [0, -2.1, .5]}
HOUSE = lambda night=False, **o: {'night': night, 'wall': '#e8c8a8', 'floor': '#8a5a3a', 'furniture': ['sofa', 'lamp', 'frames', 'rug', 'plant', 'clock', 'tv'], **o}
KITCH = lambda night=False, **o: {'night': night, 'furniture': ['counter', 'fridge', 'clock', 'frames'], 'cakes': False, 'wall': '#f0e0b0', **o}
BED = lambda night=True, **o: {'night': night, 'furniture': ['bed', 'lamp', 'poster', 'rug', 'shelf'], 'blanket': '#3aa7c9', **o}
def SEEN(n, **kw): return {0: H("GHOSTS I CAN SEE:", str(n), bg='#5a6ad0', **kw)}

# ---------- ACT 1: I don't believe him ----------
st.sc('room', "My little brother says good morning to an *empty* *chair.* Every. Single. Day. His name is Bean. He's *six.*",
      bean(-1.6, 0.6, 'wave', 'joy', ry=0.6), me(1.8, 0.8, 'idle', 'smug', ry=-0.5), ghost(0, -1.6, 'BORIS', 'wave', 'joy', y=0.3, look={'hat': 'top', 'hatColor': '#e8eeff'}),
      o=KITCH(), hud=SEEN(0), cards=[CARD('ME (12)', 3.2, sub='DOES NOT BELIEVE IN GHOSTS', dur=1.6, color='#3aa7c9', y=.14)])
st.sc('room', "That's Boris, Bean says. He died in eighteen ninety. He likes *toast.* I told him Boris was *imaginary.* The toast disappeared *anyway.*",
      ghost(0, 0, 'BORIS (1890)', 'hold', 'joy', look={'hat': 'top', 'hatColor': '#e8eeff'}, hold={'type': 'sandwich', 'scale': .5, 'off': [0, -2.1, .4]}), o=KITCH(),
      fx=[FX('sparkle', 0.6, x=.5, y=.42, r=150)])
st.sc('room', "Bean says there's a ghost in the bathroom who sings opera. A ghost on the stairs who trips *everybody.* And a ghost in the fridge who just likes it *cold.*",
      ghost(-2.4, -1, 'LUIGI', 'talk', 'joy', look={'hairType': 'short', 'hat': 'beanie', 'hatColor': '#eef3ff'}), ghost(0.4, -2.2, 'TRIPPY', 'sneak', 'smug', y=0.2),
      ghost(3, -2.6, 'FRANK', 'scared', 'happy', char='dad', y=0.3), o=KITCH(), cam=cam((0.4, 5.4, 12.4), (0.2, 3.8, -1.6), to=(0.3, 5.2, 11.2), fov=48), autoShots=False,
      fx=[FX('bubble', 1, pos=[-2.4, 7.4, -1], text='♪ LAAA ♪', size=36)])
st.sc('room', "I said, Bean, ghosts aren't real. And if they were... they definitely wouldn't wear *name* *tags.*",
      me(0.8, 1, 'talk', 'smug', ry=-0.2), ghost(-1.8, -0.8, 'BORIS', 'hold', 'joy', look={'hat': 'top', 'hatColor': '#e8eeff'}, hold={'type': 'sandwich', 'scale': .5, 'off': [0, -2.1, .4]}),
      o=KITCH(), fx=[FX('bubble', 2.6, pos='me', text='GHOSTS AREN\'T REAL.', size=34)], cam=cam((0, 5, 10), (-0.4, 3.6, 0), to=(0, 4.8, 9)), autoShots=False, speakAt=[[0.0, 1.0, 'me']])

# ---------- ACT 2: weird stuff, I blame Bean ----------
st.sc('room', "Then weird stuff started happening. Dad's newspaper turned its pages by itself. Every morning. At the *crossword.*",
      A('dad', -1.2, 0.6, 'sit', 'shock', ry=0.4), ghost(1.6, -0.2, 'MARGARET', 'think', 'smug', char='mom', look={'hairType': 'bun', 'hat': None}), P('letter', 0, 3.4, 1.2, scale=1.6),
      o=HOUSE(), hud=SEEN(0), fx=[FX('bubble', 1.8, pos=[1.6, 7.4, -0.2], text='7 across: BOO', size=34)])
st.sc('room', "My video games kept saving over my file. Level ninety-nine, gone. And someone had played *forty* *hours* *of* *fishing.*",
      me(0, 1, 'facepalm', 'angry'), ghost(-2.6, -1, 'OTTO', 'hold', 'joy', y=0.4, look={'hat': 'bucket', 'hatColor': '#eef3ff'}, hold={'type': 'phone', 'off': [0, -2.1, .4]}), o=HOUSE(time='afternoon'), cam=cam((0, 5, 10), (-1.2, 3.6, 0), to=(0.2, 4.8, 9)), autoShots=False,
      hud={1: H("MY SAVE FILE:", "DELETED", bg='#e0283a', pos='top2')}, fx=[FX('zoom', 0.8, 0.8)])
st.sc('room', "Obviously, it was Bean. So I told Mom. And Bean got *grounded.* He looked at me like I'd broken his *whole* *heart.*",
      A('mom', -1.6, 0.4, 'point', 'angry', ry=0.5), bean(1.6, 1, 'cry', 'cry', ry=-0.4), me(6.2, 2.6, 'walk', 'smug', ry=-0.7, to=(3.6, 1.6), toAt=[0, .35]), ghost(-4.4, -2.6, 'OTTO', 'sneak', 'worried', look={'hat': 'bucket', 'hatColor': '#eef3ff'}), o=HOUSE(), hud={1: None},
      fx=[FX('tint', 0, color='rgba(60,80,160,.12)')])
st.sc('room', "That night, Bean slid something under my door. Cardboard goggles. With a note. *Just* *look.* *Please.*",
      P('box', -0.4, 0.25, 2, w=1.1, h=.45, d=.4, color='#c89058'), P('sign', 0.9, 0, 2.6, lines=['GHOST GOGGLES ★', 'by BEAN', 'JUST LOOK. PLEASE.'], lift=0.2, w=2, h=1.3, bg='#fff6dc', ink='#1d1630', posts=False, rot=[-1.1, 0, 0]), o=BED(), cam=cam((0.5, 4.2, 9.4), (0.4, 0.4, 2.3), to=(0.4, 3.8, 8.6), fov=40), autoShots=False,
      fx=[FX('vignette', 0), FX('sparkle', 1.2, x=.5, y=.72, r=110)])

# ---------- ACT 3: I put them on ----------
st.sc('room', "I put them on. Just to prove him wrong. And the room was *full.*",
      me(0, 1, 'idle', 'neutral', look={'goggles': True}, at=[[1.8, 'shock', 'shock']]), o=BED(), cam=cam((0, 5, 6.8), (0, 4.6, 1), to=(0, 5, 5.8), fov=40), autoShots=False, hud=SEEN(0), fx=[FX('zoom', 1.8, 1), FX('flash', 1.8, 0.3, color='#dfe8ff')])
st.sc('room', "Ghosts. On my bed. On my shelf. Hanging from my ceiling fan. Forty of them. All wearing name tags. All staring *right* *at* *me.*",
      ghost(-3, -1.4, 'BORIS', 'wave', 'joy', look={'hat': 'top', 'hatColor': '#e8eeff'}), ghost(-0.6, -3, 'LUIGI', 'cheer', 'joy', look={'hat': 'beanie', 'hatColor': '#eef3ff'}),
      ghost(2.2, -2, 'MARGARET', 'think', 'smug', char='mom', look={'hairType': 'bun'}), ghost(3.8, 0, 'OTTO', 'dance', 'joy', look={'hat': 'bucket', 'hatColor': '#eef3ff'}),
      ghost(0.8, -0.4, 'FRANK', 'fly', 'happy', char='dad', y=3.6), ghost(-4.6, 1.4, 'TRIPPY', 'sneak', 'smug', y=0.2), ghost(5, -3.4, 'NAN', 'sit', 'joy', char='mom', look={'hairType': 'long'}),
      me(3, 3.6, 'scared', 'shock', ry=-2.6, look={'goggles': True}), ghost(-1.6, -4.6, 'GUS JR', 'sit', 'joy', y=3.2), ghost(5.6, -1, 'PEG', 'wave', 'joy', char='teacher'),
      o=BED(), crowd=CR(12, [-7, 7, -5, -3], 'wave', exprs=['joy', 'smile'], look={**G, 'tag': '???'}, ry=0), cam=cam((4.6, 5.2, 11), (-0.4, 4, -1.6), to=(4, 5, 9.8), fov=50), autoShots=False,
      hud={0: H("GHOSTS I CAN SEE:", "{n}", frm=1, to=40, delay=0.4, bg='#5a6ad0')}, fx=[FX('sparkle', 0.2), FX('glitch', 0.2, 0.4)])
st.sc('room', "Boris waved. Hello, Bean's brother. We've heard *so* *much* *about* *you.* None of it *good.*",
      ghost(0, 0, 'BORIS (1890)', 'talk', 'smug', look={'hat': 'top', 'hatColor': '#e8eeff'}), o=BED(), hud=SEEN(40),
      fx=[FX('bubble', 0.6, pos=[0, 7.2, 0], text='Hello, brother.', size=38)], speakAt=[[0.2, 1.0, 0]])
st.sc('room', "I screamed. They screamed. Luigi screamed in *opera.* And Trippy tripped over *my* *foot.*",
      me(0, 1.4, 'shock', 'scared', look={'goggles': True}), ghost(-2.6, -0.6, 'LUIGI', 'shock', 'shock', look={'hat': 'beanie', 'hatColor': '#eef3ff'}), ghost(2.4, -0.2, 'TRIPPY', 'shock', 'shock', y=0.2),
      o=BED(), fx=[FX('flash', 0.2, 0.2), FX('bubble', 0.5, pos='me', text='AAAAH!', size=50), FX('bubble', 1.4, pos=[-2.6, 7.4, -0.6], text='♪ AAAAH ♪', size=38)])

# ---------- ACT 4: the truth ----------
st.sc('room', "Then the door opened. It was Mom. She looked at the ghosts... and *sighed.* Boris. *Rent* *was* *due* *Tuesday.*",
      A('mom', -4.4, -2.6, 'walk', 'angry', ry=0.5, id='mom', to=(-1.6, 1), toAt=[0, .32], at=[[2.3, 'point', None]]), ghost(1.8, -0.4, 'BORIS', 'scared', 'worried', look={'hat': 'top', 'hatColor': '#e8eeff'}), o=BED(),
      cam=cam((-0.2, 5, 11), (0.1, 4, -0.2), to=(0, 4.8, 10), fov=46), autoShots=False,
      fx=[FX('bubble', 2.6, pos='mom', text='RENT. TUESDAY.', size=40), FX('zoom', 2.6, 0.8)], speakAt=[[0.64, 1.0, 'mom']])
st.sc('room', "Mom could see them too. She'd *always* seen them. Our house was a *ghost* *hotel.* And Mom was the *manager.*",
      A('mom', 0, 1.6, 'cheer', 'smug', look={'tag': 'MANAGER'}), P('candle', -2.6, 0, 2.4, s=1.6), P('candle', 2.6, 0, 2.4, s=1.6), o=HOUSE(True), crowd=CR(10, [-7, 7, -4.5, -2], 'wave', exprs=['joy'], ry=0, look={**G, 'tag': 'GUEST'}),
      cards=[CARD('GHOST HOTEL', 3.2, y=.14, sub='EST. 1890 · NO VACANCY', dur=2.2, color='#b0c4ff')], fx=[FX('sparkle', 1.6)])
st.sc('room', "Bean wasn't lying. Not once. I was the one who didn't *listen.*",
      me(0, 1, 'sad', 'sad'), o=HOUSE(True), fx=[FX('vignette', 0), FX('tint', 0, color='rgba(60,80,160,.15)')])

# ---------- ACT 5: making it right ----------
st.sc('room', "So I knocked on Bean's door. I'm sorry, I said. You were right. And I told Mom the *truth* about the video games.",
      me(-5.5, 2.6, 'walk', 'sad', ry=0.5, to=(-1.4, 1), toAt=[0, .3], at=[[2.0, 'talk', None]]), bean(1.4, 1, 'armscross', 'sad', ry=-0.5, at=[[4.4, 'idle', 'worried']]), o=BED(), hud={0: H("TIMES I SAID SORRY:", "1", bg='#3ecf6e')}, speakAt=[[0.3, 0.62, 'me']])
st.sc('room', "Bean thought about it for a long time. Then he *hugged* me. The ghosts all clapped. Luigi cried *in* *opera.*",
      me(-0.8, 1, 'hug', 'cry', ry=0.6), bean(0.8, 1.4, 'hug', 'joy', ry=-0.6), ghost(-3.6, -1.6, 'LUIGI', 'cry', 'cry', look={'hat': 'beanie', 'hatColor': '#eef3ff'}),
      ghost(3.6, -1.6, 'BORIS', 'cheer', 'joy', look={'hat': 'top', 'hatColor': '#e8eeff'}), o=BED(), fx=[FX('hearts', 0.8), FX('bubble', 2.4, pos=[-3.6, 7.4, -1.6], text='♪ BRAVOOO ♪', size=34)])
st.sc('room', "Now Bean and I run the night shift together. Fresh towels for Margaret. Extra toast for Boris. And absolutely *no* *fishing* *games* for Otto.",
      me(-2, 1, 'hold', 'happy', ry=0.4, hold={'type': 'sandwich', 'scale': .6, 'off': [0, -2.1, .4]}), bean(0.6, 1.2, 'hold', 'joy', ry=-0.2, hold={'type': 'candle', 'off': [0, -2.1, .35], 'power': 1.2}),
      ghost(3, -1, 'OTTO', 'facepalm', 'sad', look={'hat': 'bucket', 'hatColor': '#eef3ff'}), P('candle', -4.4, 3.2, -4.4), P('torch', 6, 0, -4), P('torch', -6, 0, -4), o=HOUSE(True, furniture=['sofa', 'lamp', 'frames', 'rug', 'shelf']), cam=cam((0, 6, 14), (0, 3.6, -1), to=(0, 5.6, 12.6), fov=48), cam2=cam((-2.6, 5.2, 6), (-2, 4.4, 1), fov=40),
      hud={0: H("GHOSTS I CAN SEE:", "40", bg='#5a6ad0'), 1: H("GUEST RATING:", "★★★★★", bg='#ffcd1f', pos='top2', ink='#1d1630')})
st.sc('room', "Oh, and Dad? Dad still can't see them. He's been sitting on Frank every single morning for *eleven* *years.*",
      A('dad', 0.35, 0.9, 'sit', 'smile', ry=-0.15), ghost(-0.7, 0.2, 'FRANK', 'sit', 'cry', char='dad', y=0.3, ry=0.25), o=KITCH(),
      cam=cam((0, 4.4, 9.5), (0, 3.2, 0.4), to=(0, 4.2, 8.4), fov=42), autoShots=False,
      fx=[FX('bubble', 2.6, pos=[-0.9, 6.6, 0.2], text='every. day.', size=36)], cards=[CARD('POOR FRANK', 4.6, sub='11 YEARS', dur=1.8, color='#b0c4ff')])

st.save()
