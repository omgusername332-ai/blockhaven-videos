# usage: python3 pub2.py NNN-slug ... -> scratch pub/ with 720p copies (<14MB) + jpg + queue.json for queue page 2
# page2.json (in repo) lists the Shorts already on queue page 2 (artifact PjERLnf72W4UpTHX35j3qN).
import json,os,sys,subprocess
R=os.path.dirname(os.path.abspath(__file__));P=os.environ.get('PUB','/tmp/claude-0/s/429522261300/scratchpad/pub');os.makedirs(P,exist_ok=True)
m=json.load(open(f'{R}/meta.json'));pj=f'{R}/page2.json';nums=json.load(open(pj)) if os.path.exists(pj) else []
for name in sys.argv[1:]:
    n=name[:3];f=f'{R}/out/{name}/final.mp4'
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
    vb=max(400,int(8.4*8192/d-110))
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vf','scale=720:1280','-c:v','libx264','-preset','medium','-b:v',f'{vb}k','-maxrate',f'{vb*2}k','-bufsize',f'{vb*2}k','-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart',f'{P}/{n}.mp4'],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{R}/out/{name}/thumb.jpg','-vf','scale=360:-1',f'{P}/{n}.jpg'],check=True)
    if n not in nums: nums.append(n)
    print(n,os.path.getsize(f'{P}/{n}.mp4'))
items=[{"f":n+".mp4","p":n+".jpg","t":m[n]["t"],"d":m[n]["d"],"h":m[n]["h"],"g":m[n]["g"],"n":n} for n in nums]
json.dump(items,open(f'{P}/queue.json','w'),ensure_ascii=False,indent=1);json.dump(nums,open(pj,'w'))
print(len(items),'items on page 2')
