"""生成全站页面：python3 tools/build.py（需要 ImageMagick 的 convert）
首页 = tools/index.tpl.html + 案例区；板块页（文旅演出等 5 个）= 页头 + 该板块的项目 + 联系区。
项目资料改 tools/projects.py，公用的顶栏在本文件 NAV，联系区在 tools/contact.html。不要直接改生成的 html。"""
import sys, html, re, os, hashlib
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
sys.path.insert(0,ROOT+'tools')
from projects import CATS,P
E=html.escape
CAT={c[0]:c for c in CATS}
def first_img(p):
    if p.get('type_poster'): return None
    if p.get('wall'): return p['wall']
    for m in p.get('media',[]):
        if m[0]=='i': return m[1]
    for m in p.get('media',[]):
        if m[0]=='v': return m[2]
def full(p): return (p.get('venue','')+'《'+p['name']+'》') if p.get('venue') else '《'+p['name']+'》'

# ---------- 海报墙：每个板块一页 ----------
def card(p):
    c=CAT[p['cat']]; art=first_img(p); v=E(p.get('venue',''))
    if art:
        inner=(f'<span class="pw-art"><img src="img/{art}" alt="" loading="lazy"></span>'
               f'<span class="pw-meta"><b>《{E(p["name"])}》</b>'+(f'<i>{v}</i>' if v else '')+'</span>')
        cls='pw-card'
    else:
        inner=(f'<span class="pw-type"><small>{c[3]}</small><b style="--n:{len(p["name"])}">{E(p["name"])}</b>'+(f'<i>{v}</i>' if v else '<i>JIHESHI</i>')+'</span>')
        cls='pw-card is-type'
    return f'<a class="{cls}" href="#case-{p["id"]}" aria-label="{E(full(p))}，看详情">{inner}</a>'
def items(cid): return [p for p in P if p['cat']==cid]
def first(cid): return next((p for p in items(cid) if p.get('media')),items(cid)[0])['id']
tabs='<div class="pw-tabs" role="tablist" aria-label="案例板块">'+''.join(
  f'<button type="button" class="pw-tab" role="tab" id="tab-{c[0]}" aria-controls="wall-{c[0]}">{c[1]}</button>' for c in CATS)+'</div>'
walls='\n    '.join(f'<div class="pw-wall" role="tabpanel" id="wall-{c[0]}" aria-labelledby="tab-{c[0]}" data-first="{first(c[0])}">'+''.join(card(p) for p in items(c[0]))+'</div>' for c in CATS)

# ---------- 板块与项目 ----------
import subprocess
IMG=ROOT+'img/'
def sprite(p):
    """一个项目的缩略图合成一条长图，页面只请求一次"""
    srcs=[m[1] if m[0]=='i' else m[2] for m in p['media']]; o=IMG+f't/{p["id"]}.jpg'
    os.makedirs(IMG+'t',exist_ok=True); a=[]
    for x in srcs: a+=['(',IMG+x,'-resize','150x104^','-gravity','center','-extent','150x104',')']
    subprocess.run(['convert']+a+['+append','-strip','-quality','74',o],check=True)
    return f't/{p["id"]}.jpg'
def stage(p):
    ms=p['media']; n=len(ms); nm=E(p['name']); sl=[]
    for k,m in enumerate(ms):
        cap=E(m[-1]); src=m[1] if m[0]=='i' else m[2]
        at='data-src'
        bg=f'<img class="bg" {at}="img/{src}" alt="">'
        if m[0]=='i':
            sl.append(f'<figure class="cs-slide" data-cap="{cap}">{bg}<img class="fg" {at}="img/{src}" alt="《{nm}》{cap}"></figure>')
        else:
            sl.append(f'<figure class="cs-slide is-vid" data-cap="{cap}">{bg}<video class="fg" muted playsinline preload="none" data-poster="img/{src}" data-src="media/{m[1]}" aria-label="《{nm}》{cap}"></video></figure>')
    nav='<button type="button" class="cs-nav prev" aria-label="上一张">&#8249;</button><button type="button" class="cs-nav next" aria-label="下一张">&#8250;</button>' if n>1 else ''
    snd='<button type="button" class="cs-snd" aria-pressed="false">开声音</button>' if any(m[0]=='v' for m in ms) else ''
    tabs=''
    if p.get('tabs'):
        T=p['tabs']; ends=[x[1] for x in T[1:]]+[n]
        tabs='<div class="cs-tabs" role="group" aria-label="素材分组">'+''.join(f'<button type="button" data-k="{k}">{E(l)}<em>{e-k}</em></button>' for (l,k),e in zip(T,ends))+'</div>'
    th=''
    if n>1:
        th=f'<div class="cs-th" data-sp="img/{sprite(p)}" style="--n:{n}">'+''.join(f'<button type="button" style="--k:{k}"{" class=v" if m[0]=="v" else ""} aria-label="第 {k+1} 张：{E(m[-1])}"></button>' for k,m in enumerate(ms))+'</div>'
    cls='case-stage'+(' tall' if p.get('tall') else '')
    return (f'<div class="{cls}" data-carousel>'+''.join(sl)+nav+snd+'</div>'
            f'<div class="cs-row"><p class="cs-cap"><span class="cs-n">1 / {n}</span><span class="cs-t">{E(ms[0][-1])}</span></p>{tabs}</div>{th}')
def text(p):
    c=CAT[p['cat']]; ms=p['media']
    loc=p.get('loc') or c[1]
    nv=sum(m[0]=='v' for m in ms); ni=len(ms)-nv
    cnt=' · '.join(x for x in ((f'视频 {nv}' if nv else ''),(f'图片 {ni}' if ni else '')) if x)
    s=f'<div class="tx-a"><p class="loc">{E(loc)}</p><h4>《{E(p["name"])}》</h4>'
    if p.get('desc'): s+=f'<p>{E(p["desc"])}</p>'
    s+=f'<p class="cnt">{cnt}</p></div>'
    if p.get('params'):
        s+='<dl>'+''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a,b in p['params'])+'</dl>'
    return s
def mini(p):
    v=p.get('venue')
    return (f'<article class="case-mini" id="case-{p["id"]}"><h4>《{E(p["name"])}》</h4>'+(f'<p class="loc">{E(v)}</p>' if v else '')
            +(f'<p>{E(p["desc"])}</p>' if p.get('desc') else '')+'</article>')
def article(p,flip=False):
    if not p.get('media'): return mini(p)
    cls='case feature' if p.get('feature') else 'case'+(' flip' if flip else '')
    return f'<article class="{cls}" id="case-{p["id"]}"><div class="case-media">{stage(p)}</div><div class="case-tx">{text(p)}</div></article>'

# ---------- 页面 ----------
# 顶栏：(文件名, 显示名, 手机菜单里的英文, 包含的板块, 页头底图)
PAGES=[('wenlv.html','文旅演出','CULTURAL TOURISM',['wenlv'],'qilu.jpg'),
       ('rpg.html','沉浸式 RPG 剧场','IMMERSIVE RPG',['rpg'],'menghui.jpg'),
       ('romance.html','恋爱陪伴剧场','ROMANCE',['romance'],'jianli.jpg'),
       ('drama.html','环境式戏剧','ENVIRONMENTAL',['env'],'baoyu.jpg'),
       ('more.html','其他板块','MORE',['variety','tech'],'vr-head.jpg')]
def ver(f): return f+'?v='+hashlib.md5(open(ROOT+f,'rb').read()).hexdigest()[:8]   # 文件变了地址就变，避免浏览器用旧缓存
def nav(cur):
    home=cur=='index.html'
    L=[('#top' if home else 'index.html','公司介绍','ABOUT',' data-nav="home"',home)]
    L+=[(f,n,en,'',f==cur) for f,n,en,_,_ in PAGES]
    L+=[('#works' if home else 'index.html#works','案例介绍','WORKS',' data-nav="works"',False)]
    a=''.join(f'<a href="{h}" data-en="{en}"{x}'+((' aria-current="'+('true' if home else 'page')+'"') if on else '')+f'>{n}</a>' for h,n,en,x,on in L)
    return f'''<header class="nav">
  <div class="wrap">
    <a class="brand" href="{'#top' if home else 'index.html'}"><b>集合石沉浸科技</b><span>JIHESHI IMMERSIVE</span></a>
    <button class="menu-btn" type="button" aria-controls="mainnav" aria-expanded="false" aria-label="打开菜单"><i></i></button>
    <nav id="mainnav" aria-label="主导航">{a}</nav>
  </div>
</header>'''
CSS=f'<link rel="stylesheet" href="{ver("css/site.css")}">\n<link rel="stylesheet" href="{ver("css/works.css")}">\n<script>document.documentElement.classList.add("js")</script>'
FOOT=open(ROOT+'tools/contact.html',encoding='utf-8').read().strip()+'\n\n'+'\n'.join(f'<script src="{ver(f)}"></script>' for f in('js/site.js','js/works.js','js/share.js'))
WORKS=f'''<section class="works" id="works">
  <div class="wrap">
    <p class="eyebrow">Selected Works</p>
    <h2 class="h2">案例介绍</h2>
    <p class="lead">总制作 / 参与制作 / 监制 / 出品项目</p>
    {tabs}
    {walls}
    <div class="cs-detail">
      <p class="cs-back"><a href="#works">返回海报 ↑</a></p>
{chr(10).join("      "+article(p) for p in P)}
    </div>
  </div>
</section>'''
tpl=open(ROOT+'tools/index.tpl.html',encoding='utf-8').read()
home=tpl.replace('{{CSS}}',CSS).replace('{{NAV}}',nav('index.html')).replace('{{WORKS}}',WORKS).replace('{{FOOT}}',FOOT)
open(ROOT+'index.html','w',encoding='utf-8').write(home)

head=tpl[:tpl.index('</head>')]
def dots(m):   # 规模示意：{{rooms 下限 上限}}、{{cast 主演下限 主演上限 过线}}
    k,a=m[1],[int(x) for x in m[2].split()]
    return f'<div class="{k}" aria-hidden="true">'+'<i class="f"></i>'*a[0]+'<i></i>'*(a[1]-a[0])+('<i class="s"></i>'*a[2] if len(a)>2 else '')+'</div>'
for f,n,en,cats,bg in PAGES:
    names='、'.join('《'+p['name']+'》' for c in cats for p in items(c))
    title=f'{n}｜集合石沉浸科技'; desc=f'集合石沉浸科技{n}项目：{names}。'
    h=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',head)
    h=re.sub(r'((?:name="description"|property="og:description"|itemprop="description") content=")[^"]*',lambda m:m[1]+E(desc),h)
    h=re.sub(r'((?:property="og:title"|itemprop="name") content=")[^"]*',lambda m:m[1]+title,h)
    h=re.sub(r'(rel="canonical" href="|property="og:url" content=")https://wenlv.superboxlink.com/',lambda m:m[0]+f,h)
    body=''
    for c in cats:
        if len(cats)>1: body+=f'    <div class="cs-cat" id="cat-{c}"><h2>{CAT[c][1]}</h2><span>{CAT[c][2]}</span></div>\n'
        its=items(c); k=0
        for p in [x for x in its if x.get('media')]:
            body+='    '+article(p,k%2==1)+'\n'; k+=not p.get('feature')
        bare=[x for x in its if not x.get('media')]
        if bare: body+='    <div class="case-minis">'+''.join(mini(x) for x in bare)+'</div>\n'
    # tools/pages/ 下有同名文件的板块：上半部分是商业逻辑，下半部分是案例
    biz=ROOT+'tools/pages/'+f; css=CSS; tail='class="works"'; caseh=''
    if os.path.exists(biz):
        top=re.sub(r'\{\{(rooms|cast) ([\d ]+)\}\}',dots,open(biz,encoding='utf-8').read().strip())
        css=CSS.replace('\n<script>',f'\n<link rel="stylesheet" href="{ver("css/biz.css")}">\n<script>',1)
        tail='class="works" id="cases"'; caseh='    <h2 class="h2">案例展示</h2>\n'
        desc=re.sub(r'<[^>]+>','',re.search(r'<p class="lead">(.*?)</p>',top)[1])+f'{n}的规模、收入构成、投入、团队与落地流程，以及{names}等案例。'
        h=re.sub(r'((?:name="description"|property="og:description"|itemprop="description") content=")[^"]*',lambda m:m[1]+E(desc),h)
    else:
        top=f'''<section class="sub-hero" id="top">
  <img src="img/{bg}" alt="">
  <div class="veil"></div>
  <div class="wrap">
    <p class="eyebrow">{' &amp; '.join(E(CAT[c][2]) for c in cats) if len(cats)==1 else 'More Works'}</p>
    <h1>{n}</h1>
    <p class="lead">{names}</p>
  </div>
</section>'''
    pg=f'''{h.replace('{{CSS}}',css)}</head>
<body>

{nav(f)}

{top}

<section {tail}>
  <div class="wrap sub-list">
{caseh}{body}  </div>
</section>

{FOOT}
</body>
</html>
'''
    open(ROOT+f,'w',encoding='utf-8').write(pg)
print('ok',len(P),'个项目，',1+len(PAGES),'个页面')
