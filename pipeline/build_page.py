import json,os,glob
Q='/home/user/youtube/queue';m=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'meta.json')))
items=[]
for f in sorted(glob.glob(f'{Q}/[0-9][0-9][0-9].mp4')):
    n=os.path.basename(f)[:3];x=m.get(n)
    if x: items.append({"f":n+".mp4","p":n+".jpg","t":x["t"],"d":x["d"],"h":x["h"],"g":x["g"],"n":n})
json.dump(items,open(f'{Q}/queue.json','w'),ensure_ascii=False,indent=1);print(len(items),'items')
