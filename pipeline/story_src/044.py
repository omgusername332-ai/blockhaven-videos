import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('044', 'tomorrow-paper', "Tomorrow's Newspaper", 'mystery', 'Supernatural',
    "Every Morning He Got TOMORROW'S Newspaper… Then He Read Friday's 📰😳 #shorts",
    "Every morning a newspaper landed on Milo's porch. Dated TOMORROW. Every headline came true. Then he read Friday's: FERRIS WHEEL STUCK — 20 TRAPPED. 📰\n\nWould you read tomorrow's news?",
    "#shorts #blockhaven #supernatural #mystery #timetravel #animation #animatedstory #storytime")

def milo(x, z, anim='idle', face='worried', **kw): return A('milo', x, z, anim, face, id='milo', **kw)
def NEWS(x, y, z, **kw): return P('box', x, y, z, w=1.4, h=.38, d=.55, color='#efe6cc', **kw)
GRANT = {'shirt': '#ff4f6d', 'hat': 'top', 'hatColor': '#1d1630', 'tag': 'MR. GRANT'}
def PAPER(at, *lines, date='TOMORROW', **kw): return FX('paper', at, kw.pop('dur', 3.2), title=f'THE TIMES — {date}', lines=list(lines), size=kw.pop('size', 42), **kw)
def CORRECT(n, **kw): return {0: H("HEADLINES TRUE:", f"{n} ✓", bg='#1d1630', **kw)}
TOWN = lambda t='morning', **o: {'time': t, 'shops': shops('BAKERY'), **o}
FEST = lambda t='afternoon', **o: {'time': t, 'theme': 'festival', 'clear': [0, -8, 14], 'lamps': False, 'benches': False, **o}
def wheel(**kw): return P('ferris', 0, 0, -12, r=7, **kw)

# ---------- ACT 1: the paper ----------
st.sc('street', "Every morning at six, a newspaper hits my porch. *Thwack.* Weird, because nobody in Blockhaven *delivers* *newspapers* *anymore.* And nobody ever *throws* *it.*",
      milo(0, 2, 'idle', 'worried'), NEWS(4, 3, 3.2, to=[0.8, 0.22, 3.2], toAt=0.12, toEnd=0.32, arc=1.5), o=TOWN('morning'), cards=[CARD('6:00 AM', 0.2, dur=1.2, y=.24)], hud=CORRECT(0),
      cam=cam((1, 4, 11), (0.6, 2.4, 2.6), to=(0.9, 3.8, 10), fov=44), autoShots=False,
      fx=[FX('ring', 1.6, 1.2, x=.56, y=.78, color='#ffcd1f')])
st.sc('room', "I unrolled it at breakfast. The Blockhaven Times. And the date at the top said... *tomorrow.*",
      milo(0, 1, 'idle', 'shock'), o={'furniture': ['counter', 'fridge', 'clock', 'frames'], 'cakes': False, 'wall': '#e8d8a8'},
      fx=[PAPER(1.2, 'BAKERY BURNS 300 MUFFINS', 'SURPRISE HAIL AT 3 PM')])
st.sc('room', "Probably a prank, Dad said, buttering his toast. Muffins don't just *burn,* buddy.",
      A('dad', -1.4, 0.6, 'laugh', 'smile', ry=0.5), milo(1.8, 0.8, 'idle', 'worried', ry=-0.5), o={'furniture': ['counter', 'fridge', 'clock'], 'cakes': False, 'wall': '#e8d8a8'})
st.sc('street', "The next morning, the bakery was full of smoke. Three hundred black, crispy *muffins.*",
      A('npc', -1.4, 1.4, 'facepalm', 'cry', look={'shirt': '#ffffff', 'cap': '#ffffff'}), P('box', 0.6, 0.52, 2, w=2, h=1, d=1.2, color='#2a1a12'), o=TOWN(), hud=CORRECT(1),
      fx=[FX('tint', 0, color='rgba(60,60,60,.25)'), FX('bubble', 1, pos=[-1.4, 6.6, 1.4], text='MY MUFFINS!', size=38)])
st.sc('street', "And at three o'clock exactly... *hail.* Tiny ice balls. From a sky that had been perfectly *blue.*",
      milo(0, 1, 'shock', 'shock'), A('kid', 2.6, 1.6, 'scared', 'shock', ry=-0.5), o=TOWN('afternoon'), fx=[FX('snow', 0, n=200), FX('rain', 0, n=60), FX('flash', 0.2, 0.2)],
      cards=[CARD('3:00 PM', 0, dur=1)], hud=CORRECT(2))

# ---------- ACT 2: escalation ----------
st.sc('street', "Every day, a new paper. Every headline came *true.* Lost cat found in mailbox. Mayor sneezes on live TV. Ice cream shop runs out of *vanilla.*",
      milo(0, 1, 'cheer', 'smug'), o=TOWN(), hud={0: H("HEADLINES TRUE:", "{n} ✓", frm=2, to=9, delay=0.4, bg='#1d1630')},
      fx=[PAPER(0.4, 'CAT FOUND IN MAILBOX', 'MAYOR SNEEZES ON TV', 'NO MORE VANILLA', dur=4.6, date='WEDNESDAY')])
st.sc('street', "So I started showing off. Pop quiz answers. Umbrella days. I even told Mr. Grant, the festival manager, his hat would blow off at the parade. It did. In front of *everyone.*",
      milo(-1.6, 1, 'laugh', 'smug', ry=0.4), A('dad', 1.8, 0.4, 'shock', 'shock', ry=-0.5, look={**GRANT, 'hat': None}), P('box', 1.8, 5.9, 0.4, w=1.2, h=.9, d=1.2, color='#1d1630', to=[5, 9, -1], toAt=0.55, toEnd=0.85, arc=1, spin=3), o=TOWN('afternoon', theme='festival'),
      cam=cam((0, 5, 11.5), (0.2, 4, 0.4), to=(0.2, 5, 10.6), fov=46), autoShots=False, hud={1: H("QUIZ SCORE:", "100%", bg='#3ecf6e', pos='top2', at=1.4)},
      fx=[FX('sparkle', 1.4, x=.5, y=.4, r=150)])
st.sc('street', "Then Thursday morning, I opened the paper... and my breakfast went *cold.*",
      milo(0, 2, 'idle', 'shock'), NEWS(0.8, 0.22, 3.2), o=TOWN('morning', time='dusk'), hud={1: None}, fx=[FX('vignette', 0.6), FX('zoom', 1.6, 1)])
st.sc('park', "FERRIS WHEEL STUCK. TWENTY PEOPLE TRAPPED. At the spring festival. Tomorrow at *four* *o'clock.*",
      wheel(spin=0), o=FEST('afternoon'), cam=cam((0, 5, 12), (0, 8, -12), to=(0, 5.6, 9.6), fov=46), autoShots=False,
      fx=[PAPER(0, 'FERRIS WHEEL STUCK!', '20 TRAPPED AT FESTIVAL', 'FRIDAY 4:00 PM', date='FRIDAY', bg='#ffe6e6'), FX('lightning', 3.2)])

# ---------- ACT 3: nobody believes ----------
st.sc('park', "I ran to Mr. Grant. He remembered me. You made a fool of me once, kid. Not again. Nobody believed the kid who cried *newspaper.*",
      A('dad', -1.4, 0.6, 'laugh', 'smug', ry=0.5, look=GRANT), milo(1.8, 1, 'talk', 'angry', ry=-0.5), wheel(), o=FEST())
st.sc('street', "Except Pia. She said, Milo... it's been right *nine* *times.* She grabbed her bike. Let's *go.*",
      A('pia', 1.6, 0.6, 'point', 'angry', ry=-0.4, id='pia'), milo(-1.6, 1, 'idle', 'worried', ry=0.4), o=TOWN('afternoon'),
      fx=[FX('bubble', 2.8, pos='pia', text="LET'S GO!", size=44)])
st.sc('park', "Friday. Three fifty. The festival was packed. And the wheel was full of *people.*",
      wheel(spin=0.2), o=FEST('golden'), crowd=CR(22, [-12, 12, 2, 10], 'cheer', exprs=['happy', 'joy'], ry=BACK), cam=cam((0, 6, 20), (0, 7, -12), to=(0, 6.4, 17), fov=48), autoShots=False,
      hud={0: H("TIME:", "3:5{n} PM", frm=0, to=4, delay=0.6, bg='#e0283a'), 1: H("PEOPLE ON WHEEL:", "20", bg='#1d1630', pos='top2')})

# ---------- ACT 4: the save ----------
st.sc('park', "I ran under the wheel. And there it was. A bolt. Wobbling. Unscrewing itself. One turn at a *time.*",
      milo(0, 1, 'run', 'scared', to=(0, -4), ry=BACK), wheel(spin=0.2), o=FEST('golden'), fx=[FX('speed', 0.2, 1.6, dir='v'), FX('ring', 2.6, 1.4, x=.5, y=.45, color='#ff3b3b')])
st.sc('park', "STOP THE WHEEL! Pia slammed the big red button. The wheel groaned... and stopped. Everyone at the *bottom.*",
      A('pia', 0, 1, 'point', 'angry', id='pia'), wheel(spin=0), o=FEST('golden'), hud={0: H("TIME:", "3:59 PM", bg='#e0283a')},
      fx=[FX('bubble', 0.2, pos='pia', text='STOP!!', size=52), FX('flash', 1.4, 0.2), FX('zoom', 1.4, 0.6)])
st.sc('park', "The bolt dropped out. *Clink.* Right into my hand. Four o'clock. Nobody was *trapped.*",
      milo(0, 1, 'hold', 'shock'), P('box', 0.6, 3.6, 1.8, w=.35, h=.7, d=.35, color='#8a8f9a', hold=None), o=FEST('golden'), hud={0: H("TIME:", "4:00 PM", bg='#3ecf6e'), 1: H("PEOPLE TRAPPED:", "0 ✓", bg='#3ecf6e', pos='top2')},
      fx=[FX('sparkle', 0.6, x=.5, y=.45, r=120)])
st.sc('park', "The crowd went *wild.* Mr. Grant went very, very *pale.* Then he shook my hand. And I *didn't* *show* *off.* Not even a little.",
      milo(-1.1, 1, 'point', 'smile', ry=0.9), A('dad', 1.1, 1, 'point', 'cry', ry=-0.9, look=GRANT), A('pia', -3.4, 0, 'cheer', 'joy', ry=0.4), o=FEST('sunset'), crowd=CR(20, [-12, 12, -6, -2], 'cheer', exprs=['joy'], lookAt='milo'),
      cam=cam((0, 4.8, 9.6), (0, 4, 1), to=(0, 4.7, 8.6), fov=44), cam2=cam((0, 6, 16), (0, 3.6, -2), fov=46), autoShots=False,
      fx=[FX('confetti', 0.2)])

# ---------- ACT 5: twist ----------
st.sc('street', "Saturday morning. *Thwack.* One more paper. LOCAL KIDS SAVE FESTIVAL. With a photo of me and Pia... *on* *the* *front* *page.*",
      milo(0, 2, 'idle', 'happy'), NEWS(7, 4, 3.2, to=[0.8, 0.22, 3.2], toAt=0.05, toEnd=0.3, arc=1.5), o=TOWN(), hud={0: H("HEADLINES TRUE:", "10 ✓", bg='#1d1630'), 1: None},
      fx=[PAPER(1.6, 'LOCAL KIDS SAVE FESTIVAL!', '(PHOTO: MILO & PIA)', date='SATURDAY', bg='#fffbe0')])
st.sc('street', "That night I hid behind the bushes at five fifty-nine... to finally see who was *throwing* *them.*",
      milo(-3, 1.6, 'idle', 'worried', ry=0.8), P('flowers', -3, 0, 2.6), o=TOWN('dusk'), fx=[FX('vignette', 0)])
st.sc('street', "Six A.M. Nobody came. No bike. No footsteps. The paper just *appeared.* And this time, it was *blank.*",
      NEWS(0.8, 0.22, 3.2, show=[0.3, 99]), o=TOWN('morning'), cam=cam((1.6, 3.2, 7), (0.8, 0.4, 3.2), to=(1.2, 2.6, 5.8), fov=40), autoShots=False,
      fx=[FX('flash', 0.6, 0.3, color='#ffffff'), FX('sparkle', 0.8, x=.5, y=.7, r=110)])
st.sc('room', "Except for one line at the bottom. In handwriting I knew *really* well. Because it was *mine.*",
      milo(0, 1, 'idle', 'shock'), o={'furniture': ['bed', 'lamp', 'desk', 'poster'], 'blanket': '#7a4cff'}, cam=cam((0, 5, 7.4), (0, 4.4, 0), to=(0, 5, 6.4), fov=40), autoShots=False,
      fx=[PAPER(0.4, 'Your turn.', 'Write tomorrow.', '— Milo (age 40)', date='???', bg='#ffffff', dur=4.6)])
st.sc('room', "On my desk sat a brand-new pen. And a stack of blank newspapers. Every one of them... dated *tomorrow.*",
      milo(0.6, 0.6, 'idle', 'shock', ry=-0.8), NEWS(3.3, 2.75, -4.2), NEWS(3.35, 3.15, -4.2), NEWS(3.3, 3.55, -4.2), P('box', 2.2, 2.6, -3.9, w=.9, h=.08, d=.08, color='#3a8bff'), o={'furniture': ['desk', 'lamp', 'poster', 'bed'], 'blanket': '#7a4cff', 'night': True}, cam=cam((0.4, 5.2, 4.4), (3.2, 3.2, -4.2), to=(0.8, 5, 3.6), fov=44), autoShots=False,
      fx=[FX('vignette', 0), FX('glitch', 3, 0.5)], cards=[CARD('TO BE CONTINUED', 3.4, sub='TOMORROW', dur=2, color='#ffcd1f')])

st.save()
