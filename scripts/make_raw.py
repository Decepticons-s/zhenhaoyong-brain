"""用法: make_raw.py 清单.json 转写目录 raw目录 序号...
按 data/items.json 的来源写入 raw目录/收藏 或 raw目录/喜欢；已存在的 raw 文件不覆盖。
图文的图片文字、文章正文放在 转写目录/<id>.img.md，有就写入。"""
import json,sys,re,os,datetime
lst,tr,out=sys.argv[1:4]; L=json.load(open(lst))
SRC={x['id']:x['来源'] for x in json.load(open(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/data/items.json'))}
ARTICLES={'7660535602802117922'}  # 长文章，不是视频
def chap(c):
    if isinstance(c,dict): c=c.get('list') or []
    return [f"- [{int(x['timestamp'])//60000:02d}:{int(x['timestamp'])//1000%60:02d}] **{x.get('desc','')}** {x.get('detail','')}".rstrip() for x in (c or []) if isinstance(x,dict) and 'timestamp' in x]
for i in map(int,sys.argv[4:]):
    x=L[i]; d=x['desc'] or x['title']; img=bool(x['imgs'])
    t=re.sub(r'#\S+|@\S+','',d); t=re.sub(r'[\\/:*?"<>|#^\[\]\n\r\t]+',' ',t); t=re.sub(r'\s+',' ',t).strip()[:28].strip(' .。') or (x['author'] or '无标题')
    src=SRC[x['id']]; art=x.get('type')==163 or x['id'] in ARTICLES; p=f"{out}/{src}/{t} ({x['id'][-5:]}).md"
    if os.path.exists(p): print('已存在',p); continue
    ab=x['abs'] if isinstance(x['abs'],str) else (x['chapters'].get('chapterAbstract') if isinstance(x['chapters'],dict) else '') or ''
    tf=f"{tr}/{x['id']}.txt"; tx=open(tf).read().strip() if os.path.exists(tf) else ''
    kind='article' if art else 'note' if img else 'video'; ip=f"{tr}/{x['id']}.img.md"; it=open(ip).read().strip() if os.path.exists(ip) else ''; dur=(x['dur'] or 0)//1000
    b=['---',f"id: \"{x['id']}\"",'平台: 抖音',f"来源: {src}",f"作者: {json.dumps(x['author'] or '',ensure_ascii=False)}",f"类型: {'文章' if art else '图文' if img else '视频'}",f"链接: https://www.douyin.com/{kind}/{x['id']}",
       f"发布: {datetime.datetime.fromtimestamp(x['ctime'],datetime.timezone(datetime.timedelta(hours=8))).date()}"]+([] if img or art else [f"时长: \"{dur//60}:{dur%60:02d}\""])+[f"收录: {datetime.date.today()}",'---','',f'# {t}','','## 文案','',re.sub(r'(?<!\S)#(?=\S)',r'\\#',d) or '（无）','']
    if ab: b+=['## 抖音自动摘要','',ab,'']
    if chap(x['chapters']): b+=['## 抖音自动分章','']+chap(x['chapters'])+['']
    if tx: b+=['## 文字稿','','> 本地语音识别，未逐字校对，可能有同音错字。','',re.sub(r'\n','\n\n',tx),'']
    if it or img or art: b+=['## 正文整理' if art else '## 图片文字' if img else '## 画面文字','',it or '（待补）','']
    open(p,'w').write('\n'.join(b)); print(p)
