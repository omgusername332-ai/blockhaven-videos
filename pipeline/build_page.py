# Rebuilds /home/user/youtube/queue/queue.json: entries already on the page (published.json) + local finished mp4s.
import json,os,glob
Q='/home/user/youtube/queue';m=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'meta.json')))
nums=set(os.path.basename(f)[:3] for f in glob.glob(f'{Q}/[0-9][0-9][0-9].mp4'))
pub=f'{Q}/published.json'
if os.path.exists(pub): nums|=set(x['n'] for x in json.load(open(pub)))
items=[]
for n in sorted(nums):
    x=m.get(n)
    if x: items.append({"f":n+".mp4","p":n+".jpg","t":x["t"],"d":x["d"],"h":x["h"],"g":x["g"],"n":n})
json.dump(items,open(f'{Q}/queue.json','w'),ensure_ascii=False,indent=1);json.dump(items,open(pub,'w'),ensure_ascii=False,indent=1);print(len(items),'items')
