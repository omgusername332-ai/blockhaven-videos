# usage: python3 tts.py <story>  -> out/<story>/vo_<i>.wav, sets each scene's dur from the speech
# v7: full-precision Kokoro (no quantization stutter), long internal pauses squeezed, 8 ms crossfades between parts,
# and per-scene "speech" timings [t0,t1,actorId,envelope] so only the character who is talking moves their mouth.
# Character line syntax (sb.py): <<voice[~semitones][@actorId]|line>>, e.g. <<af_nicole~2.5@june|Seven!>>
import json,sys,os,re,warnings;warnings.filterwarnings('ignore')
import soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tts')
name=sys.argv[1];root=os.path.dirname(os.path.abspath(__file__));out=f"{root}/out/{name}";os.makedirs(out,exist_ok=True)
p=f"{root}/stories/{name}.json";st=json.load(open(p))
import hashlib
hsh=hashlib.md5(json.dumps([[re.sub(r'\*','',x['text']),x.get('voice'),x.get('speed'),x.get('vparts'),x.get('pitch')] for x in st['scenes']]+[st.get('voice'),st.get('speed'),st.get('pitch'),'v7']).encode()).hexdigest()
hp=f'{out}/vo.hash'
if os.path.exists(hp) and open(hp).read()==hsh and all(os.path.exists(f'{out}/vo_{i}.wav') for i in range(len(st['scenes']))):
    print('tts cached');sys.exit(0)
MODEL=f'{T}/model.onnx' if os.path.exists(f'{T}/model.onnx') else f'{T}/model_quantized.onnx'
k=Kokoro(MODEL,f'{T}/voices.bin')
def style(v):
    # "am_echo" or a blend "am_echo*0.6+am_puck*0.4"
    if '+' not in v and '*' not in v: return v
    out=None
    for part in v.split('+'):
        n,w=(part.split('*')+['1'])[:2];x=k.get_voice_style(n)*float(w);out=x if out is None else out+x
    return out
def squeeze(a,sr,maxgap):
    """shorten silences inside a clip that are longer than maxgap seconds (random mid-sentence pauses)"""
    fr=int(sr*.01);n=len(a)//fr
    if n<3: return a
    rms=np.sqrt(np.mean(a[:n*fr].reshape(n,fr)**2,axis=1));quiet=rms<max(.004,rms.max()*.02)
    keep=np.ones(len(a),bool);i=0;mg=int(maxgap*100)
    while i<n:
        if quiet[i]:
            j=i
            while j<n and quiet[j]: j+=1
            if j-i>mg and i>0 and j<n:
                cut0=(i+mg//2)*fr;cut1=(j-mg//2)*fr;keep[cut0:cut1]=False
            i=j
        else: i+=1
    return a[keep]
def say(txt,voice,sp,pitch=0,maxgap=.24):
    a,sr=k.create(txt,voice=style(voice),speed=sp,lang='en-us')
    a=np.asarray(a,dtype=np.float32)
    if pitch:
        import librosa;a=librosa.effects.pitch_shift(a,sr=sr,n_steps=pitch,res_type='soxr_hq').astype(np.float32)
    nz=np.where(np.abs(a)>0.008)[0]
    if len(nz):a=a[max(0,nz[0]-300):nz[-1]+600]
    a=squeeze(a,sr,maxgap)
    f=min(len(a)//2,int(sr*.008));
    if f>0:
        r=np.linspace(0,1,f,dtype=np.float32);a[:f]*=r;a[-f:]*=r[::-1]
    return a,sr
def envelope(a,sr):
    fr=int(sr/50);n=max(1,len(a)//fr);rms=np.sqrt(np.mean(a[:n*fr].reshape(n,fr)**2,axis=1)) if len(a)>=fr else np.zeros(1)
    m=np.percentile(rms,95) or 1
    return ''.join(str(int(min(9,x/m*9))) for x in rms)
for i,sc in enumerate(st['scenes']):
    txt=re.sub(r'\*','',sc['text']);voice=sc.get('voice',st.get('voice','am_michael'));sp=sc.get('speed',st.get('speed',1.16));pitch=sc.get('pitch',st.get('pitch',0))
    parts=sc.get('vparts') or [[None,txt]]
    segs=[];speech=[];pos=0;sr=24000
    for pv,pt in parts:
        pt=re.sub(r'\*','',pt).strip()
        if not pt: continue
        actor=None;ppitch=None;vname=pv
        if pv:
            if '@' in pv: vname,actor=pv.split('@',1)
            if '~' in vname: vname,ps=vname.split('~',1);ppitch=float(ps)
            vname=vname or voice
        # character lines: own voice, a touch faster; narrator otherwise
        a,sr=say(pt,vname or voice,sp*(1.04 if pv else 1),(ppitch or 0) if pv else pitch)
        if segs:
            gap=np.zeros(int(sr*(0.12 if pv or segs[-1][1] else 0.06)),dtype=np.float32);segs.append((gap,None));pos+=len(gap)
        if actor: speech.append([round(pos/sr,3),round((pos+len(a))/sr,3),actor,envelope(a,sr)])
        segs.append((a,pv));pos+=len(a)
    a=np.concatenate([s for s,_ in segs]) if segs else np.zeros(2400,dtype=np.float32)
    sf.write(f"{out}/vo_{i}.wav",a,sr);L=len(a)/sr
    sc['vo']=round(L,3);sc['dur']=round(max(sc.get('minDur',0),L+0.26),2);sc['speech']=speech
fresh=json.load(open(p))
for a,b in zip(fresh['scenes'],st['scenes']): a['vo']=b['vo'];a['dur']=b['dur'];a['speech']=b['speech']
json.dump(fresh,open(p,'w'),indent=1)
open(hp,'w').write(hsh)
for f in ('raw.mp4','final.mp4'):
    fp=f'{out}/{f}'
    if os.path.exists(fp): os.remove(fp)
print('tts done',sum(s['dur'] for s in st['scenes']))
