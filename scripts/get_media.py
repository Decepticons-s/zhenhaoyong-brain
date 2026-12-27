import json,sys,urllib.request,os,time
from concurrent.futures import ThreadPoolExecutor
S=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'.local/cache')
L=json.load(open(S+'/list.json')); idx=[int(i) for i in sys.argv[1:]]
H={'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/140 Safari/537.36','Referer':'https://www.douyin.com/'}
def fix(u): return 'https:'+u if u.startswith('//') else u
def one(i):
    x=L[i]; out=[]
    c=[(f'{x["id"]}_{n}.img',[u]) for n,u in enumerate(x['imgs'])] if x['imgs'] else [(x['id']+'.media',[u for u in (x['audio'],x['low'],x['play']) if u])]
    for name,us in c:
        p=f'{S}/{name}'
        if os.path.exists(p) and os.path.getsize(p)>1000: out.append('cached'); continue
        for u in us:
            try:
                r=urllib.request.urlopen(urllib.request.Request(fix(u),headers=H),timeout=20); t=time.time(); n=0
                with open(p+'.part','wb') as f:
                    while b:=r.read(1<<18):
                        f.write(b); n+=len(b)
                        if time.time()-t>900: raise TimeoutError('slow')
                os.rename(p+'.part',p); out.append((r.headers.get('Content-Type'),n)); break
            except Exception as e: out.append(repr(e)[:80])
    return i,out
with ThreadPoolExecutor(3) as ex:
    for r in ex.map(one,idx): print(*r)
