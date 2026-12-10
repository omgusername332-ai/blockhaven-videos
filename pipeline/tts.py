# usage: python3 tts.py <story>  -> out/<story>/vo_<i>.wav, sets each scene's dur from the speech
import json,sys,os,re,warnings;warnings.filterwarnings('ignore')
import soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tts')
name=sys.argv[1];root=os.path.dirname(os.path.abspath(__file__));out=f"{root}/out/{name}";os.makedirs(out,exist_ok=True)
p=f"{root}/stories/{name}.json";st=json.load(open(p))
import hashlib
hsh=hashlib.md5(json.dumps([[re.sub(r'\*','',x['text']),x.get('voice'),x.get('speed')] for x in st['scenes']]+[st.get('voice'),st.get('speed'),'v2']).encode()).hexdigest()
hp=f'{out}/vo.hash'
if os.path.exists(hp) and open(hp).read()==hsh and all(os.path.exists(f'{out}/vo_{i}.wav') for i in range(len(st['scenes']))):
    print('tts cached');sys.exit(0)
k=Kokoro(f'{T}/model_quantized.onnx',f'{T}/voices.bin')
for i,sc in enumerate(st['scenes']):
    txt=re.sub(r'\*','',sc['text']);voice=sc.get('voice',st.get('voice','am_michael'));sp=sc.get('speed',st.get('speed',1.16))
    a,sr=k.create(txt,voice=voice,speed=sp,lang='en-us')
    a=np.asarray(a,dtype=np.float32);nz=np.where(np.abs(a)>0.01)[0]
    if len(nz):a=a[max(0,nz[0]-400):nz[-1]+800]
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
