import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('040', 'lemon-tree', 'The Last Lemon Tree', 'epic', 'Underdog',
    "The Mall Wanted Her Grandma's Lemon Tree Gone… She Had 7 Days 🍋 #shorts",
    "A giant mall bought every yard on Citrus Lane. Every yard except one: Nana Lupe's, with a 60-year-old lemon tree. The developer gave Ivy 7 days to change his mind. She had one tree and a lemonade stand. 🍋\n\nWould you have sold?",
    "#shorts #blockhaven #underdog #lemonade #animation #animatedstory #storytime #3danimation")

NANA = {'shirt': '#c9a6ff', 'sleeve': '#c9a6ff', 'hair': '#eeeef3', 'hairType': 'bun', 'skin': '#9c6a46', 'pants': '#5a4a6a'}
BOSS = {'shirt': '#2a2a3a', 'sleeve': '#2a2a3a', 'pants': '#2a2a3a', 'hair': '#e8b030', 'hairType': 'short'}
def nana(x, z, anim='idle', expr='smile', **kw): return A('mom', x, z, anim, {'expr': expr, 'glasses': True, 'lashes': True}, look=NANA, id='nana', **kw)
def boss(x, z, anim='idle', expr='smug', **kw): return A('dad', x, z, anim, expr, look=BOSS, id='boss', **kw)
IVY = {'shirt': '#22b8a8', 'hair': '#c0392b', 'hairType': 'buns', 'skin': '#f2c094'}
def pia(x, z, anim='idle', face='smile', **kw): return A('kid', x, z, anim, {'expr': face, 'lashes': True}, look=IVY, id='pia', **kw)
TREE = [P('bigtree', 3, 0, -6, s=1.1, color='#4cae4a')] + [P('glow', 3 + dx, y, -6 + dz, r=.22, color='#ffe033', i=0.3) for dx, y, dz in [(-1.6, 6.4, 1.6), (1.2, 7.4, 1.8), (0, 8.4, 2), (2.2, 6, 1.2), (-2, 7.8, 0.8), (0.8, 5.6, 2.2)]]
STAND = P('stand', -2, 0, -1.4, sign="NANA LUPE'S", price='50¢', color='#ffe066')
LANE = {'time': 'afternoon', 'shops': False, 'ambient': True}
def DAYS(n, **kw): return {0: H("DAYS LEFT:", str(n), bg='#d9364a', **kw)}
def CUPS(frm, to=None, **kw): return {1: H("CUPS SOLD:", "{n}", frm=frm, to=frm if to is None else to, bg='#ffb020', pos='top2', **kw)}

# ---------- ACT 1 ----------
st.sc('street', "On Citrus Lane, every yard had been sold. Every yard... except one. Nana Lupe's. And her sixty-year-old lemon *tree.*",
      *TREE, nana(-0.6, 0.4, 'idle', 'smile'), pia(1.6, 0.8, 'wave', 'happy', ry=-0.4), *[P('sign', x, 0, -1.4, lines=['SOLD'], w=1.6, h=1, lift=1.4, bg='#d9364a', ink='#ffffff') for x in [-12, 12, -24, 24]],
      o=LANE, cam=cam((0, 6, 16), (1, 4, -3), to=(0, 5.6, 13)))
st.sc('street', "Mr. Banks from Mega Mall wanted it gone. He brought a check. And a *bulldozer.*",
      boss(-2, 1, 'talk', 'evil', ry=0.4), nana(1.6, 0.4, 'idle', 'angry', ry=-0.4), P('truck', -8, 0, 5, text='MEGA MALL', color='#ffcd1f', cab='#2a2a3a'), *TREE, o=LANE,
      hud={2: H("OFFER:", "${n}", frm=0, to=500000, count=2, delay=1.6, bg='#2a2a3a', pos='top3')})
st.sc('street', "Nana said no. Mr. Banks smiled. Fine. You have seven days. Then the city decides. And the city always picks *money.*",
      boss(0, 1, 'point', 'evil'), o=LANE, hud={**DAYS(7), 2: None}, fx=[FX('zoom', 0.6, 1)])
st.sc('street', "That night, Nana sat under the tree. Your grandpa planted this the day you were born, she told Ivy. Well... the day your *mom* was born.",
      nana(2.4, -3.6, 'sit', 'cry', y=0.2), pia(0.8, -3.2, 'sit', 'sad', y=0.2, ry=0.6), P('bench', 1.6, 0, -4.1), *TREE, o={**LANE, 'time': 'dusk'}, fx=[FX('vignette', 0.3)])

# ---------- ACT 2: the plan ----------
st.sc('street', "Ivy had zero dollars. But she had a tree full of lemons. And an *idea.*",
      pia(0, 0.8, 'idle', 'smug'), *TREE, o={**LANE, 'time': 'morning'}, props=[I('bulb', 0.8, 6.4, 0.8, at=0.5)], fx=[FX('burst', 0.5, 1.6, on='pia', dy=4)], hud=DAYS(6))
st.sc('street', "Nana Lupe's famous lemonade. Fifty cents. Every cup came with a *story* about the tree.",
      pia(-2, 0.4, 'talk', 'happy'), STAND, *TREE, A('kid', 1.4, 1.6, 'idle', 'smile', ry=-0.6, look={'shirt': '#3ecf6e'}), o={**LANE, 'time': 'morning'}, hud={**DAYS(6), **CUPS(0, 4, delay=1)})
st.sc('street', "Day five, Theo posted a video. The Lemon Tree Girl. By lunch, there was a line down the *block.*",
      pia(-2, 0.4, 'cheer', 'star'), STAND, *TREE, crowd=CR(18, [2, 22, -1, 2], 'idle', ry=-1.57, exprs=['happy', 'star'], layout='rows'), o=LANE,
      hud={**DAYS(5), **CUPS(4, 900, count=3, delay=.6)}, cam=cam((-6, 6, 14), (6, 3, 0), to=(-5, 5.6, 12)))
st.sc('street', "People came from three towns away. Every cup, every story, every signature went on one *petition.*",
      pia(-2, 0.4, 'talk', 'joy'), STAND, P('letter', -0.4, 2.6, 0.6, scale=1.6), crowd=CR(16, [1, 14, -1, 3], 'cheer', lookAt=[-2, 0], exprs=['love', 'happy']), o=LANE,
      hud={**DAYS(3), 2: H("SIGNATURES:", "{n}", frm=0, to=4000, count=3, delay=.4, bg='#3ecf6e', pos='top3')})

# ---------- ACT 3: the hearing ----------
st.sc('room', "Day seven. City Hall. Mr. Banks brought six lawyers and a model of the mall. Ivy brought a *jar* *of* *lemonade.*",
      boss(-3, 0.4, 'smug', 'smug', ry=0.5), *[A('dad', -5 + i * 1.6, -1.8, 'idle', 'neutral', look=BOSS) for i in range(3)], pia(3, 1, 'idle', 'worried', ry=-0.6),
      P('box', -3, 1.3, -3.6, w=3, h=1, d=2, color='#bfe6ff'), o={'furniture': ['banner', 'plant', 'frames'], 'bannerText': 'CITY HALL', 'wall': '#e8e0d0'}, hud={**DAYS(0), 1: None, 2: None})
st.sc('room', "The mayor looked at the numbers. Five hundred thousand dollars, he said. Versus one tree. I'm sorry, *young* *lady.*",
      A('dad', 0, -3, 'talk', 'neutral', look={'shirt': '#2b3a7a', 'sleeve': '#2b3a7a', 'hair': '#cfcfd8'}), o={'furniture': ['banner', 'plant', 'frames'], 'bannerText': 'CITY HALL', 'wall': '#e8e0d0'},
      fx=[FX('tint', 0.5, color='#3a4aff', s=.12)])
st.sc('room', "Then Ivy opened her backpack. And put four thousand signatures on the *table.*",
      pia(0, 0.6, 'idle', 'angry'), *[P('letter', -1 + (i % 4) * .6, 2.4 + i * .08, 1.6, rot=[-1.57, 0, i * .3]) for i in range(10)], o={'furniture': ['banner', 'plant', 'frames'], 'bannerText': 'CITY HALL', 'wall': '#e8e0d0'},
      fx=[FX('burst', 0.5, 1.6, on='pia', dy=4)], hud={2: H("SIGNATURES:", "4000", bg='#3ecf6e', pos='top3')})

# ---------- ACT 4: twist ----------
st.sc('room', "And one more paper. A receipt. From sixty years ago. For one lemon tree... and the *land* *under* *it.*",
      pia(0, 0.6, 'idle', 'smug'), P('letter', 0, 3.6, 2, scale=2.2), o={'furniture': ['banner', 'plant', 'frames'], 'bannerText': 'CITY HALL', 'wall': '#e8e0d0'},
      cam=cam((0, 4.4, 5.4), (0, 3.8, 2), to=(0, 4.4, 4.6), fov=40), autoShots=False)
st.sc('room', "Grandpa hadn't just planted a tree. He'd bought the whole corner lot. Including the spot Mr. Banks needed for his *front* *door.*",
      boss(0, 0.4, 'shock', 'shock'), o={'furniture': ['banner', 'plant', 'frames'], 'bannerText': 'CITY HALL', 'wall': '#e8e0d0'}, fx=[FX('zoom', 0.5, 1.2)],
      cards=[CARD('NO DOOR, NO MALL', 0.7, dur=1.8, color='#ffcd1f')])
st.sc('room', "No tree, no door. No door... no mall. The six lawyers started *whispering.*",
      boss(-2, 0.4, 'sad', 'cry', ry=0.4), *[A('dad', -4 + i * 1.6, -1.8, 'facepalm', 'worried', look=BOSS) for i in range(3)], pia(3, 1, 'cheer', 'star', ry=-0.6),
      o={'furniture': ['banner', 'plant', 'frames'], 'bannerText': 'CITY HALL', 'wall': '#e8e0d0'}, fx=[FX('confetti', 0.5)])

# ---------- ACT 5: payoff ----------
st.sc('street', "Mega Mall was built two blocks away. And right in the middle of Citrus Lane, there's still one old lemon *tree.*",
      *TREE, nana(-0.6, 0.4, 'idle', 'joy'), pia(1.6, 0.8, 'wave', 'joy', ry=-0.4), STAND, o={**LANE, 'time': 'golden'}, crowd=CR(10, [-12, 12, -1, 3], 'idle', exprs=['happy', 'love']),
      cam=cam((0, 6, 16), (1, 4, -3), to=(0, 5.6, 13)), hud={0: None, 1: None, 2: None})
st.sc('street', "The lemonade's a dollar now. And the line still goes down the *block.*",
      pia(-2, 0.4, 'cheer', 'joy'), STAND, *TREE, crowd=CR(18, [2, 22, -1, 2], 'idle', ry=-1.57, exprs=['happy', 'star'], layout='rows'), o={**LANE, 'time': 'golden'},
      hud={1: H("CUPS SOLD:", "{n}", frm=900, to=12000, count=3, delay=.4, bg='#ffb020', pos='top2')}, fx=[FX('sparkle', 0.3)], cam=cam((-6, 6, 14), (6, 3, 0), to=(-5, 5.6, 12)))
st.sc('street', "Mr. Banks even stops by sometimes. He pays full price. And he always asks for the *story.*",
      boss(1.6, 1.2, 'idle', 'smile', ry=-0.6), pia(-1.4, 0.6, 'talk', 'smug', ry=0.5), STAND, *TREE, o={**LANE, 'time': 'sunset'}, fx=[FX('hearts', 0.5, x=.5, y=.45, r=200)])

st.save()
