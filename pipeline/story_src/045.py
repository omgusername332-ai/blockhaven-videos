import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('045', 'blue-moon-swap', 'Blue Moon Swap', 'funny', 'Supernatural',
    "He Wished He Was a Dog Under the Blue Moon… It WORKED 🐶🌕😂 #shorts",
    "Milo wished he was a dog so he could skip school. His dog Biscuit wished for... a sandwich. The blue moon got confused. Now Biscuit has a spelling test and Milo has a bath. 🐶\n\nWho would you swap with?",
    "#shorts #blockhaven #supernatural #bodyswap #funny #dog #animation #animatedstory")

def milo(x, z, anim='idle', face='smile', swapped=False, **kw): return A('milo', x, z, anim, face, id='milo', look={'tag': 'BISCUIT', 'badge': None} if swapped else {}, **kw)
def dtag(x, z, s=1.0): return P('nametag', x, 2.75 * s, z + 0.75 * s, text='MILO', s=0.42 * s)
def dog(x, z, rot=0, y=0, **kw): return P('dog', x, y, z, rot=[0, rot - 1.57, 0], tongue=True, **kw)
def think(at, text, x, y, z, size=36): return FX('bubble', at, pos=[x, y, z], text=text, size=size)
HOME = lambda night=False, **o: {'night': night, 'furniture': ['sofa', 'tv', 'lamp', 'frames', 'rug', 'plant'], **o}
KITCH = lambda **o: {'furniture': ['counter', 'fridge', 'clock', 'frames'], 'cakes': False, 'wall': '#e8d8a8', **o}
CLASS = lambda **o: {'furniture': ['desks', 'board', 'clock', 'banner'], 'bannerText': 'SPELLING BEE TODAY', 'wall': '#bfe0ff', **o}
SWAP = {1: H("HOURS SWAPPED:", "0", bg='#7a4cff', pos='top2')}

# ---------- ACT 1: the wish ----------
st.sc('street', "I wished I was a dog so I could skip a spelling test. My dog wished for a *sandwich.* And the moon got... *confused.*",
      milo(-1.2, 1, 'point', 'smug', ry=0.3), dog(1.4, 1.4, rot=-0.5, wag=16), o={'time': 'night', 'shops': shops('BOOKS')}, cards=[CARD('BLUE MOON', 2.6, sub='TONIGHT ONLY', dur=1.8, color='#7fd4ff', y=.14)],
      cam=cam((0, 4.6, 10.4), (0, 3.2, 1), to=(0, 4.4, 9.2), fov=44), autoShots=False,
      fx=[FX('tint', 0, color='rgba(60,120,255,.18)'), FX('sparkle', 1, x=.5, y=.2, r=160)])
st.sc('street', "Grandpa Gus says anything you wish under a blue moon *really* *happens.* I hadn't studied all year. So I looked up and said: I wish I was a *dog.*",
      A('gus', -1.6, 0.6, 'point', 'smile', ry=0.5), milo(1.6, 1, 'idle', 'smug', ry=-0.4), o={'time': 'night', 'shops': shops('BOOKS')},
      fx=[FX('tint', 0, color='rgba(60,120,255,.18)'), FX('bubble', 4.6, pos='milo', text='I wish I was a dog!', size=36)])
st.sc('street', "Next to me, my dog Biscuit stared at the moon too. And what Biscuit wished for was... a *sandwich.*",
      dog(0, 1.4, wag=24, s=1.4), o={'time': 'night', 'shops': shops('BOOKS')}, cam=cam((0.4, 3, 9), (0, 2, 1.4), to=(0.3, 2.9, 8), fov=40), autoShots=False,
      fx=[FX('tint', 0, color='rgba(60,120,255,.18)'), think(1.4, '🥪 ?', 0, 3.8, 1.4, 44)])
st.sc('street', "The moon flashed. *Blue* *lightning.* And the moon got... *very* *confused.*",
      milo(-1.4, 1, 'shock', 'shock', ry=0.4), dog(1.6, 1.4, rot=-0.6), o={'time': 'night', 'shops': shops('BOOKS')},
      fx=[FX('lightning', 0.3, color='rgba(80,160,255,.55)'), FX('flash', 0.4, 0.4, color='#7fd4ff'), FX('burst', 0.6, color='#7fd4ff'), FX('glitch', 1.2, 0.6)])

# ---------- ACT 2: wrong bodies ----------
st.sc('room', "Morning. I opened my eyes. Everything was huge. My nose was wet. And my voice came out as... *WOOF.*",
      dog(0, 1, wag=0, s=1.2), dtag(0, 1, 1.2), o=HOME(), cam=cam((0.4, 3, 8.6), (0, 2, 1), to=(0.3, 2.9, 7.6), fov=40), autoShots=False, hud=SWAP,
      fx=[think(1.8, 'WOOF?!', 0, 3.6, 1, 48), FX('zoom', 1.8, 0.8)])
st.sc('room', "Across the room, MY body was sitting on the floor... scratching its ear *with* *its* *foot.*",
      milo(0, 0, 'sit', 'joy', rx=0.3, swapped=True), o=HOME(), fx=[FX('bubble', 1.6, pos='milo', text='*scratch scratch*', size=34)])
st.sc('room', "Biscuit was in my body. And he was *loving* *it.* He ate cereal straight from the bowl. With my *face.*",
      milo(0, 0.6, 'laugh', 'joy', swapped=True), P('box', 0, 2.6, 2, w=1.6, h=.5, d=1.6, color='#ffffff'), o=KITCH(), hud={1: H("HOURS SWAPPED:", "1", bg='#7a4cff', pos='top2')},
      fx=[FX('bubble', 1.4, pos='milo', text='CHOMP CHOMP', size=38)])
st.sc('room', "Mom walked in. Good morning, sweetie! Biscuit licked her *whole* *face.*",
      A('mom', 1.6, 0.6, 'shock', 'shock', ry=-0.5), milo(-1.4, 0.8, 'cheer', 'joy', ry=0.5, swapped=True), o=KITCH(),
      fx=[FX('hearts', 1.4), FX('bubble', 2.2, pos=[1.6, 7, 0.6], text='MILO?!', size=40)])

# ---------- ACT 3: chaos ----------
st.sc('street', "Biscuit went to school as me. He chased the mail truck. Then a squirrel. Then *another* *squirrel.*",
      milo(-4, 1, 'run', 'joy', to=(8, 1), ry=RIGHT, swapped=True), P('truck', 10, 0, -0.6, color='#3aa7c9', rot=[0, -1.57, 0]), o={'time': 'morning', 'shops': shops('POST OFFICE')},
      hud={0: H("SQUIRRELS CHASED:", "{n}", frm=0, to=14, delay=0.6, bg='#e07a24'), 1: H("HOURS SWAPPED:", "2", bg='#7a4cff', pos='top2')}, fx=[FX('speed', 0.2, 2.4, dir='h')])
st.sc('street', "Meanwhile, I was stuck at home. And Mom said the most terrifying word in the English language. *BATH.*",
      A('mom', 2, 0.4, 'hold', 'smile', ry=-0.5, hold={'type': 'box', 'w': .6, 'h': .4, 'd': .5, 'color': '#ffcd1f', 'off': [0, -2.1, .4]}), dog(-1.4, 1, rot=0.5, s=1.1), dtag(-1.4, 1, 1.1), o={'time': 'morning', 'shops': shops('FLOWERS')},
      cards=[CARD('BATH TIME', 3.2, y=.14, dur=1.6, color='#7fd4ff')], fx=[think(2.4, 'NOOOO!', -1.4, 3.6, 1, 46), FX('zoom', 2.4, 1)])
st.sc('room', "Then the house got quiet. Mom left for work. And I found out what Biscuit does *every* *single* *day.*",
      dog(0, 2.2, rot=BACK, s=1.1), o=HOME(), cam=cam((3.4, 4, 10), (0, 2.6, -1), to=(3, 3.8, 9)), autoShots=False, hud={0: None},
      fx=[FX('vignette', 1.8)])
st.sc('room', "He sits by the window. And waits. One hour. Three hours. *Seven* *hours.* Just staring at the door... *waiting* *for* *me.*",
      dog(0, 2.2, rot=BACK, s=1.1), o=HOME(time='afternoon'), cam=cam((2.8, 3.2, 8.6), (0, 2.4, 1.6), to=(2.2, 3, 7.6), fov=40), autoShots=False,
      hud={0: H("HOURS WAITING:", "{n}", frm=0, to=7, delay=0.6, bg='#3a2a6a')}, fx=[FX('tint', 0, color='rgba(60,80,160,.15)'), FX('vignette', 0)])
st.sc('room', "My little dog heart felt *really* *small.* I never knew Biscuit missed me *that* *much.*",
      dog(0, 1, s=1.2), dtag(0, 1, 1.2), o=HOME(time='golden'), cam=cam((0.4, 3, 8.6), (0, 2, 1), to=(0.3, 2.9, 7.6), fov=40), autoShots=False, fx=[think(1.4, '...', 0, 3.6, 1, 40)])

# ---------- ACT 4: the spelling bee ----------
st.sc('room', "But at school, Biscuit was in *trouble.* The spelling bee. And his only word... was *WOOF.*",
      milo(0, -2, 'idle', 'worried', y=0, swapped=True), o=CLASS(), crowd=CR(12, [-6, 6, 1, 5], 'idle', exprs=['neutral'], ry=BACK),
      hud={0: H("SPELLING BEE:", "ROUND 1", bg='#e0283a')}, fx=[FX('bubble', 2.6, pos='milo', text='W-O-O-F?', size=38)])
st.sc('street', "So I did something no dog has ever done. I opened the back door with my nose... and *ran* *to* *school.*",
      dog(-3, 1, rot=RIGHT, walk=1, wag=24, to=[6, 0, 1], toAt=0.05, toEnd=0.9, s=1.2), o={'time': 'afternoon', 'shops': shops('TOY SHOP')},
      cam=cam((1, 4.4, 17), (1, 2, 1), to=(1, 4.2, 15.6), fov=46), autoShots=False, fx=[FX('speed', 0.2, 3, dir='h')])
st.sc('room', "I hid under the teacher's desk and tapped my paw for every letter. One tap, A. Two taps, B. For the first time all year... I *actually* *had* *to* *know* *them.*",
      milo(1.4, -2.2, 'talk', 'worried', ry=-0.5, swapped=True), dog(-1.4, -3.2, rot=1.9, s=0.9), P('box', -1.4, 2.4, -3.6, w=3.2, h=.3, d=2, color='#a0703a'), o=CLASS(furniture=['board', 'clock', 'banner']),
      cam=cam((-1, 3.4, 9.6), (0, 2.8, -2.6), to=(-0.8, 3.3, 8.8), fov=44), autoShots=False, fx=[think(1.8, 'TAP TAP TAP', -1.6, 3, -3.4, 34)])
st.sc('room', "Last word. *FRIENDSHIP.* Ten letters. I tapped every single one. Biscuit barked them out. *Perfect.*",
      milo(0, -2, 'cheer', 'joy', swapped=True), o=CLASS(), crowd=CR(12, [-6, 6, 1, 5], 'cheer', exprs=['joy'], ry=BACK), hud={0: H("SPELLING BEE:", "WINNER! 🏆", bg='#3ecf6e')},
      fx=[FX('confetti', 0.6), FX('burst', 0.8, color='#ffcd1f'), FX('bubble', 0.2, pos='milo', text='F-R-I-E-N-D-S-H-I-P', size=30)])

# ---------- ACT 5: swap back ----------
st.sc('street', "That night, the blue moon came out one last time. Biscuit hugged me. A real, squeezy *hug.*",
      milo(-1, 1, 'cheer', 'cry', ry=0.5, swapped=True), dog(1, 1.4, rot=-0.8, wag=24), o={'time': 'night', 'shops': shops('BOOKS')},
      fx=[FX('tint', 0, color='rgba(60,120,255,.18)'), FX('hearts', 1)])
st.sc('street', "*FLASH.* I was me. Biscuit was Biscuit. And I hugged him again. Way *tighter.*",
      milo(-1, 1, 'cheer', 'joy', ry=0.5), dog(1, 1.4, rot=-0.8, wag=32), o={'time': 'night', 'shops': shops('BOOKS')}, hud={1: None, 0: H("SWAPPED:", "BACK ✓", bg='#3ecf6e')},
      fx=[FX('flash', 0.1, 0.5, color='#7fd4ff'), FX('burst', 0.3, color='#7fd4ff'), FX('sparkle', 0.8)])
st.sc('street', "Now I walk Biscuit every day after school. Rain or shine. And I study. Every night. With a *very* *good* *tutor.*",
      milo(-6, 1, 'walk', 'happy', to=(4, 1), ry=RIGHT), dog(-3.6, 1.4, rot=RIGHT, walk=1, wag=24, to=[6.4, 0, 1.4], toAt=0, toEnd=1), o={'time': 'sunset', 'shops': shops('BAKERY')},
      fx=[FX('hearts', 2)])
st.sc('street', "Oh, and Biscuit got his sandwich. The moon was just *a* *little* *late.*",
      dog(0, 1.4, wag=32, s=1.4), P('sandwich', 0.2, 2.4, 2.6, scale=1.2), o={'time': 'sunset', 'shops': shops('BAKERY')},
      cam=cam((0.4, 3.2, 9.4), (0, 2.2, 1.6), to=(0.3, 3, 8.4), fov=40), autoShots=False, fx=[FX('sparkle', 0.6, x=.5, y=.6, r=130)],
      cards=[CARD('WISH GRANTED', 1.6, sub='🥪', dur=2, color='#ffcd1f')])

st.save()
