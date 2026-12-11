import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *
import sb as _sb
def cam(frm=None, look=None, to=None, k=1.3, **kw):
    f = lambda p: [look[i] + (p[i] - look[i]) * k for i in range(3)]
    return _sb.cam(f(frm), look, to=f(to) if to else None, **kw)

# v5 scary-funny. Premise: once a year everyone gets ONE text from their future self. Rosa's: DON'T OPEN THE DOOR.
# Flaw: Rosa opens everything (curiosity). Night: knocks, Mom's voice outside although Mom is upstairs. She doesn't open (flaw flips).
# Twist: it was brother Marco in a monster costume (he faked the text), locked out all night. Callback: Marco's own text said "don't prank your sister".
st = Story('052', 'future-text', "Don't Open the Door", 'spooky', 'Scary',
    "Once a Year You Get a Text From Your FUTURE Self… Mine Said 'DON'T OPEN THE DOOR' 😨📱 #shorts",
    "In Blockhaven, once a year, everybody gets one text from their future self. Mine said: DON'T OPEN THE DOOR. That night, someone knocked. It sounded exactly like Mom. But Mom was upstairs... 📱😨\n\nWould YOU open it?",
    "#shorts #blockhaven #scary #horrorstory #creepy #funny #animation #animatedstory #storytime",
    voice='am_echo*0.6+bm_fable*0.4', speed=1.22)

ROSA = {'hairType': 'bob', 'hair': '#5a2a1a', 'shirt': '#7a4cff', 'stripe': '#ffffff', 'pants': '#2f3a5a', 'hat': 'beanie', 'hatColor': '#ffcd1f', 'hatBand': '#ff7a1f'}
def rosa(x, z, anim='idle', face='worried', **kw): return A('kid', x, z, anim, face, id='rosa', look={**ROSA, **kw.pop('look', {})}, **kw)
MARCO = {'hairType': 'spiky', 'hair': '#1f1a1a', 'shirt': '#e0483c', 'stripe': '#1d1630', 'pants': '#1d1630'}
def marco(x, z, anim='idle', face='smug', **kw): return A('bully', x, z, anim, face, id='marco', scale=1.12, look={**MARCO, **kw.pop('look', {})}, **kw)
MONSTER = {'skin': '#8a6ab0', 'shirt': '#4a2a6a', 'stripe': '#6a4a8a', 'sleeve': '#4a2a6a', 'pants': '#3a1a5a', 'shoes': '#2a1a3a', 'hairType': 'messy', 'hair': '#2a0a3a'}
def SCREEN(x, z, lines, y=3.0): return P('sign', x, 0, z, lines=lines, lift=y, w=1.5, h=1.9, posts=False, bg='#1d1630', ink='#7fffb0', border='#555566')
def PHONE(lines, **kw): return {'type': 'sign', 'lines': lines, 'w': 1.5, 'h': 1.9, 'lift': 0, 'posts': False, 'bg': '#1d1630', 'ink': '#7fffb0', 'border': '#555566', 'off': [0, -2.2, .7], **kw}
NIGHT = lambda **o: {'night': True, 'wall': '#6a7aa0', 'floor': '#5a4a3a', 'furniture': ['sofa', 'lamp', 'frames', 'clock', 'rug'], 'winX': -3.5, **o}
DOOR = lambda: P('door', 2.4, 2.2, -5.75, scale=1.15)
COUNT = lambda v, **kw: {0: H("KNOCKS:", v, bg='#7a1a2a', **kw)}

# ---------------- HOOK ----------------
st.sc('room', "In this town, once a year, everyone gets one text. From their *future* self. This year, mine said: don't open the *door.*",
      rosa(-0.8, 1, 'hold', 'shock', ry=0.3), SCREEN(0.3, 2.4, ['FUTURE ME:', "DON'T OPEN", 'THE DOOR.']), P('candle', -1.6, 0, 1.8),
      o=NIGHT(night=False, time='dusk'), sfx=[[1.4, 'ding', .7], [6.6, 'boom', 1]], fx=[FX('zoom', 6.4, 0.7), FX('vignette', 0)],
      cam=cam((0, 4.4, 9), (0, 3.6, 1), to=(0, 4, 7.6), fov=44), autoShots=False)
st.sc('street', "Last year, Mrs. Kim's said: bring an umbrella. Mr. Diaz's said: do *not* eat the fish tacos.",
      A('mom', -1.6, 0.6, 'idle', 'smug', ry=0.4, hold={'type': 'umbrella', 'off': [0.5, -1.6, .3]}), A('dad', 1.8, 0.2, 'hold', 'dizzy', ry=-0.4, look={'shirt': '#3ecf6e'}, hold={'type': 'box', 'w': .6, 'h': .3, 'd': .4, 'color': '#e8b04a', 'off': [0, -2.1, .5]}),
      o={'shops': shops('PIZZA'), 'time': 'afternoon'}, fx=[FX('rain', 0, 2.6)], sfx=[[4.4, 'sad', .45]],
      cam=cam((0, 4.4, 11), (0, 3.4, 0.4), to=(0, 4.2, 10), fov=48), autoShots=False)
st.sc('street', "And my neighbor Gus got: buy Bitcoin. In twenty *ten.* He got it in twenty *twenty-four.*",
      A('gus', -0.6, 1, 'facepalm', 'cry'), SCREEN(0.9, 2.0, ['FUTURE GUS:', 'BUY BITCOIN', '(2010)']), o={'shops': shops('PIZZA'), 'time': 'afternoon'}, sfx=[[4.0, 'boom', .7]],
      cam=cam((0, 4.2, 9.6), (0, 3.6, 1), to=(0, 4, 8.6), fov=46), autoShots=False)

# ---------------- WHO I AM + FLAW ----------------
st.sc('room', "I'm Rosa. And I open *everything.* Birthday presents. In *November.* My brother's diary. The microwave, before it beeps.",
      rosa(0.6, 1, 'hold', 'joy', hold={'type': 'box', 'w': .9, 'h': .9, 'd': .9, 'color': '#ff4f6d', 'off': [0, -2.2, .7]}), P('box', 2.2, 1.0, 0.2, w=1.0, h=.7, d=.7, color='#dddddd'), P('box', -1.6, 0.45, 1.4, w=.9, h=.9, d=.9, color='#3a8bff'), P('box', -2.4, 0.45, 0.6, w=.9, h=.9, d=.9, color='#3ecf6e'),
      o={'wall': '#ffd9b8', 'furniture': ['sofa', 'lamp', 'frames', 'clock', 'rug', 'plant']}, sfx=[[1.8, 'pop', .6], [3.6, 'pop', .6]], fx=[FX('confetti', 1.8, dur=1.2)],
      cam=cam((0, 4.2, 10), (-0.2, 3.2, 1), to=(0, 4, 9), fov=48), autoShots=False)
st.sc('room', "So my big brother Marco laughed. <<am_puck|You? Not open a door? You'll last five minutes.>>",
      marco(-1, 0.6, 'laugh', 'laughcry', ry=0.4), rosa(1.4, 1, 'idle', 'angry', ry=-0.5),
      o={'wall': '#ffd9b8', 'furniture': ['sofa', 'lamp', 'frames', 'clock', 'rug', 'plant']}, sfx=[[1.2, 'pop', .5]],
      cam=cam((0, 4.6, 10.4), (0, 3.8, 0.6), to=(0, 4.4, 9.4), fov=48), autoShots=False)

# ---------------- THE NIGHT ----------------
st.sc('room', "That night, Mom and Dad went upstairs. Marco went to *bed.* I sat in the living room. Staring at the door.",
      rosa(-0.6, 0.6, 'sit', 'worried', y=0, ry=0.6), DOOR(), P('candle', 0.6, 0, 1.6), o=NIGHT(), sfx=[[6.0, 'ding', .3]],
      cam=cam((-1.6, 4, 9), (1.2, 3, -2.4), to=(-1.4, 3.8, 8), fov=50), autoShots=False)
st.sc('room', "Eleven fifty-nine. *Knock.* Knock. Knock.",
      DOOR(), rosa(-0.9, 0.8, 'scared', 'scared', ry=0.6), P('candle', 1.8, 0, -4.6), o=NIGHT(), shake=0.3,
      hud={0: H("KNOCKS:", "{n}", frm=0, to=3, delay=1.4, dur=1.6, bg='#7a1a2a')}, sfx=[[1.4, 'crunch', .9], [2.0, 'crunch', .9], [2.6, 'crunch', .9]],
      cards=[CARD('11:59 PM', 0.05, dur=1.2, color='#ff4f6d', y=.14)], cam=cam((-0.4, 4, 8.4), (1.6, 3.2, -3.2), to=(-0.2, 3.8, 7.6), fov=50), autoShots=False)
st.sc('room', "Then a voice. Mom's voice. <<af_heart|Rosa, sweetie? I locked myself out. Open the door.>>",
      DOOR(), rosa(-1.4, 1.2, 'idle', 'shock', ry=0.6, at=[[1.6, 'hold', 'shock']]), P('candle', 1.8, 0, -4.6), o=NIGHT(),
      fx=[FX('bubble', 1.6, pos=[2.4, 5.6, -5.5], text='Rosa, sweetie?', size=32), FX('vignette', 0)], sfx=[[5.6, 'gasp', .5]],
      cam=cam((-1.4, 4.2, 8.6), (2.2, 3.2, -4.8), to=(-1.2, 4, 7.6), fov=48, k=1.15), autoShots=False)
st.sc('room', "My hand was on the knob. I *always* open things. But Mom... was *upstairs.* I could hear her *snoring.*",
      DOOR(), rosa(1.0, -4.2, 'point', 'scared', ry=0.9, keep=True), P('candle', 3.6, 0, -4.8), o=NIGHT(sofaX=-3.4), sfx=[[3.0, 'boom', .9]],
      fx=[FX('bubble', 0.55, pos=[-1.5, 7.6, -4], text='zzZZzz', size=30), FX('zoom', 2.9, 0.6), FX('vignette', 0)],
      cam=cam((-0.8, 4.6, 5.4), (1.8, 3.8, -4.6), to=(-0.6, 4.5, 4.8), fov=50, k=1.0), autoShots=False)
st.sc('room', "The knocking got louder. Then something *scratched* the door. Top to bottom. Slowly.",
      DOOR(), rosa(-1.4, 1.2, 'scared', 'cry', ry=0.6), P('candle', 1.8, 0, -4.6), o=NIGHT(), shake=0.8,
      hud={0: H("KNOCKS:", "{n}", frm=3, to=47, delay=0.2, dur=4, bg='#7a1a2a')}, sfx=[[0.4, 'crunch', 1], [1.0, 'crunch', 1], [2.6, 'scratch', .9]],
      fx=[FX('vignette', 0)], shots=[{'at': 0, 'cam': cam((-1.4, 4, 8), (2.2, 3.2, -4.8), to=(-1.2, 3.8, 7.2), fov=48, k=1.15)}, {'at': .45, 'cam': cam((2.4, 3.4, 2), (2.4, 2.4, -5.7), to=(2.4, 3.2, 1), fov=46, k=1.0)}], autoShots=False)
st.sc('room', "And for the first time in my *whole* life... I didn't open it. I stayed on that couch. All. Night.",
      rosa(0, 0.6, 'sit', 'angry', y=0), DOOR(), P('candle', 1.2, 0, 1.6), o=NIGHT(), hud={0: None},
      cards=[CARD('3:00 AM', 3.6, dur=1.2, y=.14), CARD('5:00 AM', 5.4, dur=1.2, y=.14)], sfx=[[6.6, 'ding', .4]],
      cam=cam((0, 3.8, 8.6), (0, 3, 0.6), to=(0, 3.6, 7.8), fov=46), autoShots=False)

# ---------------- TWIST ----------------
st.sc('street', "In the morning, Mom opened the door to get the paper. And in the bush, shivering, was a *monster.*",
      A('mom', -1.6, 0.6, 'shock', 'shock', ry=0.6, look={'robe': '#ff9ec1'}, hold={'type': 'box', 'w': .6, 'h': .2, 'd': .4, 'color': '#eeeeee', 'off': [0, -2.2, .5]}), P('door', -2.6, 2.2, -1.2),
      A('kid', 1.4, 0.4, 'frozen', 'cry', ry=-0.6, look=MONSTER), P('plant', 1.4, 0, 1.1, scale=2.2), o={'time': 'morning', 'theme': 'snow'}, fx=[FX('snow', 0)], sfx=[[5.2, 'boom', .9]],
      cam=cam((0, 4.4, 11), (0, 3.6, 0.4), to=(0, 4.2, 10), fov=48), autoShots=False)
st.sc('street', "It was *Marco.* In a monster costume. With Mom's voice on a *voice* *changer.* He sent the text himself. To prank me.",
      marco(0.4, 0.6, 'hold', 'cry', look={**MONSTER, 'hairType': 'spiky'}, hold={'type': 'phone', 'off': [0, -2.0, .8]}), SCREEN(1.8, 2.2, ['SENT: 11:58PM', "DON'T OPEN", 'THE DOOR.']), rosa(-2.2, 1.2, 'idle', 'smug', ry=0.5),
      o={'time': 'morning', 'theme': 'snow'}, fx=[FX('snow', 0)], sfx=[[1.2, 'scratch', 1], [6.8, 'gasp', .5]],
      cam=cam((-0.6, 4.4, 11), (-0.6, 3.6, 0.6), to=(-0.6, 4.2, 10), fov=48), autoShots=False)
st.sc('street', "But he forgot one thing. He'd locked *himself* out. At midnight. In *December.* Bro played *himself.*",
      marco(0.4, 0.6, 'sad', 'cry', look={**MONSTER, 'hairType': 'spiky'}), P('snowman', 2.8, 0, -1.6), o={'time': 'morning', 'theme': 'snow'}, fx=[FX('snow', 0)],
      sfx=[[5.8, 'boom', .9], [6.4, 'sad', .5]], cam=cam((0.6, 4.4, 10), (0.6, 3.6, 0.6), to=(0.6, 4.2, 9), fov=48), autoShots=False)
st.sc('room', "And his *real* future-self text? He showed me. It said: don't prank your *sister.*",
      marco(-1.0, 0.6, 'hold', 'sad', look={**MONSTER, 'hairType': 'spiky'}), SCREEN(0.3, 2.6, ['FUTURE MARCO:', "DON'T PRANK", 'YOUR SISTER.']), rosa(1.6, 1, 'laugh', 'laughcry', ry=-0.5),
      o={'wall': '#ffd9b8', 'furniture': ['sofa', 'lamp', 'frames', 'clock', 'rug', 'plant']}, sfx=[[5.2, 'ding', .6]],
      cam=cam((0.2, 4.4, 10), (0.2, 3.6, 0.8), to=(0.2, 4.2, 9), fov=48), autoShots=False)

# ---------------- BUTTON ----------------
st.sc('room', "And mine? Turns out his prank text got there first. My real one came *late.* It said: you did good. Now go open your *presents.* It's *December.* Finally.",
      rosa(0, 1, 'cheer', 'joy', hold={'type': 'box', 'w': .9, 'h': .9, 'd': .9, 'color': '#ff4f6d', 'off': [0, -2.2, .7]}), P('box', -1.6, 0.45, 1.4, w=.9, h=.9, d=.9, color='#3a8bff'),
      o={'wall': '#ffd9b8', 'furniture': ['sofa', 'lamp', 'frames', 'clock', 'rug', 'plant']}, sfx=[[1.2, 'ding', .7], [6.0, 'pop', .7]],
      fx=[FX('confetti', 6.0), FX('bubble', 1.4, pos=[0, 7.2, 1], text='FUTURE ME: you did good.', size=28)],
      cam=cam((0, 4.2, 10), (0, 3.4, 1), to=(0, 4, 9), fov=48), autoShots=False)

st.save()
