import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('039', 'biscuit-missing', 'Where Biscuit Went', 'warm', 'Heartwarming',
    "Grandpa's Dog Went Missing… The Whole Town Searched All Night 🐶🥹 #shorts",
    "Biscuit had never left Grandpa Gus's side. Not once in 11 years. Then one morning, he was gone. 500 posters, 200 searchers, and a place nobody thought to look. 💛🐶\n\nWhat's the smartest thing your pet ever did?",
    "#shorts #blockhaven #heartwarming #dog #wholesome #animation #animatedstory #storytime")

FACE = [0, -1.57, 0]
def biscuit(x, z, rot=FACE, **kw): return P('dog', x, 0, z, rot=rot, tongue=True, **kw)
def H2(label, v, bg, slot, frm=None, to=None, **kw):
    pos = ['top', 'top2', 'top3'][slot]
    if frm is not None: return {slot: H(label, v, frm=frm, to=to, bg=bg, pos=pos, **kw)}
    return {slot: H(label, v, bg=bg, pos=pos, **kw)}
POSTER = lambda x, z, ry=0: P('sign', x, 0, z, lines=['LOST DOG', 'BISCUIT'], w=1.4, h=1.6, lift=2.4, bg='#ffffff', ink='#d9364a', border='#d9364a', frame='#8a5a36', rot=[0, ry, 0])
JUNE_BENCH = [P('bench', 0, 0, -3), P('sign', 0, 0, -3.5, lines=['FOR JUNE', 'WHO HEARD EVERYTHING'], w=2.8, h=.7, lift=3.4, posts=False, bg='#c9a040', ink='#3a2a10', border='#8a6a20', frame='#8a6a20')]

# ---------- ACT 1 ----------
st.sc('park', "For eleven years, Biscuit never left Grandpa Gus's side. Not at the bakery. Not at the bench. Not *once.*",
      A('gus', -1.4, -2.4, 'sit', 'joy', y=0.2), P('bench', -1.4, 0, -2.9), biscuit(1, -1.4, rot=[0, -2.4, 0], wag=20), o={'time': 'morning'},
      hud=H2("DAYS TOGETHER:", "{n}", '#ffb020', 0, 3000, 4015, count=2.4, delay=1))
st.sc('room', "Then one Tuesday morning, Gus woke up... and Biscuit's bed was *empty.*",
      A('gus', -2, 1, 'idle', 'shock', ry=0.5), P('box', 2, 0.3, 0.6, w=2.4, h=.6, d=1.8, color='#ff9ec1'), o={'furniture': ['bed', 'lamp', 'frames', 'plant'], 'blanket': '#3e9b6a', 'bedX': -4.5, 'wall': '#e8e0d0'},
      cards=[CARD('TUESDAY', 0, dur=1.2)], fx=[FX('zoom', 0.6, 1)])
st.sc('street', "The gate was open. Gus searched every street until his knees *hurt.* Biscuit? *Biscuit?*",
      A('gus', -4, 0.8, 'walk', 'cry', ry=1.57, to=(3, 0.8)), o={'shops': shops('BAKERY'), 'time': 'afternoon'}, hud=H2("HOURS MISSING:", "{n}", '#d9364a', 0, 1, 6, count=3, delay=.6),
      fx=[FX('bubble', 0.5, on='gus', text='BISCUIT?!')])

# ---------- ACT 2: the town ----------
st.sc('street', "By lunch, Milo and Pia had printed five hundred posters. By dinner, every pole in Blockhaven had *one.*",
      A('milo', -2, 0.6, 'walk', 'angry', ry=1.57, to=(1, 0.6)), A('pia', 2.6, 0.8, 'idle', 'worried', ry=-0.4), *[POSTER(x, -1.2) for x in [-6, 6, -18, 18]],
      o={'shops': shops('POST OFFICE'), 'time': 'golden'}, hud=H2("POSTERS:", "{n}", '#3a8bff', 1, 0, 500, count=3, delay=.4))
st.sc('street', "The baker closed early to help. So did the ice cream shop. The mail lady checked every *yard.*",
      crowd=CR(18, [-12, 12, -2.6, 4], 'walk', ry=1.57, to=[3, 0], exprs=['worried', 'neutral']), o={'shops': shops('ICE CREAM'), 'time': 'sunset'},
      hud=H2("SEARCHERS:", "{n}", '#3ecf6e', 2, 0, 200, count=3, delay=.4), cam=cam((0, 8, 18), (0, 2, 0), to=(0, 7, 15)))
st.sc('forest', "At night they searched the woods with flashlights. Two hundred people. Calling one *name.*",
      crowd=CR(16, [-8, 8, -4, 4], 'walk', ry=3.14, to=[0, -4], exprs=['worried'], clear=False), *[P('glow', -6 + i * 2.4, 3, -2 + (i % 3), r=.15, color='#fff6c8', i=8) for i in range(6)],
      o={'time': 'night'}, fx=[FX('vignette', 0), FX('bubble', 0.5, pos=[0, 7, -3], text='BISCUIT!!')], cam=cam((0, 5, 12), (0, 3, -4), to=(0, 4.8, 10)), hud=H2("HOURS MISSING:", "14", '#d9364a', 0))
st.sc('room', "Gus sat by the window all night, holding Biscuit's old red collar. He didn't sleep. Not for a *second.*",
      A('gus', 0, 1, 'sit', 'cry', y=0.3), P('box', 0.6, 2.9, 1.8, w=.6, h=.15, d=.6, color='#e0283a'), o={'night': True, 'furniture': ['sofa', 'lamp', 'frames', 'plant'], 'sofaZ': 0.6, 'wall': '#d8d0c0'},
      fx=[FX('vignette', 0)], hud={1: None, 2: None})

# ---------- ACT 3: twist ----------
st.sc('room', "At dawn, Pia saw something on Gus's kitchen calendar. One date, circled in red. *December* *tenth.*",
      A('pia', -1, 1.2, 'idle', 'shock'), P('sign', 1.6, 0, -5.4, lines=['DEC 10', "JUNE'S BIRTHDAY"], w=2.8, h=2, lift=3.4, posts=False, bg='#ffffff', ink='#d9364a'),
      o={'furniture': ['counter', 'fridge', 'plant'], 'counterZ': -3.4, 'cakes': False, 'wall': '#fff1c9', 'time': 'morning'}, fx=[FX('ring', 0.6, 1.4, x=.62, y=.32, color='#d9364a')])
st.sc('room', "June. Gus's wife. She passed away three years ago. And today... was her *birthday.*",
      A('gus', 0, 1, 'sad', 'cry'), o={'furniture': ['frames', 'lamp', 'plant'], 'wall': '#d8d0c0', 'time': 'morning'}, fx=[FX('vignette', 0.3)])
st.sc('park', "Pia ran. All the way to the far end of the park. To the little bench with the gold plaque. *June's* *bench.*",
      A('pia', -6, 4, 'run', 'worried', ry=0.8, to=(-1.6, 0.6)), *JUNE_BENCH, o={'time': 'morning', 'pathX': -14, 'lamps': False, 'benches': False}, fx=[FX('speed', 0, dir='h', n=20)],
      cam=cam((4, 4.4, 9), (-1, 2.6, -2), to=(3.4, 4.2, 7.6)), autoShots=False)
st.sc('park', "And there he was. Biscuit. Curled up on the bench. Right where June used to sit. Next to a single *flower.*",
      *JUNE_BENCH, P('dog', 0.4, 1.4, -3, rot=[0, -1.57, 0], tongue=False, wag=4, s=.8), P('flowers', -1, 1.35, -3), o={'time': 'morning', 'pathX': -14, 'lamps': False, 'benches': False},
      cam=cam((0, 3.6, 4), (0, 2, -3), to=(0, 3.4, 3)), autoShots=False, fx=[FX('burst', 0.4, 2, x=.5, y=.45), FX('sparkle', 0.4)])

# ---------- ACT 4: payoff ----------
st.sc('park', "Gus came limping across the grass. And when he saw the bench... he *stopped.*",
      A('gus', -5, 5, 'walk', 'shock', ry=0.8, to=(-2.4, 1.6)), *JUNE_BENCH, P('dog', 0.4, 1.4, -3, rot=[0, -1.57, 0], wag=10, s=.8), o={'time': 'morning', 'pathX': -14, 'lamps': False, 'benches': False},
      cam=cam((4, 4.6, 10), (-1, 3, -1), to=(3.4, 4.4, 8.6)))
st.sc('park', "Every year on her birthday, Gus and June had picnics on this bench. And Biscuit... had *remembered.*",
      A('gus', -1.4, -2.4, 'sit', 'cry', y=0.2), *JUNE_BENCH, P('dog', 0.6, 1.4, -3, rot=[0, -2.6, 0], wag=16, s=.8), o={'time': 'morning', 'pathX': -14, 'lamps': False, 'benches': False},
      fx=[FX('hearts', 0.4, x=.5, y=.45, r=200)])
st.sc('park', "You remembered, old boy, Gus whispered. Even when *I* forgot.",
      A('gus', -0.6, -2.4, 'sit', 'cry', y=0.2, talk=[0, 4]), *JUNE_BENCH, P('dog', 0.8, 1.4, -3, rot=[0, -2.8, 0], wag=20, s=.8), o={'time': 'morning', 'pathX': -14, 'lamps': False, 'benches': False},
      cam=cam((0, 4, 3.4), (0, 3.2, -2.6), to=(0, 3.8, 2.6), fov=42), autoShots=False)
st.sc('park', "Then the searchers started arriving. Two hundred of them. And not one said a word. They just each left a *flower.*",
      A('gus', -0.6, -2.4, 'sit', 'cry', y=0.2), *JUNE_BENCH, P('dog', 0.8, 1.4, -3, rot=[0, -2.8, 0], wag=12, s=.8), *[P('flowers', -3 + i * .8, 0, -1.6 + (i % 2) * .5, c=i) for i in range(8)],
      crowd=CR(22, [-12, 12, 1, 5], 'idle', lookAt=[0, -3], exprs=['cry', 'love', 'sad'], clearW=2), o={'time': 'golden', 'pathX': -14, 'lamps': False, 'benches': False},
      cam=cam((0, 6, 14), (0, 2, -2), to=(0, 5.4, 12)), hud=H2("FLOWERS:", "{n}", '#ff5fa2', 0, 0, 200, count=3.6, delay=.8))
st.sc('park', "Now every December tenth, the whole town has a picnic at June's bench. And the guest of honor... is a very good *dog.*",
      A('gus', -1.4, -2.4, 'sit', 'joy', y=0.2), *JUNE_BENCH, P('dog', 0.6, 1.4, -3, rot=[0, -1.57, 0], wag=24, tongue=True, s=.8, hat='#ff5fa2'), P('table', 4, 0, 0),
      crowd=CR(16, [-12, 12, 1, 7], 'cheer', lookAt=[0, -3], exprs=['happy', 'love'], clearW=2), o={'time': 'sunset', 'theme': 'festival', 'pathX': -14, 'lamps': False, 'benches': False},
      fx=[FX('confetti', 0.4)], cards=[CARD("JUNE'S PICNIC", 0.6, dur=2, color='#ffcd1f')], hud={0: None})

st.save()
