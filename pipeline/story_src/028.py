import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('028', 'biscuit-mayor', 'Biscuit for Mayor', 'funny', 'Funny',
    "A Dog Ran for Mayor as a Joke… The Results Were NOT a Joke 🐶🗳️ #shorts",
    "Mayor Grumble ran unopposed for 20 years. Then Milo collected 10 signatures for Grandpa Gus's dog, Biscuit. The debate. The campaign. The final vote count. 😂🐶\n\nWould you vote for Biscuit?",
    "#shorts #blockhaven #funny #dog #comedy #animation #animatedstory #storytime")

MAYOR = {'shirt': '#2b3a7a', 'sleeve': '#2b3a7a', 'hair': '#cfcfd8', 'hairType': 'short', 'pants': '#2a2a3a'}
def grumble(x, z, anim='idle', expr='angry', **kw): return A('dad', x, z, anim, {'expr': expr, 'mustache': '#cfcfd8', 'glasses': True}, look=MAYOR, id='grumble', **kw)
FACE = [0, -1.57, 0]
def dog(x, y, z, rot=FACE, **kw): return P('dog', x, y, z, rot=rot, tongue=True, **kw)
def POSTER(x, z, lines, bg, ink='#ffffff', lift=2.2, ry=0, **kw): return P('sign', x, 0, z, lines=lines, w=2.4, h=3, lift=lift, bg=bg, ink=ink, border='#ffffff', frame='#555566', rot=[0, ry, 0], **kw)
def POLL(g, b, frm=None, to=None, **kw):
    if frm is None: return {0: H("GRUMBLE:", f"{g}%", bg='#2b3a7a'), 1: H("BISCUIT:", f"{b}%", bg='#e0a050', pos='top2')}
    return {0: H("GRUMBLE:", "{n}%", frm=100 - frm, to=100 - to, bg='#2b3a7a', **kw), 1: H("BISCUIT:", "{n}%", frm=frm, to=to, bg='#e0a050', pos='top2', **kw)}
STAGE = {'banner': 'MAYOR DEBATE', 'seats': True}

# ---------- ACT 1 ----------
st.sc('street', "Mayor Grumble had been mayor of Blockhaven for twenty years. Nobody ever ran against him. Nobody *dared.*",
      grumble(0, 0.8, 'idle', 'angry'), POSTER(-4, -2.4, ['VOTE', 'GRUMBLE'], '#2b3a7a'), POSTER(4, -2.4, ['NO', 'CHANGES'], '#2b3a7a'),
      o={'shops': shops('POST OFFICE')}, hud={0: H("CANDIDATES:", "1", bg='#2b3a7a')})
st.sc('street', "The rules said anyone could run. You just needed ten signatures. So Milo had an idea. A *terrible* idea.",
      A('milo', -1.4, 0.8, 'talk', 'evil', ry=0.4), A('gus', 2, 1, 'idle', 'shock', ry=-0.5), dog(0.4, 0, 2.2, s=.8), o={'shops': shops('BAKERY')},
      props=[P('letter', -1.4, 3.2, 1.8)], fx=[FX('sparkle', 0.5, on='milo')])
st.sc('street', "One hour later, Grandpa Gus's dog Biscuit was officially running for *mayor.*",
      dog(0, 0, 1, s=1.2, hat='#d9364a'), A('gus', -2.6, 0.6, 'facepalm', 'laughcry', ry=0.5), o={'shops': shops('BAKERY')},
      hud={0: H("CANDIDATES:", "{n}", frm=1, to=2, delay=2, bg='#e0a050')}, cards=[CARD('BISCUIT FOR MAYOR', 0.45, dur=2, color='#ffcd1f')],
      fx=[FX('confetti', 0.45)], cam=cam((0, 3, 9), (0, 2.2, 1), to=(0, 2.8, 7), fov=42), autoShots=False)
st.sc('street', "The first poll came out. Grumble ninety-nine percent. Biscuit... *one.*",
      grumble(-2, 0.8, 'laugh', 'smug'), dog(2, 0, 1.4, s=1.1), o={'shops': shops('POST OFFICE')}, hud=POLL(99, 1),
      props=[POSTER(-4.5, -2.4, ['VOTE', 'GRUMBLE'], '#2b3a7a'), POSTER(4.5, -2.4, ['VOTE', 'BISCUIT'], '#e0a050')])

# ---------- ACT 2: campaign ----------
st.sc('stage', "Then came the big debate. Mayor Grumble spoke for forty-five minutes. About *parking.*",
      grumble(-2.4, -5, 'talk', 'neutral', y=1.2), dog(2.4, 1.2, -5, s=1.1), P('box', -2.4, 1.2 + .9, -4, w=1.6, h=1.8, d=.8, color='#8a5a36'),
      o=STAGE, crowd=CR(22, [-11, 11, 3.2, 11], 'sad', layout='rows', ry=BACK, exprs=['sleep', 'neutral']), hud=POLL(99, 1),
      fx=[FX('bubble', 0.2, on='grumble', text='...AND SECTION 4B OF\nTHE PARKING CODE...', dur=3)], cards=[CARD('THE DEBATE', 0, dur=1.2)])
st.sc('stage', "The crowd fell asleep. Then Biscuit stood up... and *sneezed.*",
      dog(2.4, 1.2, -5, s=1.1), o=STAGE, crowd=CR(22, [-11, 11, 3.2, 11], 'sad', layout='rows', ry=BACK, exprs=['sleep']),
      props=[I('zzz', -4, 5, 4, at=0.1), I('zzz', 3, 5, 6, at=0.2), I('!', 2.4, 5, -5, at=0.75)], cam=cam((2.4, 4, 2), (2.4, 2.6, -5), to=(2.4, 3.4, -0.6), fov=40),
      autoShots=False, fx=[FX('flash', 0.78, 0.2), FX('bubble', 0.78, pos=[2.4, 3.6, -5], text='ACHOO!', size=48)], shake=0)
st.sc('stage', "The whole room went *wild.* Best speech of the night.",
      dog(2.4, 1.2, -5, s=1.1, wag=24), grumble(-2.4, -5, 'facepalm', 'angry', y=1.2), o=STAGE, crowd=CR(22, [-11, 11, 3.2, 11], 'cheer', layout='rows', ry=BACK, exprs=['laughcry', 'joy']),
      fx=[FX('confetti', 0)], hud=POLL(0, 0, 1, 50, count=2.4, delay=.6), cam=cam((0, 11, 21), (0, 2, -5), to=(0, 10, 18)))
st.sc('street', "Biscuit's campaign was simple. He fetched every newspaper on Maple Street. Every. Single. *Morning.*",
      dog(-4, 0, 1, rot=[0, 0, 0], s=1, to=[4, 0, 1], walk=1), *[P('letter', -3.6 + i * 2, 0.15, 1.6 + (i % 2) * .4, rot=[-1.57, 0, 0.3]) for i in range(5)],
      o={'time': 'morning'}, crowd=CR(8, [-12, 12, -2.6, -1], 'cheer', exprs=['love', 'happy'], lookAt=[0, 1]), hud=POLL(0, 0, 50, 62, count=2, delay=1.2),
      cam=cam((0, 4, 15), (0, 2, 1), to=(0, 3.8, 13.6)), autoShots=False, fx=[FX('speed', 0, dir='h', n=20)])
st.sc('park', "He found Mrs. Rosa's lost cat. He stopped a toddler from eating a crayon. He gave out *fourteen* *hundred* high fives.",
      dog(0, 0, 1, s=1.1), A('kid', 2.4, 1.2, 'cheer', 'joy', scale=.7, ry=-0.7, look={'shirt': '#ffcd1f'}, noClose=True), A('mom', -2.6, 0.8, 'idle', 'love', ry=0.6, look={'shirt': '#ffffff', 'hairType': 'bun', 'hair': '#5a3a24'}),
      hud={**POLL(0, 0, 62, 80, count=2, delay=1.2), 2: H("HIGH FIVES:", "{n}", frm=0, to=1400, count=3, delay=1, bg='#ff5fa2', pos='tl2')}, fx=[FX('hearts', 0.2, x=.5, y=.55, r=220)])

# ---------- ACT 3: dirty trick ----------
st.sc('street', "Mayor Grumble panicked. He hung a giant poster: *Biscuit* *can't* *even* *read.*",
      grumble(-2.4, 0.8, 'point', 'evil', ry=0.4), POSTER(1.6, -2, ['BISCUIT', "CAN'T", 'READ'], '#d9364a', lift=1.6),
      o={'shops': shops('PIZZA')}, hud={2: None, **POLL(80, 20)})
st.sc('street', "Biscuit walked up to the poster. Sniffed it. And then... he lifted one *leg.*",
      dog(0.4, 0, 0.2, rot=[0, 0, 0], s=1.1), POSTER(1.6, -2, ['BISCUIT', "CAN'T", 'READ'], '#d9364a', lift=1.6),
      crowd=CR(14, [-12, 12, -1, 4], 'laugh', lookAt=[1, -1], exprs=['laughcry', 'joy']), o={'shops': shops('PIZZA')},
      fx=[FX('glitch', 0.7, 0.3)], cards=[CARD('[CENSORED]', 0.72, dur=1.6, color='#ff3b3b', tilt=-.12)])
st.sc('street', "The poster had to be replaced. Grumble's poll numbers dropped to *eight* *percent.*",
      grumble(0, 0.8, 'sad', 'cry'), o={'shops': shops('PIZZA')}, hud=POLL(0, 0, 80, 92, count=2, delay=1.4), fx=[FX('tint', 0, color='#3a4aff', s=.14)])

# ---------- ACT 4: election ----------
st.sc('room', "Election night. The whole town packed into the library to watch the *count.*",
      P('box', 0, 2, -2.4, w=2, h=1.6, d=1.6, color='#3a8bff'), P('sign', 0, 0, -2.4, lines=['VOTES'], w=1.6, h=.5, lift=3.1, bg='#ffffff', ink='#3a8bff', posts=False),
      crowd=CR(16, [-7, 7, 0.5, 5], 'idle', ry=BACK, exprs=['worried']), o={'night': True, 'furniture': ['shelf', 'banner', 'lamp', 'plant'], 'bannerText': 'ELECTION NIGHT'},
      hud={0: H("GRUMBLE:", "0", bg='#2b3a7a'), 1: H("BISCUIT:", "0", bg='#e0a050', pos='top2')}, cam=cam((0, 9, 12), (0, 2.4, -2.4), to=(0, 8.4, 10)))
st.sc('room', "Biscuit, one. Biscuit, two. Biscuit, three hundred. Biscuit, *one* *thousand.*",
      grumble(-3, 1, 'shock', 'shock', ry=0.6), dog(2.4, 0, 1.4, s=1, wag=24), o={'night': True, 'furniture': ['shelf', 'banner', 'lamp', 'plant'], 'bannerText': 'ELECTION NIGHT'},
      hud={0: H("GRUMBLE:", "0", bg='#2b3a7a'), 1: H("BISCUIT:", "{n}", frm=0, to=1000, count=4.6, delay=.2, bg='#e0a050', pos='top2', size=50)}, fx=[FX('zoom', 0.3)])
st.sc('room', "Final count. Biscuit, one thousand two hundred and three. Grumble... one. His own.",
      grumble(0, 1, 'sad', 'cry'), o={'night': True, 'furniture': ['shelf', 'banner', 'lamp', 'plant'], 'bannerText': 'ELECTION NIGHT'},
      hud={0: H("GRUMBLE:", "{n}", frm=0, to=1, delay=3.4, bg='#2b3a7a'), 1: H("BISCUIT:", "{n}", frm=1000, to=1203, count=2, delay=.4, bg='#e0a050', pos='top2', size=50)})
st.sc('room', "Biscuit was the new mayor of Blockhaven. The crowd chanted his name until *midnight.*",
      dog(0, 0, 1, s=1.2, hat='#2b3a7a', wag=26), P('rays', 0, 2.4, 0.4, s=12), crowd=CR(18, [-7, 7, -1, 5], 'cheer', lookAt=[0, 1], exprs=['star', 'joy', 'love'], clearW=2.2),
      o={'night': True, 'furniture': ['shelf', 'banner', 'lamp', 'plant', 'string'], 'bannerText': 'MAYOR BISCUIT'}, fx=[FX('confetti', 0), FX('burst', 0.2, x=.5, y=.6)],
      cam=cam((0, 3.4, 9), (0, 2.6, 1), to=(0, 3.2, 7.4), fov=42), autoShots=False, cards=[CARD('MAYOR BISCUIT', 0.3, dur=2.2, color='#ffcd1f')])

# ---------- ACT 5: payoff ----------
st.sc('park', "Grumble sat alone on a bench. Then Biscuit walked over... and put his head on Grumble's *knee.*",
      grumble(-1, -2.2, 'sit', 'sad', y=0.2), P('bench', -1, 0, -2.7), dog(1.4, 0, -0.8, rot=[0, 2.6, 0], s=1), o={'time': 'sunset'},
      cam=cam((0, 3.6, 7), (0, 2.8, -1.6), to=(0, 3.4, 5.8), fov=42), autoShots=False, fx=[FX('hearts', 0.6, x=.5, y=.5, r=160)])
st.sc('park', "Honestly? Grumble whispered. I've been tired for twenty years. I just never had anyone to hand it *to.*",
      grumble(-1, -2.2, 'sit', 'cry', y=0.2, talk=[0, 5]), P('bench', -1, 0, -2.7), dog(1.4, 0, -0.8, rot=[0, 2.6, 0], s=1), o={'time': 'sunset'})
st.sc('park', "Mayor Biscuit's first law? Mandatory nap day. Signed with one *paw.*",
      grumble(-1.8, -2.2, 'sit', 'sleep', y=0.2), P('bench', -1, 0, -2.7), dog(0.4, 1.4, -2.5, rot=[0, -1.57, 0], s=.8, wag=4), o={'time': 'golden'},
      props=[I('zzz', -1.5, 3.8, -2, at=0.2), P('sign', 3.4, 0, -2.8, lines=['LAW #1', 'NAP DAY'], w=2.2, h=1.6, lift=1.4, bg='#fff6dc', ink='#1d1630')],
      cam=cam((0.4, 4, 6), (0, 2, -2.4), to=(0.4, 3.6, 4.8), fov=42), autoShots=False, hud={0: H("APPROVAL:", "{n}%", frm=0, to=100, count=2, delay=1.4, bg='#3ecf6e'), 1: None})

st.save()
