import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('031', 'copy-power', 'The Kid With No Power', 'epic', 'Superpower',
    "Everyone at Hero Academy Had a Power… His Scan Said '???' 🖐️⚡ #shorts",
    "At Blockhaven Hero Academy, the power scanner gave Milo a big question mark. Zero class. Last place. Then, during the final exam, the robot went haywire and Milo found out what a high five could do. 🖐️⚡\n\nWhich power would you copy first?",
    "#shorts #blockhaven #superpower #hero #animation #animatedstory #storytime #3danimation")

ACAD = {'banner': 'HERO ACADEMY', 'score': ['FINAL EXAM', 'READY'], 'wall': '#1d3a6a'}
def milo(x, z, anim='idle', face='happy', **kw): return A('milo', x, z, anim, face, id='milo', **kw)
KIDS = {'speed': ('pia', None, '#ffcd1f'), 'strong': ('kid', {'shirt': '#ff8a1a', 'hair': '#1f1a1a', 'hairType': 'spiky'}, '#ff8a1a'),
        'ice': ('kid', {'shirt': '#7fd4ff', 'hair': '#ffffff', 'hairType': 'long', 'skin': '#f2c094'}, '#7fd4ff'),
        'fly': ('kid', {'shirt': '#c9a6ff', 'hair': '#3a2a20', 'hairType': 'buns', 'skin': '#9c6a46'}, '#c9a6ff')}
def hero(kind, x, z, anim='idle', face='smile', **kw):
    ch, look, _ = KIDS[kind]
    return A(ch, x, z, anim, face, look=look, id=kind, **kw)
STANDS = lambda n=20, anim='cheer', ex=('happy', 'star'): [CR(n // 2, [-14, 14, -9.6, -9.6], anim, y=0.9, ry=0, exprs=list(ex), seed=3, clear=False, gap=1.6),
                                                          CR(n - n // 2, [-14, 14, -13.2, -13.2], anim, y=2.7, ry=0, exprs=list(ex), seed=4, clear=False, gap=1.6)]
def COPY(name, color, delay=0.5): return {1: H("COPIED:", name, bg=color, pos='top2', at=delay), 2: H("TIMER:", "0:{n}", frm=59, to=50, count=9, delay=delay, bg='#1d1630', pos='top3')}
BOT = lambda x=0, z=-4, **kw: P('robot', x, 0, z, scale=3.2, color='#9aa0b4', eye='#ff2d2d', **kw)

# ---------- ACT 1: the rule ----------
st.sc('court', "At Blockhaven Hero Academy, on the first day, every kid steps into the power *scanner.*",
      P('box', 0, 3.2, -4, w=3, h=6.4, d=3, color='#bfe6ff'), P('rays', 0, 3.5, -4.6, s=12, o=.5), crowds=STANDS(18, 'idle', ('star',)),
      *[hero(k, x, 1.4, 'idle', 'star', ry=-0.2 * x) for k, x in [('speed', -5), ('strong', -2.6), ('ice', 2.6), ('fly', 5)]],
      o=ACAD, cam=cam((0, 6, 16), (0, 3.4, -2), to=(0, 5.4, 13)), cards=[CARD('HERO ACADEMY', 0.1, dur=1.8, color='#7fd4ff')])
st.sc('court', "Pia: super speed. Ollie: super strength. Frost: ice. Wren: flight. Every scan lit up the *board.*",
      hero('speed', -5, 0.6, 'run', 'star', ry=1.57, to=(-1, 0.6)), hero('strong', -2, 1.4, 'cheer', 'evil'), hero('ice', 2, 1, 'cheer', 'star'), hero('fly', 5, 0.8, 'fly', 'joy', y=2),
      o=ACAD, fx=[FX('speed', 0, 1.2, dir='h'), FX('sparkle', 0.4)], hud={0: H("POWERS FOUND:", "{n}", frm=0, to=4, count=3, delay=.3, bg='#3a8bff')})
st.sc('court', "Then Milo stepped in. The machine beeped. Buzzed. And printed... a giant question *mark.*",
      milo(0, -4, 'idle', 'worried', ry=0), P('box', 0, 3.2, -4.4, w=3, h=6.4, d=.3, color='#bfe6ff'), P('icon', 0, 8, -4, icon='?', at=0.6, s=2.4),
      o=ACAD, fx=[FX('glitch', 0.4, 0.6)], hud={0: H("MILO'S POWER:", "???", at=0.55, bg='#d9364a')})
st.sc('court', "Zero class. Back row. And for the whole year, Milo came in last in *everything.*",
      milo(0, 1, 'sad', 'sad'), A('bully', 3, 1.4, 'laugh', 'evil', ry=-0.6), o={**ACAD, 'score': ['RANKING', 'MILO #40/40']},
      hud={1: H("CLASS RANK:", "{n}/40", frm=1, to=40, count=1.8, delay=.5, bg='#d9364a', pos='top2')})
st.sc('court', "But Milo was a good friend. Every time someone won a race or lifted a car... he was first in line to give them a high *five.*",
      milo(-1.2, 1, 'wave', 'joy', ry=0.6), hero('strong', 1.4, 1.2, 'wave', 'joy', ry=-0.6), o=ACAD, hud={1: None},
      fx=[FX('burst', 0.7, 1.2, x=.5, y=.35)])

# ---------- ACT 2: discovery ----------
st.sc('court', "One day, right after a high five with Pia, Milo tripped. And ran three hundred feet in one *second.*",
      milo(-5, 1, 'run', 'shock', ry=1.57, to=(5, 1)), o=ACAD, fx=[FX('speed', 0, dir='h', speed=2), FX('zoom', 0.3)], cam=cam((0, 4, 14), (0, 3, 0), to=(0, 3.6, 12)),
      autoShots=False, hud={**COPY('SUPER SPEED', '#ffcd1f', 0.1), 0: H("MILO'S POWER:", "???", bg='#d9364a')})
st.sc('court', "Sixty seconds later, it was gone. He tested it. High five Ollie... he could lift a *bus.*",
      milo(0, 0.6, 'cheer', 'star'), P('bus', 0, 5.4, -1.4, scale=.6), hero('strong', 4, 1.2, 'shock', 'shock', ry=-0.6), o=ACAD,
      hud={**COPY('SUPER STRENGTH', '#ff8a1a', 0.2)}, fx=[FX('burst', 0.3, 1.6, on='milo', dy=5)], cam=cam((0, 5, 16), (0, 5, 0), to=(0, 5, 13)))
st.sc('court', "Milo didn't have no power. He had *every* power. For one minute. With one high five.",
      milo(0, 0.8, 'idle', 'evil'), P('rays', 0, 4, -0.2, s=16), o=ACAD, hud={0: H("MILO'S POWER:", "COPY", at=0.5, bg='#3ecf6e', size=50), 1: None, 2: None},
      fx=[FX('sparkle', 0), FX('ring', 0.45, 1.4, on='milo', dy=2.5, color='#e9ff4f')], cards=[CARD('THE COPYCAT', 0.55, dur=2, color='#e9ff4f')])
st.sc('court', "He told no one. Not yet. Because the final exam was *tomorrow.*",
      milo(0, 1, 'idle', 'smug'), o={**ACAD, 'lightsN': .7, 'bg': '#0c0a18'}, fx=[FX('vignette', 0)])

# ---------- ACT 3: the exam ----------
st.sc('court', "Final exam. One giant training robot. Ten thousand pounds of *metal.* The whole school watching.",
      BOT(), crowds=STANDS(24, 'cheer'), o={**ACAD, 'score': ['FINAL EXAM', 'ROBOT HP 100']}, cam=cam((0, 6, 20), (0, 6, -4), to=(0, 6, 16)),
      hud={0: H("ROBOT HP:", "100", bg='#d9364a')}, cards=[CARD('FINAL EXAM', 0, dur=1.4)])
st.sc('court', "But Rex had messed with the controls. The robot's eyes turned red. And it *broke* *loose.*",
      BOT(rot=[0, 0.3, 0]), A('bully', 6, 1, 'laugh', 'evil', ry=-0.8), o={**ACAD, 'score': ['ERROR', 'ERROR']}, crowds=STANDS(24, 'scared', ('scared', 'shock')),
      fx=[FX('flash', 0.45, 0.25, color='#ff0030'), FX('glitch', 0.45, 1), FX('tint', 0.5, color='#ff0030', s=.15)], shake=99)
st.sc('court', "It swatted Pia into the bleachers. Ollie bounced off its leg. Frost's ice just *melted.*",
      BOT(to=[2, 0, -2]), hero('speed', -6, 2, 'scared', 'dizzy', ry=0.6), hero('strong', 5, 1.6, 'scared', 'dizzy', ry=-0.6), hero('ice', -2, 3, 'scared', 'cry'),
      o={**ACAD, 'score': ['ERROR', 'ERROR']}, fx=[FX('flash', 0.3, 0.15), FX('flash', 0.6, 0.15)], shake=99, hud={1: H("HEROES DOWN:", "{n}/4", frm=0, to=3, count=3, delay=.6, bg='#d9364a', pos='top2')})
st.sc('court', "Every hero was down. And the robot turned toward the bleachers. Toward the *crowd.*",
      BOT(rot=[0, 3.14, 0], z=-3), crowds=STANDS(24, 'scared', ('scared',)), o={**ACAD, 'score': ['ERROR', 'ERROR']},
      cam=cam((7, 3, 12), (0, 6, -3), to=(6, 3.2, 10.6), fov=46), autoShots=False, fx=[FX('vignette', 0), FX('bars', 0)])

# ---------- ACT 4: twist ----------
st.sc('court', "Then a voice from the back row. Everybody! *High* *five* *me!*",
      milo(0, 4, 'cheer', 'angry'), o={**ACAD, 'score': ['ERROR', 'ERROR']}, fx=[FX('zoom', 0.2, 1.2)], cards=[CARD('HIGH FIVE ME!', 0.3, dur=1.6, color='#e9ff4f')])
st.sc('court', "Pia. Ollie. Frost. Wren. Slap, slap, slap, *slap.* Four powers. At the same time.",
      milo(0, 1, 'cheer', 'star'), hero('speed', -2.4, 1.4, 'wave', 'joy', ry=0.6), hero('strong', 2.4, 1.4, 'wave', 'joy', ry=-0.6), hero('ice', -3.6, 3, 'wave', 'happy', ry=0.6), hero('fly', 3.6, 3, 'wave', 'happy', ry=-0.6),
      o={**ACAD, 'score': ['ERROR', 'ERROR']}, fx=[FX('flash', 0.25, 0.12), FX('flash', 0.45, 0.12), FX('flash', 0.65, 0.12), FX('flash', 0.85, 0.12), FX('burst', 0.85, on='milo', dy=4)],
      hud={1: H("POWERS COPIED:", "{n}", frm=0, to=4, count=2.8, delay=.6, bg='#3ecf6e', pos='top2'), 2: H("TIMER:", "0:60", bg='#1d1630', pos='top3')})
st.sc('court', "Milo flew up with Wren's wings. Froze the robot's legs with Frost's ice. Then, with Pia's speed and Ollie's *strength...*",
      milo(0, 1, 'fly', 'angry', y=6, to=(0, 9, 1)), BOT(z=-4), P('box', 0, 0.6, -4, w=6, h=1.2, d=4, color='#bfe9ff'), o={**ACAD, 'score': ['ERROR', 'ERROR']},
      fx=[FX('speed', 0), FX('snow', 0.3, n=60)], cam=cam((0, 6, 16), (0, 7, -2), to=(0, 7, 13)), autoShots=False,
      hud={0: H("ROBOT HP:", "{n}", frm=100, to=40, count=3, delay=.6, bg='#d9364a')})
st.sc('court', "...he punched it *once.*",
      BOT(z=-4, to=[0, -1, -10], rot=[0, 0, 0], rotTo=[-1.2, 0, 0]), milo(0, 2, 'cheer', 'evil'), o={**ACAD, 'score': ['ROBOT HP 0', 'K.O.']},
      fx=[FX('flash', 0.1, 0.3), FX('burst', 0.15, 1.5, x=.5, y=.4)], shake=0.5, hud={0: H("ROBOT HP:", "0", bg='#3ecf6e', size=50)})

# ---------- ACT 5: payoff ----------
st.sc('court', "The gym went silent. Then it *exploded.*",
      milo(0, 1, 'cheer', 'laughcry'), *[hero(k, x, z, 'cheer', 'star', ry=-0.2 * x) for k, x, z in [('speed', -3, 2), ('strong', 3, 2), ('ice', -1.6, 3.4), ('fly', 1.6, 3.4)]],
      crowds=STANDS(24, 'cheer', ('star', 'joy', 'love')), o={**ACAD, 'score': ['HERO OF THE YEAR', 'MILO']}, fx=[FX('confetti', 0)], hud={1: None, 2: None})
st.sc('court', "The scanner was updated that afternoon. Milo's power finally had a *name.*",
      milo(0, -4, 'idle', 'star'), P('box', 0, 3.2, -4.4, w=3, h=6.4, d=.3, color='#bfe6ff'), P('rays', 0, 4, -4.6, s=14), o=ACAD,
      hud={0: H("MILO'S POWER:", "TEAMWORK", at=0.5, bg='#3ecf6e', size=52)}, fx=[FX('sparkle', 0.4)])
st.sc('court', "Turns out the kid with no power... just needed his *friends.*",
      milo(0, 1, 'wave', 'joy'), *[hero(k, x, z, 'wave', 'joy', ry=-0.2 * x) for k, x, z in [('speed', -2.6, 1.4), ('strong', 2.6, 1.4)]], o=ACAD,
      fx=[FX('hearts', 0.3, x=.5, y=.45, r=220)], cam=cam((0, 4.4, 10), (0, 4, 1), to=(0, 4.4, 8)), autoShots=False)

st.save()
