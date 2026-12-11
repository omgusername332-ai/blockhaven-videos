import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sb import *

st = Story('042', 'music-box-333', 'The 3:33 Music Box', 'spooky', 'Supernatural',
    "Grandma's Music Box Played By Itself at 3:33 AM… Every Night 🎶👻 #shorts",
    "Grandma June had one rule: never wind the music box. It belonged to her sister Rose. So why did it start playing by itself at 3:33 every night... and moving closer to the kitchen? 🎶\n\nWould you follow the music?",
    "#shorts #blockhaven #supernatural #ghoststory #musicbox #animation #animatedstory #storytime")

GHOST = {'skin': '#e6efff', 'shirt': '#d6e2ff', 'stripe': '#eef3ff', 'pants': '#c8d6ff', 'shoes': '#c8d6ff', 'hair': '#dfe8ff'}
GRAN = {'hair': '#dcdce6', 'shirt': '#a070c0', 'face': {'glasses': True}}
HOUSE = lambda night=True, **o: {'night': night, 'wall': '#d9a7a0', 'floor': '#8a5a3a', 'furniture': ['sofa', 'lamp', 'clock', 'frames', 'rug', 'plant'], **o}
KITCH = lambda night=True, **o: {'night': night, 'wall': '#e8d8a8', 'floor': '#b8b0a0', 'furniture': ['counter', 'fridge', 'clock', 'frames'], 'cakes': False, **o}
def milo(x, z, anim='idle', face='worried', **kw): return A('milo', x, z, anim, face, id='milo', **kw)
def gran(x, z, anim='idle', face='smile', **kw): return A('mom', x, z, anim, face, id='gran', look=GRAN, **kw)
def rose(x, z, anim='idle', face='smile', y=0.5, **kw): return A('pia', x, z, anim, face, y=y, id='rose', look=GHOST, **kw)
def BOX(x=0, z=0, y=3.2, **kw): return [P('musicbox', x, y, z, **kw), P('nametag', x, y + 0.3, z + 0.62, text='ROSE ♪', s=.42)]
def NIGHT(n, **kw): return {0: H("NIGHT:", str(n), bg='#3a2a6a', **kw), 1: H("TIME:", "3:33 AM", bg='#1d1630', pos='top2', **kw)}
CLOSE = lambda x, z, y=3.2: cam((x + 0.4, y + 1.4, z + 4.2), (x, y + 0.3, z), to=(x + 0.2, y + 1.2, z + 3.4), fov=38)

# ---------- ACT 1 ----------
st.sc('room', "Every night at three thirty-three, Grandma's music box moved *one* *room* *closer* to the kitchen. And I'm the kid who sleeps *with* *the* *light* *on.*",
      *BOX(0.9, 1.8, 0.02), rose(-0.7, -0.2, 'point', 'worried', ry=0.6), o=HOUSE(), hud=NIGHT(4), cam=cam((0, 4, 10), (0.1, 3, 0.6), to=(0.1, 3.8, 9), fov=50), autoShots=False,
      fx=[FX('vignette', 0), FX('sparkle', 0.3, x=.62, y=.66, r=110), FX('glitch', 3.2, 0.4)])
st.sc('street', "I was staying a whole week at Grandma June's. Cookies. Puzzles. Bed by nine. My night-light. And one strange *rule.*",
      milo(-1.6, 2, 'wave', 'happy', ry=0.4), gran(1.6, 1.6, 'wave', 'smile', ry=-0.4), o={'time': 'afternoon', 'shops': shops('FLOWERS')},
      cards=[CARD("GRANDMA'S HOUSE", 0.2, sub='7 NIGHTS', dur=1.6, y=.14)], hud={0: None, 1: None})
st.sc('room', "On the shelf sat a tiny silver music box. Never wind that, Grandma said softly. It was my sister *Rose's.*",
      gran(-1.6, 0.4, 'talk', 'sad', ry=0.5), milo(1.8, 0.8, 'idle', 'smile', ry=-0.5), *BOX(0, -4.6, 3.6), o=HOUSE(False),
      fx=[FX('ring', 2.4, 1.2, x=.5, y=.42, color='#ffcd1f')])
st.sc('room', "What happened to Rose? I asked. Grandma just smiled... and changed the *subject.*",
      gran(0, 1, 'idle', 'sad'), o=HOUSE(False), fx=[FX('vignette', 1.4)])

# ---------- ACT 2: 3:33 ----------
st.sc('room', "That night, I woke up to music. Tiny, tinkly music. The clock said *three* *thirty-three.*",
      milo(0, 0.4, 'sleep', 'sleep', at=[[1.6, 'shock', 'shock']]), o={'night': True, 'furniture': ['bed', 'lamp', 'clock', 'poster'], 'blanket': '#5a8ad6'},
      hud=NIGHT(1), fx=[FX('vignette', 0), FX('bubble', 0.8, pos=[0, 7, -2], text='♪ ♫ ♪', size=46)])
st.sc('room', "I tiptoed downstairs, holding a candle like a sword. The music box was open. Playing. *All* *by* *itself.*",
      *BOX(0, -4.6, 3.6), milo(3.4, 1.6, 'hold', 'scared', ry=-2.4, hold={'type': 'candle', 'off': [0, -2.1, .35], 'power': 1.6}), o=HOUSE(), cam=cam((1.6, 5.2, 10), (1.2, 3.8, -2), to=(1.8, 5, 9.2), fov=50), autoShots=False, fx=[FX('vignette', 0), FX('sparkle', 0.6, x=.5, y=.55, r=100)])
st.sc('room', "Then it snapped shut. *Click.* Silence.",
      milo(0, 1.6, 'scared', 'scared', ry=BACK), *BOX(0, -4.6, 3.6), o=HOUSE(), fx=[FX('flash', 0.6, 0.15), FX('zoom', 0.6, 0.6)])
st.sc('room', "Night two. Three thirty-three. Music again. But this time... the box wasn't on the shelf. It was on the *table.*",
      *BOX(0, 1, 2.02), P('box', 0, 1.02, 1, w=3, h=2, d=2, color='#7a4a2a'), o=HOUSE(), cam=cam((3, 5, 6), (0, 2.6, 1), to=(2.4, 4.4, 5)), autoShots=False,
      hud=NIGHT(2), fx=[FX('ring', 1.8, 1.2, x=.5, y=.6, color='#ff3b3b')])
st.sc('room', "Night three. On the floor. By the *hallway.* And the little dancer inside was pointing toward the *kitchen.*",
      *BOX(4, 2.6, 0.02), o=HOUSE(), cam=cam((1.4, 2.6, 6), (4, 0.6, 2.6), to=(2, 2.2, 5.2), fov=38), autoShots=False,
      hud=NIGHT(3), fx=[FX('vignette', 0), FX('speed', 1.8, 1.4, dir='h')])
st.sc('room', "So I set up my phone to film the shelf all night. Whatever was moving it... I'd *see* *it.*",
      milo(3.2, 1.4, 'point', 'angry', ry=-2.4), P('phone', 0.4, 3.4, -1.6, scale=1.6), *BOX(0, -4.6, 3.6), o=HOUSE(), cam=cam((0.6, 6, 11), (0.6, 3.6, -2.6), to=(0.8, 5.8, 10.2), fov=50), autoShots=False, fx=[FX('vignette', 0)])

# ---------- ACT 3: Rose ----------
st.sc('room', "In the morning I pressed play. Three thirty-two. Nothing. Three thirty-three...",
      milo(3, 1.6, 'idle', 'worried', ry=-2.6), P('tv', 0, 4.6, -5.7, lines=['REC 3:32 AM', '...'], bg='#1d1630', ink='#ffffff'), o=HOUSE(False, tvX=0, furniture=['sofa', 'lamp', 'clock', 'rug']),
      cam=cam((0.4, 5.6, 6.8), (0.4, 4.4, -5.7), to=(0.5, 5.5, 6.2), fov=48), autoShots=False,
      hud={0: H("TIME:", "3:3{n} AM", frm=1, to=3, delay=0.6, bg='#1d1630'), 1: None})
st.sc('room', "A girl. Glowing. Pigtails. Winding the music box with tiny see-through *hands.*",
      rose(0, -2.6, 'idle', 'smile'), *BOX(0, -4.6, 3.6), o=HOUSE(), cam=cam((0, 5.2, 3.6), (0, 4.4, -2.6), to=(0, 5, 2.8), fov=40), autoShots=False,
      fx=[FX('glitch', 0.2, 0.5), FX('sparkle', 0.4, x=.5, y=.45, r=170)])
st.sc('room', "I showed Grandma. Her hands started to *shake.* That's Rose, she whispered. Age ten. *Exactly* *like* *I* *remember* *her.*",
      gran(-1.6, 0.6, 'shock', 'cry', ry=0.5), milo(1.8, 0.8, 'idle', 'worried', ry=-0.5), o=HOUSE(False), fx=[FX('vignette', 0.8)], hud={0: None})
st.sc('room', "When we were little, Rose played that box to wake me up for school. Every morning. Until the winter she got *sick.*",
      gran(0, 1, 'sad', 'cry'), *BOX(-2.4, -4.6, 3.6), o=HOUSE(False), fx=[FX('tint', 0, color='rgba(120,90,60,.22)'), FX('vignette', 0)])
st.sc('room', "So why is she waking us up *now?*",
      milo(0, 1, 'idle', 'worried'), o=HOUSE(False), fx=[FX('zoom', 0.6, 1)])

# ---------- ACT 4: the warning ----------
st.sc('room', "Night four. Three thirty-three. The music wasn't tinkly anymore. It was *LOUD.* And it was coming from the *dark* *kitchen.*",
      milo(0, 0.4, 'shock', 'scared'), o={'night': True, 'furniture': ['bed', 'lamp', 'clock'], 'blanket': '#5a8ad6'}, hud=NIGHT(4),
      fx=[FX('bubble', 0.4, pos='milo', text='♪♫♪♫♪!!', size=52), FX('glitch', 0.6, 0.6), FX('zoom', 0.4, 1.2)])
st.sc('room', "The kid who sleeps with the light on... walked into the dark. The box was in the doorway. Snapping open and shut. *Follow* *me.*",
      *BOX(0.6, 2, 0.02), rose(-1.8, 0, 'point', 'worried', ry=0.6), milo(2.6, 3.6, 'sneak', 'scared', ry=-2.6), o=KITCH(), cam=cam((3.6, 4.6, 10.4), (0, 2.6, 0.6), to=(3.2, 4.4, 9.4), fov=46), autoShots=False, fx=[FX('flash', 0.6, 0.12), FX('flash', 1.4, 0.12), FX('sparkle', 0.6, x=.3, y=.45, r=120)])
st.sc('room', "Then I smelled it. Like rotten eggs. The old stove knob was turned on just a crack. *Gas.*",
      milo(-1.8, 1.4, 'scared', 'shock', ry=0.5), P('sign', 2, 0, -3.6, lines=['STOVE', '⚠ GAS ON'], lift=3.2, w=2.2, h=1.4, bg='#ffe0e0', ink='#c0283a', posts=False), o=KITCH(), cam=cam((0, 5, 11), (0.2, 3.6, -1.2), to=(0.1, 4.8, 10), fov=50), autoShots=False, hud={2: H("GAS LEVEL:", "{n}%", frm=12, to=78, delay=0.4, bg='#e0283a', pos='top3')},
      fx=[FX('tint', 0, color='rgba(120,200,60,.16)'), FX('ring', 1.8, 1.4, x=.5, y=.6, color='#ff3b3b')])
st.sc('room', "GRANDMA! WAKE UP! I grabbed her hand and we ran out the front door in our *pajamas.*",
      milo(-3, 1, 'run', 'scared', to=(6, 1), ry=RIGHT), gran(-5.4, 1.2, 'run', 'shock', to=(3.6, 1.2), ry=RIGHT), o=HOUSE(),
      cam=cam((0, 5, 10), (0, 4, 0), to=(0.6, 5, 9)), autoShots=False,
      fx=[FX('speed', 0.2, 2.2, dir='h'), FX('bubble', 0.4, pos='milo', text='WAKE UP!', size=44)])
st.sc('street', "The fire truck came in four minutes. The firefighter shook his head. Another hour... and this house wouldn't be *here.*",
      P('truck', 6, 0, -1, color='#e0283a', rot=[0, -1.57, 0]), A('dad', -1.2, 1.4, 'talk', 'neutral', ry=0.5, look={'shirt': '#2a2a3a', 'cap': '#e0283a'}),
      gran(-4, 1.8, 'idle', 'shock', ry=0.6), milo(-5.8, 2.2, 'idle', 'worried', ry=0.6), o={'time': 'night', 'shops': shops('FLOWERS')}, hud={0: None, 1: None, 2: H("GAS LEVEL:", "0% ✓", bg='#3ecf6e', pos='top3')},
      cam=cam((-3, 5.4, 12), (1.6, 3, -1), to=(-2, 5, 10.6)), autoShots=False,
      fx=[FX('lightning', 0, color='rgba(255,40,40,.18)')])

# ---------- ACT 5: payoff ----------
st.sc('street', "Grandma looked back at the house. In the window, a little glowing girl was *waving.*",
      rose(0, -2.4, 'wave', 'joy', y=3.4), P('box', 0, 4.62, -3.2, w=16, h=9.2, d=.4, color='#d9a7a0'), P('box', 0, 5.6, -2.98, w=3.4, h=3.8, d=.1, color='#ffd27a'), gran(3.6, 5, 'idle', 'cry', ry=-2.7),
      o={'time': 'night', 'shops': shops('FLOWERS')}, cam=cam((2, 4.6, 16), (0, 5.6, -2.4), to=(1.8, 4.8, 15), fov=46), autoShots=False,
      fx=[FX('sparkle', 0, x=.5, y=.42, r=170), FX('vignette', 0)])
st.sc('street', "Still waking me up, Rosie, Grandma laughed through her tears. Sixty-five years... and you're still *never* *late.*",
      gran(0, 1, 'laugh', 'cry'), milo(2.6, 1.4, 'idle', 'smile', ry=-0.4), o={'time': 'night', 'shops': shops('FLOWERS')}, fx=[FX('hearts', 1.4)])
st.sc('room', "Grandma got a brand-new stove. And a gas detector. And the music box never played at three thirty-three *again.*",
      gran(-1.4, 1, 'cheer', 'joy'), milo(1.6, 1.2, 'cheer', 'happy'), o=KITCH(False), hud={0: H("NIGHTS SILENT:", "{n}", frm=0, to=30, delay=0.6, bg='#3ecf6e'), 1: None, 2: None},
      fx=[FX('confetti', 0.6)])
st.sc('room', "Except once. On Grandma's birthday. At *noon.* Playing Happy Birthday... a song that box was never *built* *to* *play.*",
      *BOX(0, 1, 2.02), P('box', 0, 1.02, 1, w=3, h=2, d=2, color='#7a4a2a'), P('cake', 1.8, 2.2, 1), o=KITCH(False), cam=cam((3, 5, 6), (0, 2.6, 1), to=(2.2, 4.2, 4.6)), autoShots=False,
      fx=[FX('sparkle', 0.4, x=.5, y=.6, r=140), FX('bubble', 1.6, pos=[0, 4.4, 1], text='♪ Happy Birthday ♪', size=36)],
      cards=[CARD('HAPPY BIRTHDAY', 4.2, sub='LOVE, ROSE', dur=2.2, color='#b0c4ff')])

st.save()
