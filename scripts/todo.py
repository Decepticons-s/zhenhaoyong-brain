"""列出处理进度：已存 raw 的算已收录，其余为待处理。用法: todo.py [-v]"""
import json,os,re,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ids=set()
for d in ('收藏','喜欢'):
    for n in os.listdir(f'{R}/vault/raw/{d}'):
        if n.endswith('.md'):
            m=re.search(r'^id: "(\d+)"',open(f'{R}/vault/raw/{d}/{n}').read(),re.M)
            if m: ids.add(m[1])
L=json.load(open(R+'/data/items.json')); t=[x for x in L if x['id'] not in ids]
print(f"共 {len(L)}，已收录 {len(L)-len(t)}，待处理 {len(t)}")
print('待处理序号:',*[x['序号'] for x in t])
if '-v' in sys.argv:
    for x in t: print(x['序号'],x['来源'],x['类型'],f"{x['秒']}s",x['作者'],'|',x['文案'].replace('\n',' ')[:60])
