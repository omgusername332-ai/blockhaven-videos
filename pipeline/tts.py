# usage: python3 tts.py <story>  -> out/<story>/vo_<i>.wav, sets each scene's dur from the speech
import json,sys,os,re,warnings;warnings.filterwarnings('ignore')
import soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tts')
name=sys.argv[1];root=os.path.dirname(os.path.abspath(__file__));out=f"{root}/out/{name}";os.makedirs(out,exist_ok=True)
p=f"{root}/stories/{name}.json";st=json.load(open(p))
import hashlib
hsh=hashlib.md5(json.dumps([[re.sub(r'\*','',x['text']),x.get('voice'),x.get('speed'),x.get('vparts'),x.get('pitch')] for x in st['scenes']]+[st.get('voice'),st.get('speed'),st.get('pitch'),'v3']).encode()).hexdigest()
hp=f'{out}/vo.hash'
if os.path.exists(hp) and open(hp).read()==hsh and all(os.path.exists(f'{out}/vo_{i}.wav') for i in range(len(st['scenes']))):
    print('tts cached');sys.exit(0)
k=Kokoro(f'{T}/model_quantized.onnx',f'{T}/voices.bin')
def style(v):
    # "am_echo" or a blend "am_echo*0.6+am_puck*0.4"
    if '+' not in v and '*' not in v: return v
    out=None
    for part in v.split('+'):
        n,w=(part.split('*')+['1'])[:2];x=k.get_voice_style(n)*float(w);out=x if out is None else out+x
    return out
def say(txt,voice,sp,pitch=0):
    a,sr=k.create(txt,voice=style(voice),speed=sp,lang='en-us')
    a=np.asarray(a,dtype=np.float32)
    if pitch:
        import librosa;a=librosa.effects.pitch_shift(a,sr=sr,n_steps=pitch).astype(np.float32)
    nz=np.where(np.abs(a)>0.01)[0]
    if len(nz):a=a[max(0,nz[0]-400):nz[-1]+800]
    return a,sr
for i,sc in enumerate(st['scenes']):
    txt=re.sub(r'\*','',sc['text']);voice=sc.get('voice',st.get('voice','am_michael'));sp=sc.get('speed',st.get('speed',1.16));pitch=sc.get('pitch',st.get('pitch',0))
    parts=sc.get('vparts') or [[None,txt]]
    segs=[]
    for pv,pt in parts:
        pt=re.sub(r'\*','',pt).strip()
        if not pt: continue
        # character lines: own voice, a bit faster and with more energy; narrator otherwise
        a,sr=say(pt,pv or voice,sp*(1.06 if pv else 1),pitch if not pv else 0)
        segs+= [a,np.zeros(int(sr*(0.07 if pv else 0.04)),dtype=np.float32)]
    a=np.concatenate(segs[:-1]) if segs else np.zeros(2400,dtype=np.float32)
    sf.write(f"{out}/vo_{i}.wav",a,sr);L=len(a)/sr
    sc['vo']=round(L,3);sc['dur']=round(max(sc.get('minDur',0),L+0.32),2)
fresh=json.load(open(p))
for a,b in zip(fresh['scenes'],st['scenes']): a['vo']=b['vo'];a['dur']=b['dur']
json.dump(fresh,open(p,'w'),indent=1)
open(hp,'w').write(hsh)
for f in ('raw.mp4','final.mp4'):
    fp=f'{out}/{f}'
    if os.path.exists(fp): os.remove(fp)
print('tts done',sum(s['dur'] for s in st['scenes']))
