import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *
import sb as _sb
def cam(frm=None, look=None, to=None, k=1.3, **kw):
    f = lambda p: [look[i] + (p[i] - look[i]) * k for i in range(3)]
    return _sb.cam(f(frm), look, to=f(to) if to else None, **kw)

# v5. Premise: your height = your bravery (brave: grow, chicken out: shrink). Pip is 3 feet tall, scared of everything (flaw: runs away).
# Rival Tank is 9 feet. Climax: storm, Bea stuck at the top of the old tree; Tank is afraid of heights and shrinks;
# Pip climbs anyway, scared, and grows with every branch. Button: broccoli = minus one inch.
st = Story('051', 'brave-height', 'Your Height Is Your Bravery', 'epic', 'Supernatural',
    "In This Town Your HEIGHT Shows How Brave You Are… I Was 3 Feet Tall 😳📏 #shorts",
    "In Blockhaven, do something brave and you grow an inch. Chicken out and you shrink. Tank is 9 feet tall. I'm 3 feet tall. Then a storm hit, a little kid got stuck at the top of the old oak... and Tank started shrinking. 📏\n\nHow tall would YOU be?",
    "#shorts #blockhaven #underdog #brave #superpower #animation #animatedstory #storytime",
    voice='am_echo*0.6+bm_fable*0.4', speed=1.24)

PIP = {'hairType': 'spiky', 'hair': '#3a2a20', 'shirt': '#ffcd1f', 'stripe': '#3a8bff', 'pants': '#3a8bff', 'hat': 'bucket', 'hatColor': '#3ecf6e'}
def pip(x, z, anim='idle', face='scared', s=0.62, **kw): return A('kid', x, z, anim, face, id='pip', scale=s, look={**PIP, **kw.pop('look', {})}, **kw)
TANK = {'hairType': 'short', 'hair': '#1f1a1a', 'shirt': '#3a3a4a', 'stripe': '#e0283a', 'pants': '#1d1630'}
def tank(x, z, anim='idle', face='smug', s=1.75, **kw): return A('bully', x, z, anim, face, id='tank', scale=s, look={**TANK, **kw.pop('look', {})}, **kw)
def bea(x, z, anim='scared', face='cry', **kw): return A('pia', x, z, anim, face, id='bea', scale=0.6, look={'hairType': 'buns', 'shirt': '#ff7ab0', **kw.pop('look', {})}, **kw)
def H_(v, **kw): return {0: H("MY HEIGHT:", v, bg='#3a8bff', **kw)}
TREE = lambda x=0, z=-4: P('bigtree', x, 0, z, s=2.0)
BRANCH = lambda: P('branch', 0.6, 6.6, -3.0, len=4.6)

# ---------------- HOOK ----------------
st.sc('street', "In this town, your height shows how brave you are. Do something brave? You *grow.* Chicken out? You *shrink.* I'm three feet tall.",
      pip(0, 1.4, 'idle', 'worried', at=[[6.0, 'scared', 'scared']]), A('dad', -2.6, 0, 'idle', 'happy', scale=1.15, ry=0.4), A('mom', 2.6, -0.4, 'wave', 'smile', ry=-0.4),
      o={'shops': shops('ICE CREAM'), 'time': 'morning'}, hud=H_('37"'), sfx=[[6.6, 'boom', .8]],
      cam=cam((0, 4, 11), (0, 3, 0.6), to=(0, 3.4, 9), fov=48), autoShots=False)
st.sc('park', "Catch a spider with your hands? Plus an inch. Scream at a balloon popping? Minus *two.*",
      A('kid', -1.4, 0.6, 'hold', 'smug', ry=0.4, look={'shirt': '#3ecf6e'}, scale=1.0, scaleTo=1.1, scaleAt=0.6, hold={'type': 'box', 'w': .4, 'h': .3, 'd': .4, 'color': '#1d1630', 'off': [0, -2.2, .5]}), A('kid', 1.6, 0.2, 'shock', 'shock', ry=-0.4, look={'shirt': '#ff5fa2'}, scale=1.0, scaleTo=0.8, scaleAt=2.8),
      P('balloons', 2.6, 0, -0.6), o={'time': 'afternoon'}, sfx=[[0.6, 'ding', .6], [2.6, 'pop', 1], [3.0, 'sad', .45]], fx=[FX('burst', 2.6, x=.82, y=.3)], hud={0: H("HEIGHT:", "{n}\"", frm=48, to=46, delay=2.8, dur=.3, bg='#ff5fa2')},
      cam=cam((0, 4.2, 10.4), (0, 3, 0.4), to=(0, 4, 9.4), fov=48), autoShots=False)
st.sc('room', "Grandpa once stopped a runaway bus with his *face.* He's seven foot two. He has to duck to get into his own *kitchen.*",
      A('gus', -0.6, 0.4, 'idle', 'joy', scale=1.5, ry=0.3), A('kid', 2.2, 1, 'cheer', 'star', ry=-0.5, look={'shirt': '#7a4cff'}),
      o={'wall': '#f0e0b0', 'furniture': ['counter', 'fridge', 'clock', 'frames'], 'cakes': False}, hud=H_('37"'), sfx=[[2.2, 'crunch', .7], [6.0, 'pop', .5]],
      cam=cam((0.4, 5, 12), (0.4, 4.4, 0), to=(0.4, 4.8, 11), fov=50), autoShots=False)

# ---------------- WHO I AM + FLAW ----------------
st.sc('room', "I'm Pip. I'm scared of the dark. Of dogs. Of the *dentist.* Last year I ran from a *butterfly.* Minus three inches.",
      pip(0, 1.2, 'scared', 'scared', s=0.7, scaleTo=0.62, scaleAt=5.2), P('bird', 1.2, 3.4, 1.6, color='#ff7ab0', s=.5), A('teacher', -2.2, -0.6, 'facepalm', 'worried', ry=0.4),
      o={'wall': '#bfe0ff', 'furniture': ['lockers', 'clock', 'banner'], 'bannerText': 'BRAVERY WEEK'}, hud={0: H("MY HEIGHT:", "{n}\"", frm=40, to=37, delay=5.2, dur=.4, bg='#3a8bff')}, sfx=[[5.2, 'sad', .5]],
      fx=[FX('bubble', 4.6, pos=[1.2, 4.4, 1.6], text='flap flap', size=28)], cam=cam((0, 3.6, 9), (0, 2.6, 0.8), to=(0, 3.4, 8.2), fov=48), autoShots=False)
st.sc('street', "Every time something scary happens, I do the same thing. I *run.* I'm very fast. For a short guy.",
      pip(-2, 1, 'run', 'scared', ry=RIGHT, to=(3, 1)), P('dog', -2.6, 0, -0.6, rot=[0, 0, 0], color='#8a6a4a', s=0.9, tongue=True),
      o={'shops': shops('ICE CREAM')}, sfx=[[0.4, 'whoosh', .8]], fx=[FX('speed', 0, 2.4, dir='h')],
      cam=cam((0.4, 3.4, 9), (0.4, 2.4, 0.6), to=(0.8, 3.2, 8.4), fov=48), autoShots=False)

# ---------------- RIVAL ----------------
st.sc('street', "And then there's Tank. Nine feet tall. He wrestled a *bear* at summer camp. He calls me *Pocket.*",
      tank(-0.8, 0, 'idle', 'smug', ry=0.3), pip(1.6, 1.4, 'idle', 'worried', ry=-0.5), A('kid', -3.4, -1.2, 'cheer', 'love', ry=0.6, look={'shirt': '#ff5fa2'}),
      o={'shops': shops('ICE CREAM'), 'time': 'afternoon'}, cards=[CARD('TANK', 0.2, sub="9'0\"", dur=1.6, color='#ffcd1f', y=.12)],
      fx=[FX('bubble', 5.0, on='tank', text='Sup, Pocket.', size=32)], sfx=[[5.0, 'boom', .7]],
      cam=cam((0.3, 5.2, 13), (0.3, 5, 0), to=(0.3, 5, 12), fov=52), autoShots=False)
st.sc('street', "He uses me as an *armrest.* I've been an armrest since the second grade.",
      tank(-0.9, 0.6, 'hold', 'smug', ry=0.6), pip(0.4, 1.0, 'sad', 'sad'), o={'shops': shops('ICE CREAM'), 'time': 'afternoon'}, sfx=[[1.6, 'sad', .45]],
      cam=cam((0.2, 5.6, 13), (0.2, 5, 0.6), to=(0.2, 5.4, 12), fov=50), autoShots=False)

# ---------------- MENTOR ----------------
st.sc('room', "Grandpa said <<bm_george|Kiddo. Brave isn't not being scared. Brave is being scared, and staying.>> I said cool. Then I ran from a *moth.*",
      A('gus', -1, 0.4, 'talk', 'smile', scale=1.5, ry=0.4), pip(1.6, 1, 'idle', 'worried', ry=-0.5, at=[[6.4, 'run', 'scared']]), P('lamp', 2.4, 0, -1.4), P('bird', 2.2, 3.6, 0.6, color='#e8e0c8', s=.4),
      o={'night': True, 'wall': '#ffd9b8', 'furniture': ['sofa', 'lamp', 'frames', 'clock', 'plant']}, sfx=[[7.0, 'whoosh', .7]],
      fx=[FX('sparkle', 0.4, on='gus', r=120)], cam=cam((0.2, 5, 12), (0.2, 4.2, 0.4), to=(0.2, 4.8, 11), fov=50), autoShots=False)

# ---------------- STORM (CLIMAX) ----------------
st.sc('park', "Then the storm hit. And little Bea's kite got stuck at the top of the old oak. And so did *Bea.*",
      TREE(), BRANCH(), bea(3.6, -3.0, 'fly', 'cry', y=3.2), P('box', 4.6, 7.2, -3.2, w=1.2, h=1.2, d=.1, color='#ff4f6d', rot=[0, 0, 0.8]),
      o={'time': 'dusk'}, fx=[FX('rain', 0), FX('lightning', 2.2), FX('tint', 0, color='rgba(40,50,90,.5)')], sfx=[[2.2, 'boom', 1]],
      cam=cam((1.6, 6, 15), (2.2, 6.6, -3.4), to=(1.6, 6.4, 13), fov=54), autoShots=False)
st.sc('park', "Everyone looked at Tank. Nine feet tall. The bravest kid in town. Tank looked up. And went *pale.*",
      TREE(), BRANCH(), bea(3.6, -3.0, 'fly', 'cry', y=3.2), tank(-0.6, 1.2, 'idle', 'shock', ry=0.2), pip(2.0, 2.0, 'scared', 'scared', ry=-0.4),
      o={'time': 'dusk'}, crowd=CR(8, [-8, 8, -7, -5], 'shock', exprs=['shock']), fx=[FX('rain', 0), FX('tint', 0, color='rgba(40,50,90,.5)')],
      sfx=[[6.4, 'gasp', .8]], cam=cam((0.4, 6, 17), (0.6, 5.6, 0), to=(0.4, 6, 15.4), fov=54, k=1.0), autoShots=False)
st.sc('park', "Tank is scared of *heights.* And right there, in front of everyone, he started *shrinking.* Bro went from final boss to *NPC.*",
      tank(0, 1, 'scared', 'scared', s=1.75, scaleTo=1.05, scaleAt=2.2), pip(2.4, 1.6, 'shock', 'shock', ry=-0.6),
      o={'time': 'dusk'}, fx=[FX('rain', 0), FX('tint', 0, color='rgba(40,50,90,.5)')], sfx=[[2.4, 'sad', .7], [5.8, 'boom', .8]],
      cam=cam((0.6, 5.4, 13), (0.6, 4.6, 0.6), to=(0.6, 4.4, 11.4), fov=50), autoShots=False)
st.sc('park', "And I was scared too. So scared. My legs wanted to run. But I remembered. Scared... and *staying.*",
      pip(0, 1, 'idle', 'cry', at=[[5.0, 'idle', 'angry']]), o={'time': 'dusk'}, fx=[FX('rain', 0), FX('tint', 0, color='rgba(40,50,90,.4)'), FX('vignette', 0)],
      sfx=[[5.2, 'boom', .7]], cam=cam((0, 2.8, 6), (0, 2.6, 1), to=(0, 2.8, 5.2), fov=44), autoShots=False)
st.sc('park', "So I climbed. First branch. Plus *one* inch. Second branch. Plus *two.* Every branch, I got *bigger.*",
      TREE(), BRANCH(), bea(3.6, -3.0, 'fly', 'cry', y=3.2), pip(0.2, -2.4, 'fly', 'angry', y=0.2, s=0.62, scaleTo=0.9, scaleAt=0.6, to=(1.0, 3.0, -2.4)),
      o={'time': 'dusk'}, hud={0: H("MY HEIGHT:", "{n}\"", frm=37, to=58, delay=1.2, dur=6, bg='#3a8bff')},
      fx=[FX('rain', 0), FX('tint', 0, color='rgba(40,50,90,.4)'), FX('sparkle', 2.2, on='pip', r=110)], sfx=[[2.0, 'ding', .6], [4.0, 'ding', .7], [6.0, 'ding', .8]],
      cam=cam((1.6, 5, 12), (1.6, 5.4, -2.6), to=(1.6, 6.4, 11), fov=54, k=1.0), autoShots=False)
st.sc('park', "Lightning hit the branch next to us. Bea screamed. I grabbed her. And I didn't run. I *stayed.*",
      TREE(), BRANCH(), pip(2.4, -2.6, 'hug', 'angry', y=2.2, s=0.95, ry=0.6, scaleTo=1.2, scaleAt=4.8), bea(3.3, -2.9, 'hug', 'cry', y=3.0, ry=-1.0),
      o={'time': 'dusk'}, hud={0: H("MY HEIGHT:", "{n}\"", frm=58, to=76, delay=4.6, dur=1.4, bg='#3a8bff')}, fx=[FX('sparkle', 0.75, on='pip', r=140), FX('rain', 0), FX('lightning', 0.4), FX('flash', 0.4, 0.3), FX('tint', 0, color='rgba(40,50,90,.4)')], sfx=[[0.5, 'boom', 1], [1.0, 'gasp', .8]], shake=0.8,
      cam=cam((2.8, 3.4, 9), (2.8, 5.4, -3), to=(2.8, 3.6, 8), fov=52, k=1.0), autoShots=False)

# ---------------- PAYOFF ----------------
st.sc('park', "When I climbed down, the whole town was staring. Because I was six foot *four.* Tank's face? *Priceless.*",
      pip(0, 1, 'idle', 'shock', s=1.45), bea(1.8, 1.6, 'cheer', 'joy', ry=-0.6), tank(-2.4, 0.6, 'shock', 'shock', s=1.05, ry=0.5),
      o={'time': 'sunset'}, hud=H_('76"'), crowd=CR(10, [-9, 9, -6, -3.4], 'cheer', exprs=['joy', 'star']),
      sfx=[[0.4, 'bong', .8], [1.2, 'cheer', .9]], fx=[FX('confetti', 2.4)],
      cam=cam((0.2, 6.4, 15), (0.2, 5.6, 0.6), to=(0.2, 6, 13.4), fov=52), autoShots=False)
st.sc('park', "And Tank? He's my height now. My *old* height. I let him use me as an *armrest.* Once.",
      pip(0.8, 1, 'idle', 'smug', s=1.45), tank(-1.4, 1.4, 'sad', 'worried', s=0.62), o={'time': 'sunset'}, sfx=[[3.6, 'boom', .7]],
      cam=cam((0, 5.2, 13), (0, 4.6, 0.8), to=(0, 5, 12), fov=50), autoShots=False)
st.sc('room', "Being tall is great. Except Mom still makes me eat *broccoli.* Which I'm also scared of. Minus one *inch.* Bro got nerfed by a *vegetable.*",
      pip(0.6, 1, 'idle', 'scared', s=1.45, scaleTo=1.42, scaleAt=6.0), A('mom', -1.2, 0.2, 'hold', 'smile', ry=0.5, hold={'type': 'plant', 'scale': .3, 'off': [0, -2.1, .5]}),
      o={'wall': '#f0e0b0', 'furniture': ['counter', 'fridge', 'clock', 'frames'], 'cakes': False}, hud={0: H("MY HEIGHT:", "{n}\"", frm=76, to=75, delay=6.0, dur=0.3, bg='#3a8bff')},
      sfx=[[6.2, 'sad', .6]], cam=cam((-0.2, 5.4, 13), (-0.2, 4.6, 0.6), to=(-0.2, 5.2, 12), fov=50), autoShots=False)

st.save()
