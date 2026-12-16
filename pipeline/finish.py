# usage: python3 finish.py <story-name>  -> out/<name>/final.mp4 + thumb.jpg
import json,sys,os,re,subprocess,numpy as np,wave
name=sys.argv[1];root=os.path.dirname(os.path.abspath(__file__));out=f"{root}/out/{name}"
st=json.load(open(f"{root}/stories/{name}.json"))
def ts(t):h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h}:{m:02d}:{s:05.2f}"
ass=["[Script Info]","ScriptType: v4.00+","PlayResX: 1080","PlayResY: 1920","","[V4+ Styles]",
"Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
"Style: W,Inter Display Black,118,&H004FFFE9,&H004FFFE9,&H00301217,&H00301217,-1,0,0,0,100,100,0,0,1,10,6,5,60,60,0,1",
"Style: E,Inter Display Black,136,&H00FFFFFF,&H00FFFFFF,&H00301217,&H00301217,-1,0,0,0,100,100,0,0,1,11,7,5,60,60,0,1",
"","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
acc=0;cuts=[]
V5=st.get('v',0)>=5
if V5:  # refs style: white lowercase phrase chunks (<=3 words), black outline, timed to the real speech
    ass[8]="Style: W,Inter Display Black,86,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,5,60,60,0,1"
    ass[9]="Style: E,Inter Display Black,86,&H004FFFE9,&H004FFFE9,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,5,60,60,0,1"
V6=st.get('v',0)>=6
if V6:  # v6 = exactly the refs' caption look: small bold white words high on screen, thin dark outline + soft shadow, no colour, no pop
    ass[8]="Style: W,Inter Display,66,&H00FFFFFF,&H00FFFFFF,&H00202020,&H78000000,-1,0,0,0,100,100,0,0,1,2.6,2.2,5,60,60,0,1"
for sc in st["scenes"]:
    words=sc["text"].split();n=len(words);vo=sc.get("vo");off=sc.get("voOff",.12)
    if V5 and sc.get("words") and len(sc["words"])==n:
        wt=sc["words"];chunks=[];cur=[]
        for i,w in enumerate(words):
            cur.append(i)
            if len(cur)>=3 or w.rstrip('*"')[-1:] in '.,?!;:' or i==n-1:chunks.append(cur);cur=[]
        for ci,ch in enumerate(chunks):
            a=acc+off+wt[ch[0]][0];b=acc+off+(wt[chunks[ci+1][0]][0] if ci+1<len(chunks) else sc["dur"]-.02)
            txt=" ".join(("{\\c&H4FFFE9&}"+words[i].strip("*").lower()+"{\\c&HFFFFFF&}") if words[i].startswith("*") else words[i].lower() for i in ch)
            if V6:
                txt=" ".join(words[i].replace("*","").lower().strip('"') for i in ch);ass.append(f"Dialogue: 0,{ts(a)},{ts(b)},W,,0,0,0,,{{\\pos(540,330)}}{txt}");continue
            ass.append(f"Dialogue: 0,{ts(a)},{ts(b)},W,,0,0,0,,{{\\pos(540,560)\\fscx86\\fscy86\\t(0,80,\\fscx100\\fscy100)}}{txt}")
        cuts.append(acc);acc+=sc["dur"];continue
    t0=acc+(off if vo else .25);t1=(t0+vo-.05) if vo else acc+sc["dur"]-.15
    wts=[len(w.strip('*'))+2.5+(4 if w.rstrip('*')[-1:] in '.,?!' else 0) for w in words];tot=sum(wts);cum=0
    for i,w in enumerate(words):
        emph=w.startswith("*");w=w.strip("*").replace("*","")
        a=t0+(t1-t0)*cum/tot;cum+=wts[i];b=t0+(t1-t0)*cum/tot if i<n-1 else acc+sc["dur"]-.05
        ass.append(f"Dialogue: 0,{ts(a)},{ts(b)},{'E' if emph else 'W'},,0,0,0,,{{\\pos(540,1180)\\fscx70\\fscy70\\t(0,90,\\fscx100\\fscy100)}}{w}")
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
        s0=int((acc2+sc.get('voOff',.12))*SR);v=v[:max(0,N-s0)];voice[s0:s0+len(v)]+=v
    acc2+=sc['dur']
if voice.any():
    env=np.convolve(np.abs(voice),np.ones(4410)/4410,'same');duck=1-0.6*np.clip(env*12,0,1)
    mus=mus*0.45*duck+voice*0.95
    mus=mus/max(1,np.abs(mus).max()/0.97)
fade=int(.6*SR);mus[-fade:]*=np.linspace(1,0,fade)
pcm=(mus*32767).astype(np.int16)
with wave.open(f"{out}/music.wav","wb") as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm.tobytes())
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{out}/raw.mp4","-i",f"{out}/music.wav","-vf",f"scale=1080:1920:flags=lanczos,ass={out}/caps.ass","-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-af","loudnorm=I=-14:TP=-1.5:LRA=11","-ar","44100","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",f"{out}/final.mp4"],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-ss",str(cuts[3]+1.6 if len(cuts)>3 else 1),"-i",f"{out}/final.mp4","-frames:v","1",f"{out}/thumb.jpg"],check=True)
print("done",acc,"s")
