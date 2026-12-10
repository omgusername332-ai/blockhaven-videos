import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('022', 'toy-shop-rules', 'The Night Guard Rules', 'spooky', 'Scary',
    "Night Guard at the Toy Shop: Rule 3… NEVER Count the Dolls 😨 #shorts",
    "$100 a night to guard the Blockhaven toy shop. Five simple rules. Milo broke rule three in the first ten minutes… and he never read the back of the paper. 👀\n\nWould you take the job? Be honest.",
    "#shorts #blockhaven #scary #horrorstory #creepy #rules #animation #animatedstory")

FENN = {'shirt': '#5a3a5a', 'sleeve': '#5a3a5a', 'pants': '#2a2a3a', 'hair': '#cfcfd8', 'hairType': 'short'}
FENNF = {'mustache': '#cfcfd8', 'glasses': True}
def fenn(x, z, anim='idle', expr='smile', **kw): return A('dad', x, z, anim, {'expr': expr, **FENNF}, look=FENN, id='fenn', **kw)
DOLLS = [{'skin': '#f4e6e0', 'shirt': c, 'pants': p, 'hair': h, 'hairType': t} for c, p, h, t in
         [('#ffb3d0', '#c9a6ff', '#e8b030', 'buns'), ('#9fd4ff', '#ffffff', '#3a2a20', 'short'), ('#ffe066', '#ff9ec1', '#c0392b', 'long'),
          ('#c9a6ff', '#9fd4ff', '#1f1a1a', 'bun'), ('#a6e3a1', '#ffd27a', '#8a4a2a', 'spiky'), ('#ffffff', '#ff7ab0', '#e8b030', 'long')]]
SHELF_Y = [0.35, 3.15]
def dolls(n=12, expr='neutral', ry=0, floor=(), creepy=False, guard=False):
    out = []
    for i in range(n):
        row, col = divmod(i, 6)
        x = -5 + col * 2
        if row < 2: pos = (x, SHELF_Y[row], -5.1)
        else: pos = floor[i - 12] if i - 12 < len(floor) else (x, 0, -2)
        look = dict(DOLLS[(i * 5 + row) % 6])
        if guard and i == 6: look.update({'cap': '#2b3a7a', 'capLogo': '#ffcd1f', 'shirt': '#2b3a7a'})
        out.append(A('kid', pos[0], pos[2], 'still', 'creepy' if creepy else expr, y=pos[1], ry=ry if callable(ry) is False else ry(pos), scale=.5, look=look, noClose=True))
    return out
SHOP = {'night': True, 'furniture': ['string', 'banner', 'plant', 'rug'], 'bannerText': 'TOY SHOP', 'wall': '#e8d0ff', 'bare': True}
SHELVES = [P('toyshelf', 0, 0, -5.4), P('door', -7.8, 2.2, 1, rot=[0, 1.57, 0])]
def T(t): return {0: H("TIME:", t, bg='#1d1630')}
def PAPER(lines, at=0, frm=None, **kw):
    f = FX('paper', at, title='NIGHT GUARD RULES', lines=lines, y=.15, **kw)
    if frm is not None: f['from'] = frm
    return f
RULES = ['1. Lock the door at 9.', '2. Music box plays? Wind it back.', '3. Never count the dolls.', '4. After midnight, open for NO ONE.', '5. Never leave before 6 AM.']

# ---------- ACT 1 ----------
st.sc('street', "The sign in the toy shop window said: Night guard wanted. One hundred dollars a night. *No* *questions.*",
      A('milo', 0, 1, 'idle', 'star'), o={'shops': shops('TOY SHOP'), 'time': 'dusk'},
      props=[P('sign', 0, 0, -5.4, lines=['NIGHT GUARD WANTED', '$100 A NIGHT'], w=4.4, h=1.6, lift=1.2, posts=False, bg='#fff6dc', ink='#d9364a')],
      cam=cam((0, 3, 12), (0, 3.2, -5), to=(0, 3.4, 9)), cam2=cam((0, 2.6, 6.5), (0, 3.3, -5.4), fov=36))
st.sc('room', "The owner, Mr. Fenn, hired Milo in four seconds. He handed him a sheet of paper... and left without looking at the *shelves.*",
      fenn(-1.6, 1, 'talk'), A('milo', 1.8, 1.2, 'idle', 'happy', ry=-0.5), *dolls(12), props=SHELVES + [P('letter', -0.3, 3.4, 1.6)], o=SHOP)
st.sc('room', "There were five rules. Lock the door at nine. And if the music box plays... *wind* *it* *back.*",
      A('milo', 0, 1, 'idle', 'worried'), *dolls(12), props=SHELVES, o=SHOP, autoShots=False,
      cam=cam((0, 4.6, 6.4), (0, 5.6, 1), to=(0, 4.5, 5.4)), fx=[PAPER(RULES[:2], 0.05, every=1.8)])
st.sc('room', "Never count the dolls. After midnight, open the door for no one. And never leave before *six.*",
      A('milo', 0, 1, 'idle', 'scared'), *dolls(12), props=SHELVES, o=SHOP, autoShots=False,
      cam=cam((0, 4.6, 6.4), (0, 5.6, 1), to=(0, 4.5, 5.4)), fx=[PAPER(RULES, 0, frm=2, every=1.7)])

# ---------- ACT 2: night one ----------
st.sc('room', "Nine o'clock. Milo locked the door. Every doll in the shop stared at him from the *shelves.*",
      A('milo', -6.4, 1, 'idle', 'worried', ry=-1.4, at=[[2.6, 'idle', 'scared']]), *dolls(12), props=SHELVES, o=SHOP,
      cam=cam((2, 5, 11), (-2, 3, -3), to=(1.4, 4.6, 9)), cam2=cam((0, 3, 1), (0, 2.4, -5), fov=46), hud=T('9:00 PM'), fx=[FX('vignette', 0)])
st.sc('room', "He tried not to look. But his brain did it on its own. One. Two. Three. Four...",
      A('milo', 0, 1.6, 'idle', 'shock', ry=BACK), *dolls(12), props=SHELVES, o=SHOP, autoShots=False,
      cam=cam((0, 4.6, 2.5), (0, 3.2, -5), to=(0, 4.4, 1.2), fov=50), hud={1: H("DOLLS:", "{n}", frm=0, to=12, count=3.6, delay=1.2, bg='#d9364a', pos='top2')})
st.sc('room', "Twelve dolls. He'd broken rule three. And when he counted again... there were *thirteen.*",
      A('milo', 0, 1.6, 'idle', 'scared'), *dolls(13, floor=[(3, 0, -2.6)]), props=SHELVES, o=SHOP,
      hud={1: H("DOLLS:", "{n}", frm=12, to=13, count=.3, delay=3.6, bg='#d9364a', pos='top2'), 2: H("RULES BROKEN:", "1/5", at=0.35, bg='#1d1630', pos='tl2')},
      fx=[FX('glitch', 0.75, 0.6), FX('vignette', 0)])
st.sc('room', "At one A.M., the music box started playing. All by *itself.*",
      A('milo', 2.6, 1.6, 'scared', 'scared', ry=-0.6), *dolls(13, floor=[(3, 0, -2.6)]), props=SHELVES + [P('box', 0, 1.1, 2.1, w=1.6, h=2.2, d=1.2, color='#8a5a36'), P('musicbox', 0, 2.2, 2.1, spin=2), P('glow', 0, 3.1, 2.1, r=.12, color='#ffb3d0', i=6)],
      o=SHOP, hud=T('1:00 AM'), cam=cam((3.5, 4.4, 8), (0.8, 2.8, 2), to=(3, 4.2, 6.8)), autoShots=False, fx=[FX('vignette', 0)])
st.sc('room', "He wound it back with shaking hands. The music stopped. And every doll's head... was turned toward *him.*",
      A('milo', 2.6, 3.2, 'idle', 'scared', ry=BACK), *dolls(13, floor=[(3, 0, -2.6)], creepy=True, ry=lambda p: 3.14 * 0 + (0.4 - p[0]) * .12),
      props=SHELVES + [P('box', 0, 1.1, 2.1, w=1.6, h=2.2, d=1.2, color='#8a5a36'), P('musicbox', 0, 2.2, 2.1)], o=SHOP, autoShots=False,
      cam=cam((0.6, 5, 6.5), (0, 2.6, -4), to=(0.6, 4.4, 5)), fx=[FX('flash', 0.62, 0.2, color='#ff0030'), FX('vignette', 0)])

# ---------- ACT 3: the knock ----------
st.sc('room', "Three A.M. Knock. Knock. Knock. Milo, sweetie! It's Mom! I brought you *dinner!*",
      A('milo', -1.5, -1, 'idle', 'happy', ry=-1.2), *dolls(13, floor=[(3, 0, -2.6)]), props=SHELVES,
      o=SHOP, hud=T('3:00 AM'), fx=[FX('bubble', 0.38, pos=[-7.6, 4.6, 1], text="MILO, SWEETIE!\nIT'S MOM!", size=36)],
      cam=cam((0, 4.4, 9), (-5, 3.4, 0.5), to=(-0.6, 4.2, 7.4)), shake=0.4)
st.sc('room', "His hand was on the lock... when his phone buzzed. It was Mom. Calling from *home.*",
      A('milo', -6.2, 1, 'shock', 'shock', ry=-1.2), *dolls(13, floor=[(3, 0, -2.6)]), props=SHELVES + [P('phone', -5.5, 3.4, 1.8, screen='#3ecf6e', rot=[0, -0.6, 0])],
      o=SHOP, cards=[CARD('INCOMING CALL: MOM', 0.4, dur=2.2, color='#3ecf6e', y=.3)], fx=[FX('ring', 0.4, 1.6, pos=[-5.5, 3.4, 1.8])])
st.sc('room', "Honey? Why are you calling so late? I'm in *bed.*",
      A('mom', -4.5, 0, 'sleep', 'sleep', y=1.55, talk=[0, 3]), o={'night': True, 'furniture': ['bed', 'lamp', 'plant', 'frames'], 'blanket': '#3aa7c9', 'wall': '#bfd8ff'},
      cam=cam((-4.5, 8.2, -1.6), (-4.5, 2, -4.4), to=(-4.5, 7.4, -2.2), fov=40), autoShots=False, props=[P('phone', -3.6, 2.4, -4.2, rot=[-1.2, 0, 0])])
st.sc('room', "Milo backed away from the door. The knocking stopped. Then a tiny voice whispered through the keyhole. *You* *counted* *us.*",
      A('milo', 2, 3, 'scared', 'scared', ry=-1.2, to=(3, 4.2)), *dolls(13, floor=[(3, 0, -2.6)]), props=SHELVES,
      o=SHOP, fx=[FX('bubble', 0.72, pos=[-7.6, 4, 1], text='you counted us.', size=34, color='#d9364a'), FX('tint', 0.7, color='#ff0030', s=.18), FX('vignette', 0)],
      hud={2: H("RULES BROKEN:", "1/5", bg='#1d1630', pos='tl2')}, cam=cam((7, 4.6, 11), (-1.5, 3.4, 1.5), to=(6.4, 4.4, 9.6), fov=44), autoShots=False)

# ---------- ACT 4: escalation ----------
st.sc('room', "And the dolls were getting closer. Fourteen. Fifteen. Every time he blinked... *one* *more.*",
      A('milo', 0, 3.4, 'scared', 'scared'), *dolls(15, floor=[(3, 0, -2.6), (-2.4, 0, -0.6), (1.6, 0, 0.2)], creepy=True),
      props=SHELVES, o=SHOP, hud={0: H("TIME:", "4:44 AM", bg='#1d1630'), 1: H("DOLLS:", "{n}", frm=13, to=15, count=2.4, delay=1.4, bg='#d9364a', pos='top2')},
      fx=[FX('glitch', 0.45, 0.4), FX('glitch', 0.8, 0.4), FX('vignette', 0)], cam=cam((0, 5.6, 10.5), (0, 2.4, -1), to=(0, 5, 8.6)))
st.sc('room', "Five fifty-nine. The whole shop was shaking. Tiny hands tapping on the counter. Tap. Tap. *Tap.*",
      A('milo', -1.5, 3.2, 'scared', 'cry', ry=0.3), *dolls(15, floor=[(3, 0, -2.6), (-2.4, 0, -0.6), (1.6, 0, 0.2)], creepy=True),
      props=SHELVES, o=SHOP, shake=99, hud={0: H("TIME:", "5:59 AM", bg='#d9364a')}, fx=[FX('lightning', 0), FX('vignette', 0)],
      cam=cam((1, 4.6, 10), (-0.6, 2.6, -1.5), to=(0.8, 4.4, 8.6)))
st.sc('room', "Six o'clock. The sun came up. And every doll was back on its shelf, like nothing had *happened.*",
      A('milo', 0, 2.4, 'idle', 'dizzy'), *dolls(12), props=SHELVES, o={**SHOP, 'night': False, 'time': 'night', 'toTime': 'morning', 'timeEnd': .5},
      hud={0: H("TIME:", "6:00 AM", bg='#3ecf6e'), 1: H("DOLLS:", "12", bg='#d9364a', pos='top2')}, fx=[FX('flash', 0, 0.6, color='#fff2c0')])

# ---------- ACT 5: twist ----------
st.sc('room', "Mr. Fenn walked in, smiling. You made it! he said. The last guard *didn't.*",
      fenn(-3, 1, 'talk', 'smile', ry=0.8), A('milo', 1.4, 1.6, 'idle', 'worried', ry=-0.6), *dolls(12), props=SHELVES, o={**SHOP, 'night': False}, hud={1: None, 2: None, 0: None})
st.sc('room', "Where is he? Milo asked. Mr. Fenn didn't answer. He just pointed at the top *shelf.*",
      fenn(-3, 1, 'point', 'evil', ry=-0.3), A('milo', 1.4, 1.6, 'shock', 'shock', ry=BACK), *dolls(12, guard=True), props=SHELVES, o={**SHOP, 'night': False},
      shots=[{'at': 0, 'cam': cam((0, 5, 10), (-1, 3, -2), to=(0, 4.8, 8.6))}, {'at': 0.55, 'cam': cam((-5, 5.6, -1.2), (-5, 5.2, -5.1), to=(-5, 5.5, -1.8), fov=36)}],
      fx=[FX('zoom', 0.55, 1.2)])
st.sc('street', "Milo ran outside. And on the back of the paper... there was a rule he'd never *seen.*",
      A('milo', 0, 1, 'idle', 'scared'), o={'shops': shops('TOY SHOP'), 'time': 'morning'}, props=[P('letter', 0, 3.2, 1.8)],
      fx=[PAPER(['6. Count the dolls once...', '   you work here FOREVER.'], 0.5, every=1.6, hl=[0, 1])])
st.sc('street', "In the shop window, Mr. Fenn waved goodbye. See you *tonight,* Milo.",
      A('milo', 0, 1.8, 'idle', 'cry', ry=0.2, scale=1, scaleTo=.6, scaleAt=2.2), fenn(0, -5, 'wave', 'evil', ry=0),
      *[A('kid', x, -5.2, 'wave', 'creepy', scale=.5, look=DOLLS[i % 6], noClose=True) for i, x in enumerate([-3, -2, 2, 3])],
      o={'shops': shops('TOY SHOP'), 'time': 'morning'}, shots=[{'at': 0, 'cam': cam((0, 4, 11), (0, 3, -3), to=(0, 3.8, 9))}, {'at': 0.5, 'cam': cam((0, 3.2, 7), (0, 2.4, 1.8), to=(0, 2.8, 6), fov=42)}],
      fx=[FX('glitch', 0.5, 0.5), FX('vignette', 0)], cards=[CARD('NIGHT 2', 0.7, dur=2, color='#d9364a')])

st.save()
