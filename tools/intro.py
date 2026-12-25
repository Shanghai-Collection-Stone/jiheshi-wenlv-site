"""板块页上半部分：演出方式与模式、规模与营收逻辑、我们的服务（14 步流程）。
改文字改 DATA 和 STEPS；某个板块的某一步要写得不一样，写进该板块的 'steps'。"""
CAPA='<a href="https://m.thepaper.cn/newsDetail_forward_32381759" target="_blank" rel="noopener">《2025年全国演出市场简报》</a>'
REP='<a href="https://www.chinanews.com/cul/2025/12-17/10535039.shtml" target="_blank" rel="noopener">《沉浸式演艺观察报告》</a>'

# 四个阶段，各含几步；步骤顺序就是流程顺序
PHASES=[('定方案',5),('做出来',4),('排出来',2),('开起来',3)]
STEPS=[('预算确定','先定体量和档位，把钱分到每一项。'),
 ('概念设计','世界观、动线和主视觉，出效果图。'),
 ('编导剧本','故事大纲、人物关系和互动节点。'),
 ('舞美灯光设计','施工图、灯位、声场和道具清单。'),
 ('场地选址','看消防、层高、产证和交通，先问后签。'),
 ('进场施工','装修、置景、做旧，工程管理驻场。'),
 ('数字内容制作','投影影像、总控程序和配套小程序。'),
 ('制作监制','内容与施工双线把关，盯进度、质量和预算。'),
 ('证照办理','消防、场所备案和内容报批，与施工同步推进。'),
 ('演员培训','招募组班，练台词、形体和即兴接戏。'),
 ('剧本创排','按现场改本子，先分场排练，再整场合成。'),
 ('演出内测','请观众试看，按反馈调节奏和动线。'),
 ('演出公演','开票首演，驻场导演盯住每一场。'),
 ('正式营业','宣发、会员和社群接上，内容按季更新。')]

DATA={
'wenlv':dict(en='Cultural Tourism Performance',title='文旅演出',bg='qilu.jpg',
  lead='把一个地方的历史和故事，演在景区、街区和老建筑里。游客边走边看，看完还愿意住一晚。',
  key=[('常见面积','3000–6500㎡'),('同场观众','150–200 人'),('单场时长','90–180 分钟')],
  h='演的是当地的故事，换个地方就不成立。',cap='观众成群沿路线走，场景一处接一处',
  mode=[('怎么演','从当地的人物、历史和建筑里长出剧情，白天和夜场排不同内容。'),('怎么看','跟着剧情换场景，边走边看。'),('谁来看','游客为主，亲子、研学和团队都能接。')],
  scale=[('场地','3000–6500','㎡'),('演员','40–50','人'),('同场观众','150–200','人'),('单场时长','90–180','分钟')],
  sum='门票看接待量，增量看停留时间，长期看能不能把人留到晚上。',
  income=[('基础','门票','单独售票，或和景区联票。《立夏》分 120 元、468 元两档。'),('增量','园内消费','餐饮、换装、文创、研学。《遇见罗贯中》客单价 198 元。'),('长期','夜间留客','夜场带动住宿、餐饮和周边街区，景区整体受益。')],
  note=f'规模按集合石落地项目整理。行业参考：2025 年全国大中型旅游演艺演出 19.87 万场，票房 174.42 亿元，见中国演出行业协会{CAPA}。',
  pic0='《立夏》演员走进观众席',
  pics=['《齐鲁春秋城》空间剖面','《立夏》实景街区','《遇见罗贯中》演员','《立夏》演出现场'],
  steps={'预算确定':'和景区一起定投资规模、场次和接待量。','编导剧本':'挖当地的人物和历史，写成能在现场走的戏。','场地选址':'在景区里选点位，看客流、动线和夜间条件。','演员培训':'专业演员加本地群演，组成驻场队伍。','正式营业':'白天夜场排班，对接旅行社、研学和团队客。'}),
'rpg':dict(en='Immersive RPG Theatre',title='沉浸式 RPG 剧场',bg='menghui.jpg',
  lead='换上衣服，领一个身份，走进一座真的城。接任务、选阵营，每个人的结局都不一样。',
  key=[('常见面积','1200–6000㎡'),('同场玩家','30–200 人'),('单场时长','2–3 小时')],
  h='观众自己选路，一场戏能玩很多遍。',cap='玩家分头行动，路线和结局各不相同',
  mode=[('怎么演','演员全程以角色和玩家互动，武打、魔术和声光特效穿插其中。'),('怎么看','换装入场，带着身份和任务行动，选择会改变剧情走向。'),('谁来看','年轻玩家为主，朋友结伴、公司团建都适合。')],
  scale=[('场地','1200–6000','㎡'),('演员','13–50','人'),('同场玩家','30–200','人'),('每天场次','4–6','场')],
  sum='门票看人数和场次，增量看体验深度，长期看玩家来几次。',
  income=[('基础','门票','一张票体验完整角色线。《梦回大唐》498 元一场。'),('增量','体验加购','妆造、跟拍、餐饮、周边，以及包场和 IP 联名。'),('长期','复购','换个阵营再来一次，新剧本上线再来一次。')],
  note=f'规模按集合石团队做过的项目整理。行业参考：2024 年互动式演出票房 2.58 亿元，同比增长 112.97%，数据来自中国演出行业协会，见{REP}相关报道。',
  pic0='《梦回大唐》玩家换装入场',
  pics=['《梦回大唐》城门效果图','建成后的城门与驿站','《梦回大唐》演员','《梦回大唐》开业现场'],
  steps={'编导剧本':'多阵营、多结局的任务线，每个身份都有戏。','数字内容制作':'影像特效、总控程序，加上预约和任务小程序。','演员培训':'练接戏、控场、武打和现场安全。','演出内测':'满员试玩，找出任务卡点和拥堵的地方。'}),
'romance':dict(en='Romance &amp; Companion Theatre',title='恋爱陪伴剧场',bg='jianli.jpg',
  lead='观众走进故事，和专属演员一对一对戏。他们为一个角色而来，也为这个角色一次次回来。',
  key=[('常见面积','300–1200㎡'),('演员与观众','1–2 : 1'),('核心客群','18–35 岁')],
  h='每位观众，都有专属演员对戏。',cap='演员和观众一对一结伴，从入场陪到散场',
  mode=[('怎么演','专属演员全程接戏、回应，每季更新人物关系。'),('怎么看','观众就是故事里的人，被认真对待，也被记住。'),('谁来看','18–35 岁为主，女性约占七成。')],
  scale=None,
  sum='门票只是入场费，增量看能带走什么，长期看喜欢上了谁。',
  bar=[17,36,47],
  income=[('基础','门票','票价 × 人数 × 场次，决定店能不能稳定开门。'),('增量','衍生与二销','拍立得、立牌、色纸、饮品，把体验带回家。'),('长期','互动打赏','为喜欢的演员助力，是门店之间差距最大的一块。')],
  note='规模与营收构成为单店预估示例，实际因城市、场地和内容而异。',
  pic0='《渐黎》竹林场景效果图',
  pics=['《渐黎》场景效果图','《归墟》建成实景','《渐黎》角色海报','《归墟》入口'],
  steps={'预算确定':'按城市定档：小剧场、标准剧场还是头部精品。','编导剧本':'先立人设，再写关系线，留足一对一的对手戏。','数字内容制作':'氛围影像、总控程序，加上人气榜和商城小程序。','演员培训':'恋爱培训师带队，练情感互动、接梗和人设。','正式营业':'会员和社群维护，每季更新人物关系。'}),
'drama':dict(en='Environmental Theatre',title='环境式戏剧',bg='baoyu.jpg',
  lead='没有台上台下。走进门，就走进了故事发生的地方。',
  key=[('同场观众','100–200 人'),('观演方式','围坐，近距离'),('经营方式','固定场地驻演')],
  h='观众坐进布景里，演员就在身边。',cap='表演区在中间，观众三面围坐',
  mode=[('怎么演','场地本身就是布景，演员在观众身边表演，表情和雨声都近在眼前。'),('怎么看','坐着看戏，不用走动做任务，第一次看也没有门槛。'),('谁来看','爱看话剧和悬疑故事的城市观众，适合约会和小聚。')],
  scale=[('同场观众','100–200','人'),('座位','围坐或散座',''),('适合场地','老建筑、商场',''),('演出周期','长期驻演','')],
  sum='门票看上座率，增量看空间怎么用，长期看场地能不能一直演下去。',
  income=[('基础','驻演门票','同一个场地长期演，省下巡演的运输和拆装，票价按座位远近分档。'),('增量','酒水与周边','布景可以做成酒馆、茶楼，看戏和消费在一处完成。'),('长期','场地合作','给商场和老建筑带来固定客流，与业主联营。')],
  note=f'观众规模为国内小剧场驻演的常见情况。行业参考：2024 年全国沉浸式演艺票房 18.21 亿元，数据来自中国演出行业协会，见{REP}相关报道。',
  pic0='《暴雨将至》观众坐在布景里',
  pics=['《暴雨将至》场景模型','《暴雨将至》灯光与声场设计','《暴雨将至》雨戏效果','《暴雨将至》演出现场'],
  steps={'概念设计':'剧情和空间一起想，先做模型看视线。','舞美灯光设计':'座位、灯位、声场一起算，雨幕和悬屏提前预留。','场地选址':'老建筑、街巷、商场中庭，看层高、承重和隔音。','演员培训':'练近距离表演：台词、走位和与观众的分寸。','演出内测':'坐满试演，逐个座位检查视线和声音。'}),
}
TIERS='''<table class="bz-table">
          <thead><tr><th scope="col"></th><th scope="col">小剧场</th><th scope="col">标准剧场</th><th scope="col">头部精品</th></tr></thead>
          <tbody>
            <tr><th scope="row">面积</th><td>300–500㎡</td><td>500–700㎡</td><td>700–1200㎡</td></tr>
            <tr><th scope="row">空间</th><td>8–10 个</td><td>12–15 个</td><td>15–25 个</td></tr>
            <tr><th scope="row">演员</th><td>8 人</td><td>11 人</td><td>16–18 人</td></tr>
            <tr><th scope="row">城市</th><td>二三线</td><td>一二线</td><td>一线核心</td></tr>
          </tbody>
        </table>'''

def render(k):
    d=DATA[k]; bad=set(d['steps'])-{s for s,_ in STEPS}; assert not bad,bad
    key=''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in d['key'])
    mode=''.join(f'<li><b>{a}</b>{b}</li>' for a,b in d['mode'])
    scale=TIERS if not d['scale'] else '<dl class="bz-scale">'+''.join(f'<div><dt>{a}</dt><dd>{b}'+(f'<small>{c}</small>' if c else '')+'</dd></div>' for a,b,c in d['scale'])+'</dl>'
    bar=''
    if d.get('bar'):
        bar='<div class="bz-bar" role="img" aria-label="单店月营收构成示例：'+'，'.join(f'{x[1]} {v}%' for x,v in zip(d['income'],d['bar']))+'">'+''.join(f'<span style="flex:{v}"><b>{v}%</b></span>' for v in d['bar'])+'</div>'
    inc=''.join(f'<li><small>{a}</small><div><b>{b}</b>{c}</div></li>' for a,b,c in d['income'])
    ph='';i=0
    for n,(name,cnt) in enumerate(PHASES):
        st=''.join(f'<li><b>{s}</b><span>{d["steps"].get(s,t)}</span></li>' for s,t in STEPS[i:i+cnt])
        ph+=f'''
      <article><h3>{name}</h3>
        <figure><img src="img/flow/{k}-{n+1}.jpg" alt="{d['pics'][n]}" loading="lazy"><figcaption>{d['pics'][n]}</figcaption></figure>
        <ol start="{i+1}" style="--s:{i}">{st}</ol></article>'''; i+=cnt
    assert i==len(STEPS)
    return f'''<section class="sub-hero bz-hero" id="top">
  <img src="img/{d['bg']}" alt="">
  <div class="veil"></div>
  <div class="wrap">
    <p class="eyebrow">{d['en']}</p>
    <h1>{d['title']}</h1>
    <p class="lead">{d['lead']}</p>
    <dl class="bz-key">{key}</dl>
  </div>
</section>

<section class="paper bz" id="feature">
  <div class="wrap bz-two">
    <div>
      <p class="bz-tag">演出方式</p>
      <h2 class="h2">{d['h']}</h2>
      <figure class="bz-map">{SVG[k]}<figcaption><i class="a"></i>演员<i class="v"></i>观众<span>{d['cap']}</span></figcaption></figure>
    </div>
    <div>
      <p class="bz-tag">模式</p>
      <ul class="bz-list">{mode}</ul>
      <figure class="bz-live"><img src="img/flow/{k}-0.jpg" alt="{d['pic0']}" loading="lazy"><figcaption>{d['pic0']}</figcaption></figure>
    </div>
  </div>
</section>

<section class="bz" id="business">
  <div class="wrap">
    <div class="bz-two">
      <div><h2 class="h2">规模</h2>{scale}</div>
      <div><h2 class="h2">营收逻辑</h2><p class="bz-say">{d['sum']}</p>{bar}<ul class="bz-inc">{inc}</ul></div>
    </div>
    <p class="note">{d['note']}</p>
  </div>
</section>

<section class="bz bz-flow" id="service">
  <div class="wrap">
    <p class="bz-tag">我们的服务</p>
    <h2 class="h2">从一笔预算，到每天开演。</h2>
    <p class="lead">策划、演艺、舞美、数字视觉、互动科技，五个专业一支团队，{len(STEPS)} 步做完一个项目。</p>
    <div class="bz-phases">{ph}
    </div>
    <p class="bz-cta"><a class="btn" href="#contact">聊聊你的项目</a></p>
  </div>
</section>'''

SVG={
 'wenlv':'<svg viewBox="0 0 480 320" role="img" aria-label="文旅演出示意：观众成群沿一条路线前进，沿途多个场景里有演员表演"><rect class="r" x="30" y="28" width="112" height="82"/><rect class="r" x="186" y="28" width="112" height="82"/><rect class="r" x="342" y="28" width="108" height="82"/><rect class="r" x="30" y="212" width="112" height="82"/><rect class="r" x="186" y="212" width="112" height="82"/><rect class="r" x="342" y="212" width="108" height="82"/><path class="p" d="M14 160H396C446 160 446 160 446 160"/><path class="ar" d="M440 152l14 8-14 8z"/><circle class="a" cx="66" cy="66" r="6.5"/><circle class="a" cx="106" cy="80" r="6.5"/><circle class="a" cx="222" cy="70" r="6.5"/><circle class="a" cx="262" cy="58" r="6.5"/><circle class="a" cx="376" cy="66" r="6.5"/><circle class="a" cx="420" cy="82" r="6.5"/><circle class="a" cx="70" cy="250" r="6.5"/><circle class="a" cx="104" cy="264" r="6.5"/><circle class="a" cx="240" cy="252" r="6.5"/><circle class="a" cx="378" cy="248" r="6.5"/><circle class="a" cx="416" cy="266" r="6.5"/><circle class="v" cx="102" cy="174" r="5.5"/><circle class="v" cx="87" cy="150" r="5.5"/><circle class="v" cx="69" cy="160" r="5.5"/><circle class="v" cx="73" cy="145" r="5.5"/><circle class="v" cx="110" cy="153" r="5.5"/><circle class="v" cx="88" cy="170" r="5.5"/><circle class="v" cx="76" cy="180" r="5.5"/><circle class="v" cx="98" cy="140" r="5.5"/><circle class="v" cx="91" cy="183" r="5.5"/><circle class="v" cx="243" cy="167" r="5.5"/><circle class="v" cx="222" cy="172" r="5.5"/><circle class="v" cx="249" cy="143" r="5.5"/><circle class="v" cx="263" cy="152" r="5.5"/><circle class="v" cx="225" cy="150" r="5.5"/><circle class="v" cx="263" cy="171" r="5.5"/><circle class="v" cx="234" cy="178" r="5.5"/><circle class="v" cx="252" cy="178" r="5.5"/><circle class="v" cx="213" cy="161" r="5.5"/><circle class="v" cx="368" cy="167" r="5.5"/><circle class="v" cx="387" cy="163" r="5.5"/><circle class="v" cx="376" cy="154" r="5.5"/><circle class="v" cx="359" cy="154" r="5.5"/><circle class="v" cx="351" cy="165" r="5.5"/><circle class="v" cx="388" cy="148" r="5.5"/><circle class="v" cx="373" cy="141" r="5.5"/></svg>',
 'rpg':'<svg viewBox="0 0 480 320" role="img" aria-label="沉浸式 RPG 剧场示意：观众分散在多个房间，跟不同角色接任务，路线各不相同"><rect class="r" x="24" y="24" width="432" height="272"/><path class="r" d="M168 24v90M168 150v146M312 24v146M312 206v90M24 160h100M204 160h108M356 160h100"/><path class="p" d="M96 230C140 132 180 130 236 110S360 100 390 88M96 230C180 220 210 240 240 236S360 240 396 232M96 230C96 180 90 130 92 92"/><circle class="a" cx="70" cy="70" r="6.5"/><circle class="a" cx="262" cy="76" r="6.5"/><circle class="a" cx="420" cy="72" r="6.5"/><circle class="a" cx="262" cy="258" r="6.5"/><circle class="a" cx="424" cy="254" r="6.5"/><circle class="a" cx="60" cy="262" r="6.5"/><circle class="v" cx="109" cy="115" r="5.5"/><circle class="v" cx="92" cy="106" r="5.5"/><circle class="v" cx="107" cy="92" r="5.5"/><circle class="v" cx="122" cy="109" r="5.5"/><circle class="v" cx="212" cy="100" r="5.5"/><circle class="v" cx="229" cy="95" r="5.5"/><circle class="v" cx="205" cy="113" r="5.5"/><circle class="v" cx="222" cy="109" r="5.5"/><circle class="v" cx="234" cy="120" r="5.5"/><circle class="v" cx="381" cy="106" r="5.5"/><circle class="v" cx="370" cy="84" r="5.5"/><circle class="v" cx="387" cy="93" r="5.5"/><circle class="v" cx="364" cy="100" r="5.5"/><circle class="v" cx="212" cy="228" r="5.5"/><circle class="v" cx="236" cy="237" r="5.5"/><circle class="v" cx="238" cy="220" r="5.5"/><circle class="v" cx="222" cy="216" r="5.5"/><circle class="v" cx="221" cy="240" r="5.5"/><circle class="v" cx="363" cy="235" r="5.5"/><circle class="v" cx="387" cy="227" r="5.5"/><circle class="v" cx="374" cy="247" r="5.5"/><circle class="v" cx="373" cy="225" r="5.5"/><circle class="v" cx="99" cy="241" r="5.5"/><circle class="v" cx="95" cy="223" r="5.5"/><circle class="v" cx="109" cy="225" r="5.5"/></svg>',
 'romance':'<svg viewBox="0 0 480 320" role="img" aria-label="恋爱陪伴剧场示意：每位观众身边都有一位专属演员"><rect class="r" x="24" y="24" width="432" height="272"/><path class="l" d="M63 84h26"/><circle class="a" cx="63" cy="84" r="6.5"/><circle class="v" cx="89" cy="84" r="5.5"/><path class="l" d="M175 64h26"/><circle class="a" cx="175" cy="64" r="6.5"/><circle class="v" cx="201" cy="64" r="5.5"/><path class="l" d="M287 84h26"/><circle class="a" cx="287" cy="84" r="6.5"/><circle class="v" cx="313" cy="84" r="5.5"/><path class="l" d="M397 68h26"/><circle class="a" cx="397" cy="68" r="6.5"/><circle class="v" cx="423" cy="68" r="5.5"/><path class="l" d="M71 188h26"/><circle class="a" cx="71" cy="188" r="6.5"/><circle class="v" cx="97" cy="188" r="5.5"/><path class="l" d="M183 170h26"/><circle class="a" cx="183" cy="170" r="6.5"/><circle class="v" cx="209" cy="170" r="5.5"/><path class="l" d="M293 190h26"/><circle class="a" cx="293" cy="190" r="6.5"/><circle class="v" cx="319" cy="190" r="5.5"/><path class="l" d="M391 172h26"/><circle class="a" cx="391" cy="172" r="6.5"/><circle class="v" cx="417" cy="172" r="5.5"/><path class="l" d="M127 262h26"/><circle class="a" cx="127" cy="262" r="6.5"/><circle class="v" cx="153" cy="262" r="5.5"/><path class="l" d="M249 266h26"/><circle class="a" cx="249" cy="266" r="6.5"/><circle class="v" cx="275" cy="266" r="5.5"/><path class="l" d="M359 262h26"/><circle class="a" cx="359" cy="262" r="6.5"/><circle class="v" cx="385" cy="262" r="5.5"/></svg>',
 'drama':'<svg viewBox="0 0 480 320" role="img" aria-label="环境式戏剧示意：表演区在中间，观众三面围坐，布景把所有人包在里面"><rect class="r" x="24" y="24" width="432" height="274"/><rect class="st" x="136" y="104" width="208" height="124"/><path class="st" d="M60 40h360v26H60z"/><circle class="a" cx="196" cy="150" r="6.5"/><circle class="a" cx="240" cy="180" r="6.5"/><circle class="a" cx="286" cy="142" r="6.5"/><circle class="v" cx="62" cy="96" r="5.5"/><circle class="v" cx="62" cy="118" r="5.5"/><circle class="v" cx="62" cy="140" r="5.5"/><circle class="v" cx="62" cy="162" r="5.5"/><circle class="v" cx="62" cy="184" r="5.5"/><circle class="v" cx="62" cy="206" r="5.5"/><circle class="v" cx="62" cy="228" r="5.5"/><circle class="v" cx="62" cy="250" r="5.5"/><circle class="v" cx="84" cy="96" r="5.5"/><circle class="v" cx="84" cy="118" r="5.5"/><circle class="v" cx="84" cy="140" r="5.5"/><circle class="v" cx="84" cy="162" r="5.5"/><circle class="v" cx="84" cy="184" r="5.5"/><circle class="v" cx="84" cy="206" r="5.5"/><circle class="v" cx="84" cy="228" r="5.5"/><circle class="v" cx="84" cy="250" r="5.5"/><circle class="v" cx="396" cy="96" r="5.5"/><circle class="v" cx="396" cy="118" r="5.5"/><circle class="v" cx="396" cy="140" r="5.5"/><circle class="v" cx="396" cy="162" r="5.5"/><circle class="v" cx="396" cy="184" r="5.5"/><circle class="v" cx="396" cy="206" r="5.5"/><circle class="v" cx="396" cy="228" r="5.5"/><circle class="v" cx="396" cy="250" r="5.5"/><circle class="v" cx="418" cy="96" r="5.5"/><circle class="v" cx="418" cy="118" r="5.5"/><circle class="v" cx="418" cy="140" r="5.5"/><circle class="v" cx="418" cy="162" r="5.5"/><circle class="v" cx="418" cy="184" r="5.5"/><circle class="v" cx="418" cy="206" r="5.5"/><circle class="v" cx="418" cy="228" r="5.5"/><circle class="v" cx="418" cy="250" r="5.5"/><circle class="v" cx="130" cy="262" r="5.5"/><circle class="v" cx="152" cy="262" r="5.5"/><circle class="v" cx="174" cy="262" r="5.5"/><circle class="v" cx="196" cy="262" r="5.5"/><circle class="v" cx="218" cy="262" r="5.5"/><circle class="v" cx="240" cy="262" r="5.5"/><circle class="v" cx="262" cy="262" r="5.5"/><circle class="v" cx="284" cy="262" r="5.5"/><circle class="v" cx="306" cy="262" r="5.5"/><circle class="v" cx="328" cy="262" r="5.5"/><circle class="v" cx="350" cy="262" r="5.5"/><circle class="v" cx="130" cy="284" r="5.5"/><circle class="v" cx="152" cy="284" r="5.5"/><circle class="v" cx="174" cy="284" r="5.5"/><circle class="v" cx="196" cy="284" r="5.5"/><circle class="v" cx="218" cy="284" r="5.5"/><circle class="v" cx="240" cy="284" r="5.5"/><circle class="v" cx="262" cy="284" r="5.5"/><circle class="v" cx="284" cy="284" r="5.5"/><circle class="v" cx="306" cy="284" r="5.5"/><circle class="v" cx="328" cy="284" r="5.5"/><circle class="v" cx="350" cy="284" r="5.5"/></svg>'}
