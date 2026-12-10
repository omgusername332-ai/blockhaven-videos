import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('034', 'lighthouse', 'The Lighthouse That Never Went Dark', 'warm', 'Heartwarming',
    "The Grumpy Lighthouse Keeper Couldn't Climb the Stairs… So the Kids Did 🥹🌊 #shorts",
    "For 52 years, grumpy Mr. Oakes lit the Blockhaven lighthouse every single night. Then, on the stormiest night of the year, with a fishing boat lost at sea, his knee gave out. 214 stairs. 💛\n\nWho is the Mr. Oakes in your town?",
    "#shorts #blockhaven #heartwarming #wholesome #lighthouse #animation #animatedstory #storytime")

OAKES = {'shirt': '#2b3a5a', 'sleeve': '#2b3a5a', 'pants': '#3a3a4a', 'hair': '#eeeef3', 'hairType': 'short', 'cap': '#1d2a4a', 'capLogo': '#ffcd1f', 'skin': '#e8b48a'}
def oakes(x, z, anim='idle', expr='angry', **kw): return A('dad', x, z, anim, {'expr': expr, 'mustache': '#eeeef3'}, look=OAKES, id='oakes', **kw)
LH = lambda on=True, **kw: P('lighthouse', 10, 0, -9, on=on, **kw)
ROCKS = [P('box', 10 + x, 0.6, -9 + z, w=2.4, h=1.4, d=2, color='#8a8a9a', rot=[0, x, 0]) for x, z in [(-3, 2), (3, 2.4), (-2.6, -2), (2.6, -2.6)]]
STORM = {'time': 'night', 'shops': False, 'fog': [10, 70]}
STAIRS = [P('box', -2 + (i % 6) * 0.9, 0.2 + i * 0.4, -3 + (i // 6) * 1.6, w=1.4, h=.4, d=1.4, color='#8a6a4a') for i in range(14)]
TOWER = {'furniture': [], 'bare': True, 'wall': '#c8beb0', 'floor': '#6a5a4a', 'night': True}
def kids(x0=-3, z=1, anim='idle', face='worried', **kw):
    return [A(c, x0 + i * 2, z + (i % 2) * .5, anim, face, look=l, **kw) for i, (c, l) in enumerate([('milo', None), ('pia', None), ('kid', {'shirt': '#22b8a8', 'hair': '#c0392b', 'hairType': 'buns'})])]

# ---------- ACT 1 ----------
st.sc('beach', "Every sunset for fifty-two years, old Mr. Oakes climbed the lighthouse at the end of Blockhaven Beach... and turned on the *light.*",
      LH(), *ROCKS, oakes(6, -5, 'walk', 'neutral', ry=1.3, to=(9, -6.4)), o={'time': 'sunset', 'shops': False},
      cam=cam((-6, 6, 14), (8, 9, -8), to=(-4, 5.4, 12)), hud={0: H("NIGHTS LIT:", "{n}", frm=18000, to=18980, count=2.4, delay=1.4, bg='#ffb020')})
st.sc('beach', "The kids thought he was the grumpiest man in town. Stay off my rocks! he'd yell. Every. Single. *Day.*",
      oakes(4, -5, 'point', 'angry', ry=-0.8), *kids(-3, 0, 'scared', 'shock', ry=0.5), *ROCKS, LH(), o={'time': 'afternoon', 'shops': False},
      fx=[FX('bubble', 0.35, on='oakes', text='STAY OFF MY ROCKS!')])
st.sc('beach', "Rex threw pebbles at the lighthouse windows just to make him *yell.*",
      A('bully', 4, -3, 'laugh', 'evil', ry=1.6), LH(), *ROCKS, P('box', 6, 3, -4.4, w=.2, h=.2, d=.2, color='#8a8a9a', to=[9, 6, -7], arc=2), o={'time': 'afternoon', 'shops': False},
      cam=cam((-1, 4, 7), (6, 4, -6), to=(0, 4, 6)), autoShots=False)

# ---------- ACT 2: the storm ----------
st.sc('beach', "Then came the storm. The worst in thirty years. And one fishing boat was still out on the *water.*",
      P('boat', 0, 0, -36, bob=.6, rot=[0, 0.5, 0.2]), LH(), *ROCKS, o=STORM, fx=[FX('rain', 0), FX('lightning', 0.2), FX('vignette', 0)], shake=99,
      cam=cam((-4, 6, 8), (0, 2, -30), to=(-3, 5.6, 6)), autoShots=False, cards=[CARD('THE STORM', 0, dur=1.4, color='#7fd4ff')], hud={0: None})
st.sc('beach', "Rex's dad's boat. The *Lucky* *Sally.* And Rex was standing on the shore, screaming his name.",
      A('bully', 0, 0, 'scared', 'cry', ry=3), P('boat', 0, 0, -36, bob=.6), o=STORM, fx=[FX('rain', 0), FX('vignette', 0)],
      shots=[{'at': 0, 'cam': cam((0.6, 4.8, -5), (0, 4.4, 0), to=(0.4, 4.7, -4))}, {'at': .5, 'cam': cam((2.4, 5.4, 4), (0, 3, -36), to=(2, 5.2, 3))}])
st.sc('beach', "Without the lighthouse, he'd hit the rocks. And tonight... the lighthouse was *dark.*",
      LH(on=False), *ROCKS, o=STORM, cam=cam((-2, 5, 10), (10, 10, -9), to=(-1, 5.4, 8)), autoShots=False, fx=[FX('rain', 0), FX('lightning', 0.5)],
      hud={0: H("LIGHTHOUSE:", "OFF", bg='#d9364a')})
st.sc('beach', "Milo and Pia found Mr. Oakes at the bottom of the stairs. His knee had given out. He couldn't *stand.*",
      oakes(8, -4.6, 'sit', 'cry', y=0.1), *kids(4, -3, 'shock', 'shock', ry=1.2), LH(on=False), *ROCKS, o=STORM, fx=[FX('rain', 0)])
st.sc('beach', "Two hundred and fourteen stairs, he groaned. And the lamp is old. You have to crank it by hand. *All* *night.*",
      oakes(8, -4.6, 'sit', 'worried', y=0.1, talk=[0, 6]), LH(on=False), o=STORM, fx=[FX('rain', 0)], hud={1: H("STAIRS:", "214", bg='#1d1630', pos='top2')})

# ---------- ACT 3: the climb ----------
st.sc('room', "Milo looked at Pia. Pia looked at Milo. And they started *climbing.*",
      *STAIRS, A('milo', -2, -3, 'run', 'angry', y=0.4, to=(1.6, 4.2, -1.4)), A('pia', -3.4, -2, 'run', 'angry', y=0, to=(0.4, 3.6, -1.6)), o=TOWER,
      cam=cam((4, 5, 7), (0, 3, -2), to=(4, 7, 6)), autoShots=False, hud={1: H("STAIRS:", "{n}", frm=214, to=0, count=4, delay=.2, bg='#1d1630', pos='top2')})
st.sc('room', "At the top, a lamp the size of a car. And an iron crank. They grabbed it and *turned.*",
      A('milo', -1.6, 1.4, 'scared', 'angry', ry=0.5), A('pia', 1.6, 1.4, 'scared', 'angry', ry=-0.5), P('glow', 0, 4, -2, r=1.6, color='#fff6c8', i=4), P('box', 0, 2, 0.6, w=.3, h=2.2, d=.3, color='#555566', spin=3),
      o=TOWER, hud={1: None, 0: H("LIGHTHOUSE:", "{n}%", frm=0, to=30, count=3, delay=1.4, bg='#ffb020')})
st.sc('beach', "The light flickered... and *blazed* across the water.",
      LH(), *ROCKS, o=STORM, cam=cam((-4, 6, 14), (10, 12, -9), to=(-2, 6.4, 12)), autoShots=False, fx=[FX('rain', 0), FX('flash', 0.3, 0.4, color='#fff6c8'), FX('burst', 0.32, 2, x=.75, y=.32)],
      hud={0: H("LIGHTHOUSE:", "ON", bg='#3ecf6e')})
st.sc('room', "But the crank was heavy. After ten minutes their arms were burning. After an hour, they could barely *move.*",
      A('milo', -1.6, 1.4, 'sad', 'cry', ry=0.5), A('pia', 1.6, 1.4, 'sad', 'dizzy', ry=-0.5), P('glow', 0, 4, -2, r=1.6, color='#fff6c8', i=30), o=TOWER,
      hud={2: H("CRANKS:", "{n}", frm=0, to=900, count=4, delay=.3, bg='#7a4cff', pos='top3')}, fx=[FX('vignette', 0)])
st.sc('room', "Then footsteps on the stairs. Rex. Soaking wet. My turn, he said. That's *my* dad out there.",
      A('bully', 0, 3, 'idle', 'angry', look={'shirt': '#3a4a6a'}), *kids(-3, 1, 'sad', 'shock', ry=0.4), P('glow', 0, 4, -2, r=1.6, color='#fff6c8', i=30), o=TOWER,
      fx=[FX('burst', 0.6, 1.4, on='bully', dy=4)])

# ---------- ACT 4: the night ----------
st.sc('room', "They took turns all night. Milo. Pia. Rex. Ivy came. Then Theo. Then half the kids on Maple *Street.*",
      *[A(c, -5 + i * 2.2, 0.6 + (i % 2) * 1.6, 'cheer', 'angry', look=l, ry=-0.15 * (i - 2)) for i, (c, l) in enumerate([('milo', None), ('pia', None), ('bully', None), ('kid', {'shirt': '#22b8a8', 'hair': '#c0392b', 'hairType': 'buns'}), ('kid', None)])],
      P('glow', 0, 4.6, -3.4, r=1.6, color='#fff6c8', i=30), o=TOWER, hud={2: H("CRANKS:", "{n}", frm=900, to=7200, count=4, delay=.2, bg='#7a4cff', pos='top3')},
      cam=cam((0, 5.6, 11), (0, 3.4, 0), to=(0, 5.2, 9)))
st.sc('beach', "At four A.M., out in the dark... a little light blinked *back.*",
      LH(), *ROCKS, P('boat', -6, 0, -40, to=[-4, 0, -22], bob=.4), o={**STORM, 'time': 'night'}, fx=[FX('rain', 0, n=60), FX('ring', 0.5, 1.6, x=.38, y=.42, color='#ffe066')],
      cam=cam((-2, 5, 10), (-4, 2, -26), to=(-2, 4.6, 8)), autoShots=False, hud={0: H("TIME:", "4:00 AM", bg='#1d1630')})
st.sc('beach', "The Lucky Sally limped into the harbor. Rex's dad stepped onto the sand. And Rex ran straight into his *arms.*",
      A('bully', -0.8, 0.6, 'cheer', 'laughcry', ry=0.6), A('dad', 1, 0.4, 'idle', 'cry', ry=-0.6, look={'shirt': '#ffcd1f', 'sleeve': '#ffcd1f', 'hair': '#c0392b', 'hairType': 'spiky'}),
      P('boat', 0, 0, -12, rot=[0, 0.3, 0]), o={'time': 'dusk', 'shops': False}, fx=[FX('hearts', 0.4, x=.5, y=.45, r=220)])

# ---------- ACT 5: payoff ----------
st.sc('beach', "In the morning, Mr. Oakes was waiting at the bottom of the lighthouse. Arms crossed. Grumpy as *ever.*",
      oakes(0, -2, 'idle', 'angry'), P('box', 1.6, 1.2, -1.6, w=.2, h=2.6, d=.2, color='#8a5a36'), *kids(-4, 1.4, 'idle', 'worried', ry=0.5), o={'time': 'morning', 'shops': False},
      hud={0: None, 1: None, 2: None})
st.sc('beach', "Then he did something nobody had ever seen. He *smiled.* And handed Rex a key.",
      oakes(0, -2, 'idle', 'joy'), A('bully', 1.6, -0.6, 'idle', 'star', ry=-0.6), P('key', 0.8, 3.2, -0.8, scale=1.2, spin=2), o={'time': 'morning', 'shops': False},
      fx=[FX('sparkle', 0.5, x=.5, y=.5, r=140)])
st.sc('beach', "Now, every sunset, the Lighthouse Club climbs two hundred and fourteen stairs. And Mr. Oakes watches from his chair. With *cocoa.*",
      LH(), *ROCKS, oakes(6, -4, 'sit', 'joy', y=0.1, ry=0.5), *[A(c, 8 + i * 1.6, -6.4, 'wave', 'happy', look=l) for i, (c, l) in enumerate([('milo', None), ('bully', None), ('pia', None)])],
      o={'time': 'sunset', 'shops': False}, cam=cam((-6, 6, 14), (8, 8, -7), to=(-4, 5.4, 12)), autoShots=False,
      hud={0: H("NIGHTS LIT:", "{n}", frm=18980, to=18981, delay=2, bg='#ffb020')}, fx=[FX('sparkle', 0.4)])
st.sc('beach', "Fifty-two years, one light. And it has never gone *dark.*",
      LH(), *ROCKS, o={'time': 'night', 'shops': False}, cam=cam((-8, 4, 16), (10, 14, -9), to=(-6, 4.4, 14)), autoShots=False,
      fx=[FX('burst', 0.2, x=.72, y=.3)], cards=[CARD('THE LIGHTHOUSE CLUB', 0.5, dur=2.2, color='#ffcd1f')])

st.save()
