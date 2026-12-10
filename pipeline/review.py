# usage: python3 review.py NNN-name [n]  -> out/NNN/review.jpg contact sheet + audio stats
import sys,subprocess,json,os,re
name=sys.argv[1];n=int(sys.argv[2]) if len(sys.argv)>2 else 14;out=f"{os.path.dirname(os.path.abspath(__file__))}/out/{name}";f=f"{out}/final.mp4"
d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).strip())
fs=[]
for i in range(n):
    t=d*(i+.5)/n;p=f"{out}/rv_{i}.jpg";subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',f,'-frames:v','1','-vf','scale=270:-1',p],check=True);fs.append(p)
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'tile.py'),f"{out}/review.jpg",'7',*fs],check=True)
a=subprocess.run(['ffmpeg','-i',f,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
print(name,f'{d:.1f}s',' '.join(re.findall(r'(mean_volume: \S+ dB|max_volume: \S+ dB)',a)))
