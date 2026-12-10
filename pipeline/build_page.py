# Rebuilds /home/user/youtube/queue/queue.json for queue page 2: finished local mp4s + already-published page-2 entries,
# minus everything already on page 1 (page1.json, 21 Shorts 001-021). Page 1 is full (256 MB per artifact version).
import json,os,glob
Q='/home/user/youtube/queue';m=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'meta.json')))
p1=set(x['n'] for x in json.load(open(f'{Q}/page1.json'))) if os.path.exists(f'{Q}/page1.json') else set()
nums=set(os.path.basename(f)[:3] for f in glob.glob(f'{Q}/[0-9][0-9][0-9].mp4'))
pub=f'{Q}/page2.json'
if os.path.exists(pub): nums|=set(x['n'] for x in json.load(open(pub)))
items=[]
for n in sorted(nums-p1):
    x=m.get(n)
    if x: items.append({"f":n+".mp4","p":n+".jpg","t":x["t"],"d":x["d"],"h":x["h"],"g":x["g"],"n":n})
json.dump(items,open(f'{Q}/queue.json','w'),ensure_ascii=False,indent=1);json.dump(items,open(pub,'w'),ensure_ascii=False,indent=1);print(len(items),'items on page 2')
