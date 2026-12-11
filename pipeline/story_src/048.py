import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *
import sb as _sb
def scam(*a, **kw): return cam(*a, k=1.0, **kw)
def cam(frm=None, look=None, to=None, k=1.3, **kw):
    f = lambda p: [look[i] + (p[i] - look[i]) * k for i in range(3)]
    return _sb.cam(f(frm), look, to=f(to) if to else None, **kw)

# v5 style. Premise: every pet talks; Ivy's dog only says "Bro". Flaw: Ivy never stops talking (never listens).
# Flip: she finally listens, decodes 14 kinds of bro; the scary bro exposes the rival's fake talking poodle.
st = Story('048', 'dog-says-bro', 'My Dog Only Says Bro', 'funny', 'Supernatural',
    "In This Town Every Pet Can Talk… Mine Only Says 'BRO' 🐶💀 #shorts",
    "In Blockhaven every pet can talk. Parrots do taxes. Bulldogs read the news. My dog Waffles has said one word in five years: bro. Then Kyle bet me his 5-language poodle would destroy us at the Talking Pet Show... 🐶\n\nWhat would YOUR pet say?",
    "#shorts #blockhaven #dog #talkingdog #funny #bro #animation #animatedstory #storytime",
    voice='am_echo*0.6+bm_fable*0.4', speed=1.24)

IVY = {'hairType': 'ponytail', 'hair': '#c0392b', 'shirt': '#ffcd1f', 'stripe': '#ff7a1f', 'pants': '#2f3a5a', 'hat': 'bucket', 'hatColor': '#3a8bff'}
def ivy(x, z, anim='talk', face='happy', **kw): return A('kid', x, z, anim, face, id='ivy', look={**IVY, **kw.pop('look', {})}, **kw)
KYLE = {'hairType': 'short', 'hair': '#f0c040', 'shirt': '#1d3a7a', 'stripe': '#ffffff', 'pants': '#1d1630'}
def kyle(x, z, anim='idle', face='smug', **kw): return A('bully', x, z, anim, face, id='kyle', look={**KYLE, **kw.pop('look', {})}, **kw)
FR, BK = [0, -1.57, 0], [0, 1.57, 0]   # dog faces +x by default: FR = facing camera
def waffles(x, z, y=0, rot=FR, **kw): return P('dog', x, y, z, rot=rot, color='#c8975a', ear='#7a4a22', s=kw.pop('s', 1.25), tongue=kw.pop('tongue', False), **kw)
def duke(x, z, y=0, rot=FR, **kw): return P('dog', x, y, z, rot=rot, color='#f4f2f8', ear='#e0dcea', snout='#ffffff', s=kw.pop('s', 1.1), **kw)
BRO = lambda at, text='Bro.', **kw: FX('bubble', at, text=text, size=38, **kw)
HOME = lambda **o: {'wall': '#ffd9b8', 'floor': '#9a6a42', 'furniture': ['sofa', 'lamp', 'frames', 'rug', 'plant', 'clock'], **o}
SHOW = lambda **o: {'banner': 'TALKING PET SHOW', 'seats': False, **o}

# ---------------- HOOK ----------------
st.sc('street', "In this town, every pet can talk. Except mine. In five years, my dog has said exactly one word. <<am_onyx|Bro.>>",
      ivy(-1.2, 1, 'idle', 'worried', ry=0.3), waffles(1, 1.2), P('bird', -2.2, 3.2, -0.8, color='#3ecf6e'), P('dog', 2.8, 0, -1.4, rot=[0, -2.2, 0], color='#8a6a4a', s=1),
      o={'shops': shops('PIZZA'), 'time': 'morning'}, sfx=[[6.2, 'boom', .9]],
      fx=[FX('bubble', 1.02, pos=[-2.2, 4.2, -0.8], text='Lovely morning!', size=28), FX('bubble', 1.8, pos=[2.8, 3.6, -1.4], text='Walkies, Harold.', size=28), BRO(6.0, pos=[1, 4.2, 1.2])],
      cam=cam((0, 4.6, 12), (0, 3.2, 0.6), to=(0, 4.2, 10.4), fov=46), autoShots=False)
st.sc('street', "Mrs. Lee's parrot does her taxes. <<am_puck|Deduct the birdseed.>> The Hendersons' bulldog reads the evening news.",
      A('mom', -1.6, 0.6, 'hold', 'happy', ry=0.4, hold={'type': 'letter', 'scale': 1.3, 'off': [0, -2.1, .6]}), P('bird', -0.4, 4.6, 0.8, color='#ff4f6d'),
      P('dog', 2.4, 0, 0.4, rot=[0, -1.2, 0], color='#c9a37a', s=1.3), P('tv', 2.4, 3.6, -1.6, lines=['BLOCKHAVEN', 'NEWS']),
      o={'shops': shops('BOOKS')}, sfx=[[0.4, 'pop', .6], [3.6, 'ding', .5]],
      fx=[FX('bubble', 1.05, pos=[-0.4, 5.4, 0.8], text='Deduct the birdseed.', size=30), FX('bubble', 3.6, pos=[2.4, 3.6, 0.4], text='Good evening, Blockhaven.', size=28)],
      cam=cam((0.4, 4.8, 11.4), (0.4, 3.4, 0), to=(0.4, 4.6, 10.2), fov=46), autoShots=False)
st.sc('park', "And the pigeons at the park run a gossip channel. Nobody in this town has a secret. Except the one about my dog.",
      P('bird', -1.2, 0.2, 1, color='#9aa0b4', hop=7), P('bird', 0, 0.2, 1.6, color='#8a90a4', hop=8), P('bird', 1.2, 0.2, 0.8, color='#a4a8bc', hop=6), P('bench', 0, 0, -1.4),
      ivy(2.2, -0.6, 'idle', 'worried', ry=-0.5), waffles(2.9, 0.5, s=1.1),
      o={'time': 'afternoon'}, sfx=[[0.6, 'pop', .5], [1.2, 'pop', .5]],
      fx=[FX('bubble', 1.02, pos=[-1.2, 1.4, 1], text='Did you HEAR?', size=28), FX('bubble', 1.5, pos=[1.2, 1.4, 0.8], text='NO WAY', size=28)],
      cam=cam((0.8, 3.4, 9), (0.8, 1.6, 0.4), to=(1.2, 3.6, 8.2), fov=48), autoShots=False)

# ---------------- WHO I AM + FLAW ----------------
st.sc('room', "I'm Ivy. And I talk. A lot. I once argued with a GPS for forty minutes. The GPS *gave* *up.*",
      ivy(0, 1, 'talk', 'angry', hold={'type': 'phone', 'off': [0, -2.1, .4]}), A('dad', 2.6, -0.4, 'facepalm', 'worried', ry=-0.5), waffles(-1.6, 1.4, rot=[0, -0.8, 0], s=1.1),
      o=HOME(), hud={0: H("WORDS PER DAY:", "{n}", frm=1000, to=40000, delay=0.3, bg='#ff4f6d')}, sfx=[[3.6, 'sad', .45]],
      fx=[FX('bubble', 2.6, pos=[0, 7.2, 1.4], text='RECALCULATING... fine.', size=30), BRO(0.85, pos=[-1.6, 4.2, 1.4])])
st.sc('room', "So when Waffles says bro, I answer for him. Bro means he loves me. Bro means bacon. Bro means whatever *I* say it means.",
      ivy(0.8, 1, 'talk', 'joy', ry=-0.4), waffles(-1.2, 1, rot=[0, -1.0, 0]), o=HOME(), sfx=[[5.4, 'scratch', .5]],
      hud={0: None}, fx=[BRO(0.06, pos=[-1.2, 4.2, 1]), FX('bubble', 1.6, on='ivy', text='He means BACON.', size=30)],
      cam=cam((0, 4.4, 10), (0, 3.2, 1), to=(0, 4.2, 9), fov=46), autoShots=False)

# ---------------- RIVAL + STAKES ----------------
st.sc('street', "Then there's Kyle. His poodle Duke speaks five languages. And has a podcast. With two *million* followers.",
      kyle(-1.4, 0.4, 'idle', 'smug', ry=0.4), duke(0.6, 1), A('kid', 3.2, 0.2, 'cheer', 'star', ry=-0.6, look={'shirt': '#ff5fa2'}), A('kid', -4, -0.6, 'cheer', 'love', ry=0.6, look={'shirt': '#3ecf6e'}),
      o={'shops': shops('CAFE'), 'time': 'afternoon'}, cards=[CARD('DUKE', 0.4, sub='2,000,000 FOLLOWERS', dur=1.6, color='#ffffff', y=.14)], sfx=[[1.2, 'ding', .6]],
      fx=[FX('bubble', 2.2, pos=[0.6, 3.6, 1], text='Bonjour. Hola. Ciao.', size=30), FX('sparkle', 2.0, pos=[0.6, 2.4, 1], r=120)],
      cam=cam((0, 4.2, 11), (-0.2, 3, 0.6), to=(0, 4, 10), fov=48), autoShots=False)
st.sc('street', "And Kyle made a bet. If Duke beats Waffles at the Talking Pet Show, I wear a shirt that says, MY DOG IS *BROKEN.* For a whole *year.*",
      kyle(-1.6, 0.6, 'hold', 'evil', ry=0.5), P('sign', -0.2, 0, 1.6, lines=['MY DOG IS', 'BROKEN'], lift=1.8, w=2.6, h=1.6, bg='#ffffff', ink='#e0283a', posts=False),
      ivy(2, 1, 'idle', 'angry', ry=-0.6), waffles(3.4, 1.8, rot=[0, -2.0, 0], s=1.1), o={'shops': shops('CAFE'), 'time': 'afternoon'},
      hud={1: H("SHOW IN:", "5 DAYS", bg='#7a4cff', pos='top2')}, sfx=[[4.2, 'boom', .8]], fx=[BRO(0.9, text='...bro.', pos=[3.4, 3.8, 1.8])],
      cam=cam((0.2, 4.2, 11), (0.2, 3, 0.8), to=(0.2, 4, 10), fov=48), autoShots=False)

# ---------------- TRAINING (fails) ----------------
st.sc('room', "Day one. Flashcards. Say hello. <<am_onyx|Bro.>> Say I love you. <<am_onyx|Bro.>> Say literally anything else. <<am_onyx|Bro.>>",
      ivy(1, 1, 'hold', 'happy', ry=-0.5, hold={'type': 'sign', 'lines': ['SAY', 'HELLO'], 'w': 1.4, 'h': 1, 'lift': 0, 'posts': False, 'off': [0, -2.3, .6]}, at=[[3.6, 'hold', 'worried'], [6.4, 'facepalm', 'angry']]),
      waffles(-1.2, 1.2, rot=[0, -1.0, 0]), o=HOME(), hud={0: None, 1: H("SHOW IN:", "5 DAYS", bg='#7a4cff', pos='top2')},
      fx=[BRO(2.0, pos=[-1.2, 4.2, 1.2]), BRO(4.3, pos=[-1.2, 4.2, 1.2]), BRO(7.0, text='...Bro.', pos=[-1.2, 4.2, 1.2])], sfx=[[2.0, 'pop', .5], [4.3, 'pop', .5], [7.0, 'sad', .45]],
      cam=cam((0, 4.2, 10), (0, 3, 1), to=(0, 4, 9.2), fov=46), autoShots=False)
st.sc('room', "Day four, I lost it. I yelled, why can't you just be a *normal* dog? Waffles didn't say anything. He just walked to his bed. Not even a *bro.*",
      ivy(1.4, 1, 'point', 'angry', ry=-0.7, at=[[3.4, 'sad', 'sad']]), waffles(-0.4, 1.4, rot=[0, 2.6, 0], to=[-3.6, 0, -1.8], toAt=.35, toEnd=.75, walk=1), P('box', -3.6, 0.15, -1.8, w=2.4, h=.3, d=1.8, color='#c0504d'), P('candle', -2.2, 0, -2.6),
      o=HOME(night=True), hud={1: H("SHOW IN:", "2 DAYS", bg='#7a4cff', pos='top2')}, sfx=[[1.6, 'boom', .6], [6.6, 'sad', .5]],
      fx=[FX('bubble', 1.2, pos=[1.4, 7.4, 1], text='BE NORMAL!', size=34), FX('rain', 0), FX('tint', 0, color='rgba(40,60,140,.6)')],
      cam=cam((0, 4.6, 11), (0.2, 3, 0), to=(0, 4.4, 10), fov=48), autoShots=False)

# ---------------- MENTOR LINE ----------------
st.sc('street', "Grandpa found me on the porch. <<bm_george|Kiddo. You talk so much, you've never heard a single word he's said.>>",
      A('gus', -1.2, 0.6, 'talk', 'smile', ry=0.5), ivy(1.2, 1, 'sit', 'sad', y=0.6, ry=-0.5), P('bench', 1.2, 0, 0.6), P('torch', -3.4, 0, -1),
      o={'time': 'dusk'}, fx=[FX('sparkle', 0.85, on='gus', r=110)],
      cam=cam((0, 4.2, 10.4), (0, 3.2, 0.6), to=(0, 4, 9.4), fov=46), autoShots=False)
st.sc('room', "So for the first time in my life, I shut *up.* And I *listened.*",
      ivy(0.8, 1, 'sit', 'neutral', ry=-0.6, y=0, at=[[2.4, 'sit', 'love']]), waffles(-1.7, 1.3, rot=[0, -0.6, 0]), P('candle', -0.2, 0, 1.8),
      o=HOME(night=True), sfx=[[1.6, 'ding', .4]], cam=cam((0, 3.6, 8.6), (0, 2.4, 1), to=(0, 3.4, 7.8), fov=44), autoShots=False,
      hud={0: H("BROS DECODED:", "0", bg='#1d9a5a'), 1: H("SHOW IN:", "1 DAY", bg='#7a4cff', pos='top2')})
st.sc('room', "Short bro means food. Long bro means the mailman. Bro with a question means, where'd you go? Fourteen different bros. And one I'd never heard. Low. Scary. <<am_onyx|BRO.>>",
      ivy(0.5, 1, 'hold', 'shock', ry=-0.5, hold={'type': 'sign', 'lines': ['BRO DICTIONARY', 'bro = food', 'bro? = where'], 'w': 1.8, 'h': 1.4, 'lift': 0, 'posts': False, 'off': [0, -2.3, .7]}),
      waffles(-1.2, 1, rot=[0, -0.9, 0]), o=HOME(night=True), hud={0: H("BROS DECODED:", "{n}", frm=1, to=14, delay=0.4, dur=6, bg='#1d9a5a')},
      fx=[BRO(1.02, pos=[-1.2, 4.2, 1]), BRO(2.2, text='Brooooo', pos=[-1.2, 4.2, 1]), BRO(4.0, text='Bro?', pos=[-1.2, 4.2, 1]), BRO(9.4, text='BRO.', pos=[-1.2, 4.2, 1]), FX('zoom', 9.3, 0.6)],
      sfx=[[9.4, 'boom', 1]], cam=cam((0, 4, 9), (0, 3, 1), to=(0, 3.8, 8.2), fov=46), autoShots=False)

# ---------------- SHOW NIGHT ----------------
st.sc('stage', "Show night. Duke went first. French poetry. An opera. The crowd lost their *minds.*",
      duke(0, -4, y=1.2), kyle(-2.6, -4.6, 'talk', 'smug', y=1.2, ry=0.4),
      o=SHOW(), hud={0: None, 1: H("LIVE:", "PET SHOW", bg='#e0283a', pos='top2')}, crowd=CR(18, [-11, 11, 8.5, 12.5], 'cheer', layout='rows', ry=BACK, exprs=['joy', 'star']),
      sfx=[[3.6, 'cheer', .8]], fx=[FX('bubble', 1.05, pos=[0, 4.6, -4], text='♪ La donna è mobile ♪', size=30), FX('confetti', 3.4)],
      cam=scam((0, 12, 19), (0, 2.6, -4), to=(0, 10.6, 17), fov=44), autoShots=False)
st.sc('stage', "Then Waffles walked out. And said nothing. Everyone laughed. Kyle laughed the *loudest.*",
      waffles(-4, -4, y=1.2, rot=[0, 0, 0], to=[0, 1.2, -4], toAt=0, toEnd=.4, walk=1), kyle(3.0, -4.6, 'laugh', 'laughcry', y=1.2, ry=-0.5),
      o=SHOW(), crowd=CR(18, [-11, 11, 8.5, 12.5], 'laugh', layout='rows', ry=BACK, exprs=['laughcry', 'laugh']), sfx=[[2.6, 'gasp', .4]],
      cam=scam((0, 12, 19), (0.4, 2.6, -4), to=(0, 10.6, 17), fov=44), autoShots=False)
st.sc('stage', "I wanted to run out and talk for him. Like always. But I didn't. I *waited.*",
      ivy(-6.4, -3, 'idle', 'worried', y=1.2, ry=0.8, at=[[2.6, 'idle', 'neutral']]), waffles(-3.6, -4, y=1.2, rot=[0, -0.6, 0], s=1.1), P('lamp', -5, 1.2, -6),
      o=SHOW(), fx=[FX('vignette', 0)], cam=scam((-4.4, 5.6, 11), (-4.8, 3.6, -3.4), to=(-4.4, 5.4, 10), fov=46), autoShots=False)

# ---------------- THE FLIP ----------------
st.sc('stage', "Then Waffles turned. Looked straight at Kyle. And said the scary one. <<am_onyx|BRO.>>",
      waffles(0.2, -3.6, y=1.2, rot=[0, -0.5, 0]), kyle(3.0, -4.8, 'idle', 'worried', y=1.2, ry=-0.7), duke(4.0, -5.2, y=1.2, rot=[0, -2.4, 0]),
      o=SHOW(), sfx=[[3.8, 'boom', 1]], fx=[BRO(3.9, text='BRO.', pos=[0.2, 5, -3.6]), FX('zoom', 3.8, 0.7)],
      cam=scam((1.8, 4.6, 7.6), (1.8, 3.2, -4.2), to=(1.8, 4.4, 6.6), fov=48), autoShots=False)
st.sc('stage', "The scary bro means: that guy is lying. He ran straight at Kyle and ripped open his jacket. Out fell a *speaker.*",
      waffles(-1, -4, y=1.2, rot=[0, 0, 0], to=[1.8, 1.2, -4], toAt=0, toEnd=.3, walk=1), kyle(3, -4.4, 'shock', 'shock', y=1.2, ry=-0.7),
      P('speaker', 3.2, 3.6, -3.6, to=[3.4, 1.2, -2.8], toAt=.45, toEnd=.6, color='#5ff3ff', i=2), o=SHOW(), shake=0.5,
      sfx=[[1.4, 'slash', .8], [2.8, 'crunch', .8], [3.4, 'gasp', 1]], fx=[FX('speed', 0, 1.4)],
      cam=scam((1.6, 4.4, 6.4), (1.8, 2.8, -4), to=(1.6, 4.2, 5.6), fov=50), autoShots=False)
st.sc('stage', "The speaker was still on. And it said, in Kyle's voice. <<am_puck|Bonjour. I am Duke.>> Duke never talked. Not once. Kyle did. For *three* *years.* Bro got exposed. By a *bro.*",
      P('speaker', 3.4, 1.2, -2.8, color='#5ff3ff', i=3), kyle(2.2, -4.4, 'facepalm', 'worried', y=1.2, ry=-0.3), duke(0, -4.2, y=1.2),
      o=SHOW(), sfx=[[1.8, 'scratch', 1], [7.6, 'boom', .8], [9.6, 'boom', .8]], fx=[FX('bubble', 2.2, pos=[3.4, 3.4, -2.8], text='Bonjour. I am Duke.', size=30)],
      cards=[CARD('3 YEARS', 7.4, sub='OF FAKE PODCASTS', dur=1.4, y=.14)],
      cam=scam((1.6, 12, 19), (1.6, 2.6, -3.6), to=(1.6, 4.4, 6.4), fov=46), autoShots=False, crowd=CR(16, [-11, 11, 8.5, 12.5], 'shock', layout='rows', ry=BACK, exprs=['shock']))
st.sc('stage', "Duke walked over to Waffles. Looked him in the eye. And barked his first real word ever. <<am_fenrir|Woof.>> Waffles said, <<am_onyx|Bro.>>",
      duke(2.6, -4, y=1.2, rot=[0, -2.4, 0], to=[1.2, 1.2, -4], toAt=0, toEnd=.35, walk=1), waffles(-1.2, -4, y=1.2, rot=[0, -0.6, 0]),
      o=SHOW(), sfx=[[5.4, 'pop', .6]], fx=[FX('bubble', 5.4, pos=[1.2, 4.8, -4], text='Woof.', size=34), BRO(6.6, pos=[-1.2, 5, -4]), FX('hearts', 5.8)],
      cam=scam((0, 3.4, 8.4), (0, 2.2, -4), to=(0, 3.2, 7.4), fov=44), autoShots=False)

# ---------------- PAYOFF + BUTTON ----------------
st.sc('stage', "Waffles won. Most honest pet in Blockhaven *history.* And Kyle? He's wearing the shirt now.",
      waffles(0, -4, y=1.2, rot=[0, 0, 0]), P('trophy', 1.4, 1.2, -4.2),
      ivy(-2, -4, 'cheer', 'joy', y=1.2), kyle(3.4, -4.4, 'hold', 'cry', y=1.2, ry=-0.4, hold={'type': 'sign', 'lines': ['MY DOG IS', 'BROKEN'], 'w': 1.6, 'h': 1, 'posts': False, 'lift': 0, 'ink': '#e0283a', 'off': [0, -2.3, .6]}),
      o=SHOW(), crowd=CR(18, [-11, 11, 8.5, 12.5], 'cheer', layout='rows', ry=BACK, exprs=['joy', 'star']), sfx=[[0.4, 'bong', .7], [1, 'cheer', .9]],
      fx=[FX('confetti', 0.2), BRO(0.85, pos=[0, 4.6, -4])], cam=scam((0.4, 12, 19), (3.4, 3.2, -4.4), to=(3.2, 4.6, 5), fov=46), autoShots=False)
st.sc('room', "I still talk a lot. But now I listen first. Which is how I learned bro number fifteen. It means, Ivy. Stop *narrating.* <<am_onyx|Bro.>>",
      ivy(0.8, 1, 'laugh', 'laughcry', ry=-0.4), waffles(-1.2, 1, rot=[0, -1.0, 0], tongue=True), P('trophy', 3.4, 0, -4.6),
      o=HOME(), hud={0: H("BROS DECODED:", "15", bg='#1d9a5a'), 1: None}, sfx=[[7.0, 'boom', .7]], fx=[BRO(7.0, pos=[-1.2, 4.2, 1]), FX('zoom', 6.9, 0.5)],
      cam=cam((0, 4.2, 10), (0, 3, 1), to=(0, 4, 9), fov=46), autoShots=False)

st.save()
