import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('041', 'library-ghost', 'The Library Ghost', 'spooky', 'Supernatural',
    "The Library Ghost Was Waiting 62 Years for ONE Book 👻📚 #shorts",
    "Pia's first night volunteering at the old Blockhaven Library came with 3 rules. Rule 2: never shush the back corner. She shushed the back corner. 👻\n\nWho do you think borrowed the book?",
    "#shorts #blockhaven #supernatural #ghoststory #ghost #animation #animatedstory #storytime")

GHOST = {'skin': '#e6efff', 'shirt': '#d6e2ff', 'pants': '#c8d6ff', 'shoes': '#c8d6ff', 'hair': '#dfe8ff'}
LIB = lambda night=True, **o: {'night': night, 'wall': '#6a4a7a', 'floor': '#7a4a32', 'furniture': ['shelf', 'desk', 'lamp', 'clock', 'rug', 'frames'], **o}
def pia(x, z, anim='idle', face='worried', **kw): return A('pia', x, z, anim, face, id='pia', **kw)
def theo(x, z, anim='idle', face='smile', y=0.6, **kw): return A('kid', x, z, anim, face, y=y, id='theo', look={**GHOST, 'hat': 'beanie', 'hatColor': '#eef3ff', 'hatBand': '#b0c4ff', 'scarf': '#b0c4ff', 'scarfGlow': .6, 'tag': 'THEO'}, **kw)
C = [P('candle', 2.9, 2.57, -4.2, power=2.6), P('candle', -4.6, 0.02, -4.4, s=1.4, power=2.2)]
RULES = {'type': 'letter', 'off': [0, -2.1, .4]}
def BOOKS(n, **kw): return {0: H("BOOKS ON FLOOR:", str(n), bg='#6a4a7a', **kw)}

# ---------- ACT 1: rules ----------
st.sc('street', "Rule two of my library job: never shush the back corner. I lasted *forty* *minutes.*",
      pia(0, 3, 'hold', 'smug', hold=RULES), P('sign', 0, 0, -1, lines=['BLOCKHAVEN', 'LIBRARY'], lift=6.2, w=7, h=2.2, bg='#6a4a7a', ink='#fff6dc'),
      o={'time': 'dusk', 'shops': shops('BOOKS')}, cards=[CARD('BLOCKHAVEN LIBRARY', 2.4, sub='EST. 1921', dur=1.8, y=.14)])
st.sc('room', "I shush everybody. My mom. The TV. Birds. So when Mrs. Hale handed me three rules on my first night... I only read *two* *of* *them.*",
      A('teacher', -1.8, 0.4, 'talk', 'neutral', ry=0.5), pia(1.8, 0.6, 'hold', 'smile', ry=-0.5, hold=RULES), o=LIB(False),
      fx=[FX('paper', 1.4, 4, lines=['1. CLOSE BY 8 PM.', '2. NEVER SHUSH THE BACK CORNER.', '3. A BOOK ON THE FLOOR? LEAVE IT.'], size=28)])
st.sc('room', "Rule two? Who shushes a *corner?* I laughed. Mrs. Hale didn't. She just put on her coat and *left.*",
      pia(0, 1, 'laugh', 'happy'), A('teacher', 3, -1, 'walk', 'neutral', to=(6, -1), ry=RIGHT), o=LIB(), fx=[FX('vignette', 2.2)],
      cam=cam((-1, 5, 9), (1, 4, -1), to=(-0.4, 4.8, 8)), autoShots=False)

# ---------- ACT 2: the corner ----------
st.sc('room', "At seven-thirty, I was stacking books when I heard it. Pages. *Turning.* From the back corner.",
      pia(-2, 1, 'carry', 'worried', ry=0.9, hold={'type': 'box', 'w': 1.2, 'h': 1, 'd': .9, 'color': '#c0283a', 'off': [-.74, -2.2, .9]}), P('book', 4, 0.12, -3.5, title='???'), *C, o=LIB(), hud=BOOKS(0),
      fx=[FX('vignette', 0), FX('ring', 1.6, 1.2, x=.78, y=.55, color='#b0c4ff')])
st.sc('room', "Hello? Nobody answered. The pages kept turning. Faster. Louder. So I did what I always do. *SHHH!*",
      pia(0, 1, 'point', 'angry', ry=-0.5), *C, o=LIB(), cam=cam((-2.2, 5, 8.6), (0.2, 4.2, 0), to=(-1.8, 4.9, 7.8), fov=44), autoShots=False, fx=[FX('bubble', 2.6, pos='pia', text='SHHH!', size=48), FX('zoom', 2.6, 0.8)])
st.sc('room', "Every light in the library went *out.* I found a candle in the desk. My hands shook so hard the flame *danced.*",
      pia(0, 1, 'hold', 'scared', hold={'type': 'candle', 'off': [0, -2.05, .2], 'rot': [1.1, 0, 0], 's': 1.3, 'power': 2.4}), o=LIB(furniture=['shelf', 'desk', 'clock', 'rug']), cam=cam((1.2, 5, 9.4), (0, 3.8, 1), to=(1, 4.8, 8.6), fov=46), autoShots=False, fx=[FX('tint', 0, color='rgba(0,0,30,.35)'), FX('vignette', 0)])
st.sc('room', "Thump. A book hit the floor. Thump. *Another.* Rule three. Leave it. Leave it. LEAVE IT.",
      pia(0, 1.4, 'hold', 'scared', hold={'type': 'candle', 'off': [0, -2.05, .2], 'rot': [1.1, 0, 0], 's': 1.3, 'power': 2.4}), P('book', -6, 5, -5.2, title='THUMP', to=[-2, 0.12, 2.2], toAt=0.08, toEnd=0.2, arc=1, spin=4), P('book', 2.4, 5.5, -3, title='THUMP', to=[2.4, 0.12, 2.6], toAt=0.32, toEnd=0.45, arc=1, spin=4), *C, o=LIB(),
      hud={0: H("BOOKS ON FLOOR:", "{n}", frm=0, to=2, delay=1, bg='#6a4a7a')}, fx=[FX('flash', 1.4, 0.15)])
st.sc('room', "Then a voice said, very politely... *Excuse* *me.* *I* *was* *reading.*",
      theo(3, -2, 'idle', 'sad', ry=-0.5), pia(-2, 1.4, 'shock', 'scared', ry=0.6), *C, o=LIB(), hud=BOOKS(2),
      fx=[FX('sparkle', 0.4, x=.7, y=.45, r=120), FX('bubble', 1.2, pos='theo', text='I was reading.', size=38)])
st.sc('room', "He was a boy about my age. Old-fashioned clothes. And I could see the bookshelf *through* *him.*",
      theo(0, 0, 'idle', 'sad'), o=LIB(), cam=cam((0, 5, 4.6), (0, 4.4, 0), to=(0, 5, 3.8), fov=40), autoShots=False,
      fx=[FX('sparkle', 0, x=.5, y=.45, r=170), FX('vignette', 0)])

# ---------- ACT 3: mystery ----------
st.sc('room', "I'm Theo, he said. I've been waiting for *one* *book.* Star Map, volume three. Somebody never brought it *back.*",
      theo(2, -0.6, 'talk', 'sad', ry=-0.6), pia(-2, 1, 'idle', 'worried', ry=0.6), *C, o=LIB(),
      fx=[FX('bubble', 2.4, pos='theo', text='STAR MAP vol. 3', size=38)])
st.sc('room', "I pulled the old card file. Star Map, volume three. Checked out... *nineteen* *sixty-two.*",
      P('sign', 0, 0, 1.2, lines=['STAR MAP  vol. 3', 'OUT: JUNE 1962', 'BACK: ———'], lift=3.4, w=2.4, h=1.9, bg='#fff6dc', ink='#1d1630', posts=False), o=LIB(), cam=cam((0, 4.6, 8.4), (0, 4.4, 1.2), to=(0, 4.6, 7.4), fov=40), autoShots=False,
      hud={0: H("OVERDUE:", "{n} YEARS", frm=0, to=62, delay=0.6, bg='#c0283a')}, fx=[FX('ring', 1.4, 1.4, x=.5, y=.6, color='#ff3b3b')])
st.sc('room', "And the name on the card, in wobbly kid handwriting, was... *G.* *Gus.*",
      P('sign', 0, 0, 1.2, lines=['STAR MAP  vol. 3', 'OUT: JUNE 1962', 'BY: GUS, AGE 9'], lift=3.4, w=2.4, h=1.9, bg='#fff6dc', ink='#1d1630', posts=False), o=LIB(), cam=cam((0, 4.6, 7.6), (0, 4.4, 1.2), fov=40), autoShots=False,
      cards=[CARD('BORROWED BY:', 0.6, sub='GUS, AGE 9', dur=2, color='#ffcd1f')], fx=[FX('zoom', 0.6, 1)])
st.sc('street', "Grandpa *Gus?* The bird man? I ran all the way to his house in the *dark.*",
      pia(-6, 1, 'run', 'worried', to=(8, 1), ry=RIGHT), o={'time': 'night', 'shops': shops('BOOKS')}, fx=[FX('speed', 0.2, 2, dir='h')])

# ---------- ACT 4: twist ----------
st.sc('room', "Gus went very quiet when I said the name. Theo, he whispered. Theo was my *best* *friend.*",
      A('gus', 1.6, 0.4, 'sit', 'sad', ry=-0.5), pia(-1.8, 0.8, 'idle', 'worried', ry=0.5), o={'furniture': ['sofa', 'lamp', 'frames', 'rug', 'plant'], 'time': 'night'},
      fx=[FX('vignette', 0)])
st.sc('room', "We read Star Map together every day. Then Theo got sick... and he never got to read the *ending.*",
      A('gus', 0, 1, 'sad', 'cry'), o={'furniture': ['sofa', 'lamp', 'frames', 'rug'], 'night': True}, fx=[FX('vignette', 0), FX('tint', 0, color='rgba(80,110,200,.18)')])
st.sc('room', "I couldn't read it without him. So I hid it. For sixty-two *years.*",
      A('gus', 0, 0.6, 'idle', 'sad'), P('book', 0, 3.2, 2.2, title='STAR MAP 3', scale=1.2), o={'furniture': ['shelf', 'lamp', 'frames'], 'night': True},
      cam=cam((0, 6, 8), (0, 4, 1.2), to=(0, 5.6, 7)), autoShots=False, fx=[FX('sparkle', 1, x=.5, y=.62, r=110)])

# ---------- ACT 5: payoff ----------
st.sc('room', "At midnight, Gus walked into the library for the first time since he was *nine.*",
      A('gus', -3, 2, 'walk', 'worried', to=(0, 1), ry=RIGHT), pia(-5, 2.6, 'walk', 'worried', to=(-2.4, 2.2), ry=RIGHT), theo(3, -2, 'idle', 'shock', ry=-0.6), *C, o=LIB(), hud=BOOKS(2))
st.sc('room', "Hi Theo. Sorry I'm late. Gus sat down in the back corner... and started reading the last chapter *out* *loud.*",
      A('gus', -1.4, 0.6, 'sit', 'smile', ry=0.5), theo(1.8, 0.2, 'idle', 'joy', y=0.3, ry=-0.6), P('book', -1.4, 3.6, 1.4, title='STAR MAP 3'), o=LIB(),
      fx=[FX('sparkle', 0.6, x=.62, y=.45, r=170), FX('hearts', 2.4)])
st.sc('room', "Then the old pipes banged. The clock chimed. And for the first time in my life... my shush was *exactly* *right.* *Shh.* *Let* *him* *read.*",
      pia(3, 1, 'point', 'smile', ry=-0.6), A('gus', -1.4, 0.6, 'sit', 'smile', ry=0.5), theo(1, -0.4, 'idle', 'joy', y=0.3, ry=-0.4), P('book', -1.4, 3.6, 1.4, title='STAR MAP 3'), *C, o=LIB(),
      cam=cam((1.6, 5.2, 11), (0.6, 3.8, 0.2), to=(1.4, 5, 10), fov=48), autoShots=False, hud={0: H("TIMES MY SHUSH WAS RIGHT:", "1", bg='#3ecf6e')},
      fx=[FX('bubble', 2.6, pos='pia', text='Shh... let him read.', size=36)])
st.sc('room', "Every book on the floor floated back to its shelf. The lights came on. And Theo was *smiling.*",
      theo(0, 0, 'cheer', 'joy', y=1.2), o=LIB(False), hud={0: H("BOOKS ON FLOOR:", "{n}", frm=2, to=0, delay=0.4, bg='#3ecf6e')},
      fx=[FX('burst', 0.2, color='#b0c4ff'), FX('sparkle', 0, x=.5, y=.42, r=200)])
st.sc('room', "Best ending ever, Theo said. Thanks for coming back, Gus. Then he waved... and faded into the *starlight.*",
      theo(1.4, 0, 'wave', 'joy', ry=-0.4), A('gus', -1.6, 0.8, 'wave', 'cry', ry=0.5), o=LIB(),
      fx=[FX('sparkle', 0, x=.6, y=.42, r=170), FX('flash', 3.4, 0.6, color='#dfe8ff')])
st.sc('room', "I stamped the card. Returned. Sixty-two years late. No fine.",
      P('sign', 0, 0, 1.2, lines=['STAR MAP  vol. 3', 'OUT: JUNE 1962', 'BACK: TODAY ✓'], lift=3.4, w=2.4, h=1.9, bg='#fff6dc', ink='#1d1630', posts=False), o=LIB(False), cam=cam((0, 4.6, 8.4), (0, 4.4, 1.2), to=(0, 4.6, 7.4), fov=40), autoShots=False,
      hud={0: H("STATUS:", "RETURNED ✓", bg='#3ecf6e', at=0.6)}, fx=[FX('zoom', 0.6, 0.6), FX('confetti', 0.8)])
st.sc('room', "The next morning, there was a book on the front desk that nobody had ever seen before. Star Map, volume *four.*",
      P('sign', 0, 0, 1.2, lines=['STAR MAP  vol. 4', '(NEVER PRINTED)', 'FOR: GUS'], lift=3.4, w=2.4, h=1.9, bg='#fff6dc', ink='#1d1630', posts=False), o=LIB(False), cam=cam((0, 4.6, 8.4), (0, 4.4, 1.2), to=(0, 4.6, 7.4), fov=40), autoShots=False,
      fx=[FX('sparkle', 0.4, x=.5, y=.6, r=130)])
st.sc('room', "Inside, in wobbly handwriting, it said: *Your* *turn* *to* *wait,* *Gus.* *No* *rush.*",
      A('gus', 0, 1, 'laugh', 'cry'), pia(2.4, 1.4, 'cheer', 'joy', ry=-0.4), o=LIB(False),
      cards=[CARD('YOUR TURN, GUS.', 0.4, sub='NO RUSH. — T.', dur=3, color='#b0c4ff')], fx=[FX('hearts', 1.2)])

st.save()
