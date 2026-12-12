# usage: python3 finish.py <story-name>  -> out/<name>/final.mp4 + thumb.jpg
import json,sys,os,re,subprocess,numpy as np,wave
name=sys.argv[1];root=os.path.dirname(os.path.abspath(__file__));out=f"{root}/out/{name}"
st=json.load(open(f"{root}/stories/{name}.json"))
def ts(t):h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h}:{m:02d}:{s:05.2f}"
ass=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","","[V4+ Styles]",
"Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
"Style: W,Comic Neue,124,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,9,4,5,60,60,0,1",
"Style: E,Comic Neue,142,&H004AE1FF,&H004AE1FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,10,5,5,60,60,0,1",
"Style: T,Inter Display,78,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,4,3,5,60,60,0,1",
"","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
acc=0;cuts=[];buf=[]
TOP=st.get("caps","top" if st.get("v",0)>=6 else "word")=="top"
for sc in st["scenes"]:
    words=sc["text"].split();n=len(words);vo=sc.get("vo");t0=acc+(.12 if vo else .25);t1=(t0+vo-.05) if vo else acc+sc["dur"]-.15
    wts=[len(w.strip('*'))+2.5+(4 if w.rstrip('*')[-1:] in '.,?!' else 0) for w in words];tot=sum(wts);cum=0
    for i,w in enumerate(words):
        emph=w.startswith("*");w=w.strip("*").replace("*","")
        a=t0+(t1-t0)*cum/tot;cum+=wts[i];b=t0+(t1-t0)*cum/tot if i<n-1 else acc+sc["dur"]-.05
        if TOP:
            buf.append((a,b,w,emph));end=w[-1:] in '.,?!;:' or len(buf)>=3 or i==n-1
            if end:
                cw=lambda x:x[2].lower().rstrip('.,;:"').lstrip('"');txt=" ".join((f"{{\\c&H4AE1FF&}}{cw(x)}{{\\c&HFFFFFF&}}" if x[3] else cw(x)) for x in buf)
                ass.append(f"Dialogue: 0,{ts(buf[0][0])},{ts(b)},T,,0,0,0,,{{\\pos(540,300)\\fad(40,0)}}{txt}");buf=[]
        else: ass.append(f"Dialogue: 0,{ts(a)},{ts(b)},{'E' if emph else 'W'},,0,0,0,,{{\\pos(540,1180)\\fscx70\\fscy70\\t(0,90,\\fscx100\\fscy100)}}{w}")
    cuts.append(acc);acc+=sc["dur"]
open(f"{out}/caps.ass","w").write("\n".join(ass)+"\n")
# ---- music: simple original loop, mood-based
SR=44100;dur=acc+.5;N=int(SR*dur);t=np.arange(N)/SR;mood=st.get("mood","playful")
P={"playful":(112,[0,5,7,3],False,57),"spooky":(78,[0,1,5,3],True,50),"warm":(88,[0,7,9,5],False,55),"epic":(124,[0,8,3,10],True,50),"funny":(126,[0,5,7,5],False,60)}
bpm,prog,minor,root_n=P.get(mood,P["playful"]);beat=60/bpm;bar=beat*4
f=lambda n:440*2**((n-69)/12)
mus=np.zeros(N)
third=3 if minor else 4
for k in range(int(dur/bar)+1):
    c=root_n+prog[k%4];s0=int(k*bar*SR);s1=min(N,int((k+1)*bar*SR))
    if s0>=N:break
    tt=t[s0:s1]-k*bar;env=np.minimum(1,tt*4)*np.exp(-tt*.25)
    for iv in (0,third,7):mus[s0:s1]+=.06*np.sin(2*np.pi*f(c+iv)*tt)*env
    mus[s0:s1]+=.10*np.sin(2*np.pi*f(c-12)*tt)*np.exp(-(tt%beat)*3)
    for j in range(8):  # arp
        a0=s0+int(j*beat/2*SR);a1=min(N,a0+int(beat/2*SR))
        if a0>=N:break
        ta=t[a0:a1]-t[a0];nn=c+12+[0,third,7,12,7,third,0,7][j]
        mus[a0:a1]+=.05*np.sign(np.sin(2*np.pi*f(nn)*ta))*np.exp(-ta*9)*(.6 if mood=="spooky" else 1)
for k in range(int(dur/beat)+1):  # soft kick
    s0=int(k*beat*SR);s1=min(N,s0+int(.18*SR))
    if s0>=N:break
    ta=t[s0:s1]-t[s0];mus[s0:s1]+=.22*np.sin(2*np.pi*(55+90*np.exp(-ta*30))*ta)*np.exp(-ta*18)
rng=np.random.default_rng(1)
for c in cuts[1:]:  # whoosh on cuts
    s0=int((c-.25)*SR);s1=min(N,s0+int(.45*SR));ta=np.linspace(0,1,s1-s0)
    nz=rng.standard_normal(s1-s0);nz=np.convolve(nz,np.ones(6)/6,'same');mus[s0:s1]+=.12*nz*np.sin(np.pi*ta)
mus=np.tanh(mus*1.4)*.8
import soundfile as _sf
voice=np.zeros(N)
acc2=0
for i,sc in enumerate(st['scenes']):
    vp=f'{out}/vo_{i}.wav'
    if os.path.exists(vp) and sc.get('vo'):
        v,vsr=_sf.read(vp)
        if vsr!=SR: v=np.interp(np.linspace(0,len(v),int(len(v)*SR/vsr),endpoint=False),np.arange(len(v)),v)
        s0=int((acc2+.12)*SR);v=v[:max(0,N-s0)];voice[s0:s0+len(v)]+=v
    acc2+=sc['dur']
if voice.any():
    env=np.convolve(np.abs(voice),np.ones(4410)/4410,'same');duck=1-0.6*np.clip(env*12,0,1)
    mus=mus*0.45*duck+voice*0.95
    mus=mus/max(1,np.abs(mus).max()/0.97)
# ---- meme sound effects: scene 'sfx': [[t, name, vol], ...] (t in seconds from scene start, or 'end')
def SFX(name):
    r=np.random.default_rng(7);L=lambda d:np.arange(int(SR*d))/SR
    if name=='boom':   # deep "vine boom" style hit
        tt=L(1.3);f0=72*np.exp(-tt*1.2)+38;x=np.sin(2*np.pi*np.cumsum(f0)/SR)*np.exp(-tt*2.6);x+=.5*np.sin(2*np.pi*np.cumsum(f0*2.01)/SR)*np.exp(-tt*5);return np.tanh(x*2.2)*.75
    if name=='bong':   # big bell
        tt=L(2.6);return sum(a*np.sin(2*np.pi*f*tt)*np.exp(-tt*d) for f,a,d in [(392,.5,1.1),(784,.3,1.6),(1047,.22,2.2),(1569,.12,3),(196,.25,.9)])*.8
    if name=='ding':
        tt=L(1.0);return (np.sin(2*np.pi*1568*tt)+.4*np.sin(2*np.pi*3136*tt))*np.exp(-tt*5)*.45
    if name=='pop':
        tt=L(.12);return np.sin(2*np.pi*(900-5000*tt)*tt)*np.exp(-tt*40)*.6
    if name=='whoosh':
        n=int(SR*.5);x=np.convolve(r.standard_normal(n),np.ones(8)/8,'same');return x*np.sin(np.linspace(0,np.pi,n))**2*.5
    if name=='slash':
        n=int(SR*.28);x=r.standard_normal(n);x=x-np.convolve(x,np.ones(3)/3,'same');return x*np.sin(np.linspace(0,np.pi,n))**3*.6
    if name=='scratch':  # record scratch
        tt=L(.5);x=r.standard_normal(len(tt))*np.sin(2*np.pi*(14+30*tt)*tt);x=np.convolve(x,np.ones(5)/5,'same');return x*np.exp(-tt*3)*.6
    if name=='sad':      # wah-wah-wah-waaah trombone
        out=[]
        for i,(f,d) in enumerate([(311,.38),(294,.38),(277,.38),(262,1.1)]):
            tt=L(d);vib=1+.012*np.sin(2*np.pi*6*tt)*(i==3);x=sum(np.sin(2*np.pi*f*k*vib*tt)/k for k in range(1,6));out.append(x*np.minimum(1,tt*20)*np.minimum(1,(d-tt)*8)*.22)
        return np.concatenate(out)
    if name=='crunch':
        n=int(SR*.35);x=r.standard_normal(n)*(r.random(n)>.7);return np.convolve(x,np.ones(4)/4,'same')*np.exp(-np.arange(n)/SR*9)*.9
    if name=='cheer':    # crowd roar
        n=int(SR*2.2);x=np.convolve(r.standard_normal(n),np.ones(30)/30,'same')*6;env=np.minimum(1,np.arange(n)/SR*4)*np.exp(-np.arange(n)/SR*.9);return x*env*.5
    if name=='gasp':
        n=int(SR*.6);x=np.convolve(r.standard_normal(n),np.ones(14)/14,'same')*3;return x*np.sin(np.linspace(0,np.pi,n))*.35
    if name=='fanfare':  # epic brass hype: rising chord stabs
        out=[]
        for f0,d in [(262,.22),(330,.22),(392,.22),(523,1.2)]:
            tt=L(d);x=sum(np.sign(np.sin(2*np.pi*f0*k*tt))/k**1.3 for k in (1,1.5,2,3))*np.minimum(1,tt*40)*np.exp(-tt*(1.2 if d>1 else 4));out.append(x*.25)
        tt=L(1.9);timp=np.sin(2*np.pi*65*tt)*np.exp(-tt*3)*.5;y=np.concatenate(out);y=y+timp[:len(y)];return y
    if name=='jaws':     # dun-dun... dun-dun
        out=[]
        for f0,d in [(41,.45),(44,.35),(41,.45),(44,.35)]:
            tt=L(d);x=(np.sin(2*np.pi*f0*tt)+.6*np.sin(2*np.pi*f0*2*tt)+.3*np.sign(np.sin(2*np.pi*f0*3*tt)))*np.exp(-tt*3)*np.minimum(1,tt*30);out.append(x*.6)
        return np.concatenate(out)
    if name=='banjo':    # off-key plucks
        out=[]
        for f0 in [392,440,415,494,392,370,392]:
            tt=L(.16);x=sum(np.sin(2*np.pi*f0*k*tt)*np.exp(-tt*(12+k*4))/k for k in range(1,6));out.append(x*.4)
        return np.concatenate(out)
    if name=='elevator':
        tt=L(2.4);return sum(np.sin(2*np.pi*f*tt) for f in (262,330,392,494))*.06*np.minimum(1,tt*3)*np.exp(-tt*.4)
    if name=='remix':    # sad trombone over a beat drop
        tb=SFX('sad');n=int(SR*3.2);y=np.zeros(n);y[:len(tb)]+=tb[:n]*1.2
        beat=60/128
        for k in range(int(3.2/beat*2)):
            s0=int(k*beat/2*SR);tt=L(.18)
            if s0+len(tt)>n: break
            if k%2==0: y[s0:s0+len(tt)]+=np.sin(2*np.pi*(50+120*np.exp(-tt*30))*tt)*np.exp(-tt*16)*.9
            else: y[s0:s0+len(tt)]+=r.standard_normal(len(tt))*np.exp(-tt*40)*.25
        return y
    return np.zeros(10)
acc3=0
for sc in st['scenes']:
    for e in sc.get('sfx',[]):
        tt=e[0];nm=e[1];vol=e[2] if len(e)>2 else 1
        tt=sc['dur']-.3 if tt=='end' else tt
        x=SFX(nm);x=x/max(1e-6,np.abs(x).max())*0.7*vol;s0=int((acc3+tt)*SR)
        if 0<=s0<N: x=x[:N-s0];mus[s0:s0+len(x)]+=x
    acc3+=sc['dur']
mus=mus/max(1,np.abs(mus).max()/0.97)
fade=int(.6*SR);mus[-fade:]*=np.linspace(1,0,fade)
pcm=(mus*32767).astype(np.int16)
with wave.open(f"{out}/music.wav","wb") as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm.tobytes())
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{out}/raw.mp4","-i",f"{out}/music.wav","-vf",f"scale=1080:1920:flags=lanczos,ass={out}/caps.ass","-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","44100","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",f"{out}/final.mp4"],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-ss",str(cuts[3]+1.6 if len(cuts)>3 else 1),"-i",f"{out}/final.mp4","-frames:v","1",f"{out}/thumb.jpg"],check=True)
print("done",acc,"s")
