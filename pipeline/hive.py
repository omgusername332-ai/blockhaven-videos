import urllib.parse
# Hive Notes helper. The bot key is injected by the environment's network proxy; no key lives in code.
import json,sys,urllib.request,urllib.error
B="https://hivenotes.omgusername332.workers.dev/api/v1"
def req(m,p,d=None):
    r=urllib.request.Request(B+p,method=m,data=json.dumps(d).encode() if d is not None else None,headers={"Authorization":"Bearer proxy-injected","Content-Type":"application/json","User-Agent":"curl/8.5.0"})
    try:
        with urllib.request.urlopen(r,timeout=30) as x: return x.status,json.loads(x.read() or b"{}")
    except urllib.error.HTTPError as e:
        t=e.read()
        try: return e.code,json.loads(t or b"{}")
        except Exception: return e.code,{"raw":t[:300].decode("utf8","replace")}
def note_id(title):
    s,n=req("GET","/notes/"+urllib.parse.quote(title));return n.get('id') or n.get('note',{}).get('id')
def append(title,text): return req("POST",f"/notes/{note_id(title)}/append",{"text":text})
if __name__=="__main__":
    import urllib.parse
    if sys.argv[1]=="get": print(json.dumps(req("GET","/notes/"+urllib.parse.quote(sys.argv[2]))[1],indent=1)[:20000])
    elif sys.argv[1]=="append": s,r=append(sys.argv[2],sys.stdin.read()); print(s, r.get("changed"), len(r.get("added",[])), "lines added")
