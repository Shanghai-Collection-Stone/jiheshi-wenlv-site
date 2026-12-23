/* 案例介绍：板块标签、点海报看详情、每个项目框里的照片/视频轮播、点开看大图。
   照片停 5 秒；视频静音自动播放，播完再翻下一张；框滚出屏幕就暂停。图片和视频翻到前一张时才加载。
   手动点过缩略图或翻页后，照片不再自动翻走。系统开了“减少动态效果”时不自动翻页、不自动播放。 */
(function(){
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function each(l,f){Array.prototype.forEach.call(l,f)}
  // 首页：标签切板块，海报切项目（板块页没有标签，项目全部展开）
  var tabsEl=document.querySelectorAll('.pw-tab'),detail=document.querySelector('.cs-detail');
  if(tabsEl.length){
    var pick=function(id){ // 展开一个项目，并切到它所在的板块
      var card=document.querySelector('.pw-card[href="#case-'+id+'"]');if(!card)return false;
      each(document.querySelectorAll('.pw-card'),function(c){var on=c===card;c.classList.toggle('on',on);if(on)c.setAttribute('aria-current','true');else c.removeAttribute('aria-current')});
      each(detail.querySelectorAll('.case,.case-mini'),function(c){c.classList.toggle('on',c.id==='case-'+id)});
      var wall=card.parentNode;
      each(document.querySelectorAll('.pw-wall'),function(w){w.hidden=w!==wall});
      each(tabsEl,function(t){var on=t.getAttribute('aria-controls')===wall.id;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;
        if(on){var bar=t.parentNode;bar.scrollLeft=t.offsetLeft-bar.offsetLeft-bar.clientWidth/2+t.offsetWidth/2}});
      return true;
    };
    var tab=function(t){pick(document.getElementById(t.getAttribute('aria-controls')).getAttribute('data-first'))};
    each(tabsEl,function(t,k){
      t.addEventListener('click',function(){tab(t)});
      t.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!d)return;
        var n=tabsEl[(k+d+tabsEl.length)%tabsEl.length];tab(n);n.focus();e.preventDefault()});
    });
    // 点海报：先展开，再由浏览器按 #case-xx 滚到详情
    each(document.querySelectorAll('.pw-card'),function(c){c.addEventListener('click',function(){pick(c.getAttribute('href').slice(6))})});
    var byHash=function(){var h=location.hash;if(h.indexOf('#case-')===0&&pick(h.slice(6))){var el=document.getElementById(h.slice(1));el.scrollIntoView()}};
    tab(tabsEl[0]);byHash();window.addEventListener('hashchange',byHash);
  }
  // 左右滑动
  function swipe(el,go){
    var x=0,y=0;
    el.addEventListener('touchstart',function(e){x=e.touches[0].clientX;y=e.touches[0].clientY},{passive:true});
    el.addEventListener('touchend',function(e){var dx=e.changedTouches[0].clientX-x,dy=e.changedTouches[0].clientY-y;
      if(Math.abs(dx)>40&&Math.abs(dx)>Math.abs(dy)*1.5)go(dx<0?1:-1)},{passive:true});
  }
  // 大图
  var lb=document.createElement('dialog'),lbs=[],lbi=0,lbDone=null;
  lb.className='lb';lb.setAttribute('aria-label','查看大图');
  lb.innerHTML='<img alt=""><p></p><button type="button" class="prev" aria-label="上一张">&#8249;</button><button type="button" class="next" aria-label="下一张">&#8250;</button><button type="button" class="x" aria-label="关闭">&times;</button>';
  document.body.appendChild(lb);
  function lbShow(k){lbi=(k+lbs.length)%lbs.length;var s=lbs[lbi],im=s.querySelector('img.fg'),t=lb.querySelector('img');
    t.src=im.getAttribute('src')||im.getAttribute('data-src');t.alt=im.alt;
    lb.querySelector('p').textContent=(lbi+1)+' / '+lbs.length+'　'+s.getAttribute('data-cap')}
  lb.querySelector('.prev').onclick=function(){lbShow(lbi-1)};
  lb.querySelector('.next').onclick=function(){lbShow(lbi+1)};
  lb.querySelector('.x').onclick=function(){lb.close()};
  lb.addEventListener('click',function(e){if(e.target===lb||e.target.tagName==='IMG')lb.close()});
  lb.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')lbShow(lbi-1);if(e.key==='ArrowRight')lbShow(lbi+1)});
  lb.addEventListener('close',function(){document.documentElement.style.overflow='';if(lbDone)lbDone(lbs[lbi]);lbDone=null});
  swipe(lb,function(d){lbShow(lbi+d)});
  // 轮播
  each(document.querySelectorAll('[data-carousel]'),function(st){
    var box=st.parentNode,slides=st.querySelectorAll('.cs-slide'),strip=box.querySelector('.cs-th'),
        ths=strip?strip.children:[],tabs=box.querySelectorAll('.cs-tabs button'),
        cap=box.querySelector('.cs-cap'),snd=st.querySelector('.cs-snd'),
        i=0,timer=null,visible=false,sound=false,held=false,n=slides.length;
    function vid(k){return slides[k].querySelector('video')}
    function load(k){each(slides[(k+n)%n].querySelectorAll('img[data-src]'),function(m){m.src=m.getAttribute('data-src');m.removeAttribute('data-src')});
      var v=vid((k+n)%n);if(v&&v.getAttribute('data-poster')){v.poster=v.getAttribute('data-poster');v.removeAttribute('data-poster')}}
    function stop(){clearTimeout(timer);timer=null;var v=vid(i);if(v)v.pause()}
    function run(){
      clearTimeout(timer);
      if(!visible||lb.open)return;
      load(i);if(n>1)load(i+1);
      var v=vid(i);
      if(v){
        if(!v.src){v.src=v.getAttribute('data-src');if(reduce)v.controls=true}
        v.muted=!sound;
        if(!reduce){var pr=v.play();if(pr&&pr.catch)pr.catch(function(){})}
      }else if(!reduce&&n>1&&!held){timer=setTimeout(next,5000)}
    }
    function show(k){
      var old=vid(i);if(old)old.pause();
      i=(k+n)%n;if(visible)load(i);
      each(slides,function(s,j){s.classList.toggle('on',j===i)});
      each(ths,function(t,j){t.classList.toggle('on',j===i)});
      if(strip){var t=ths[i];strip.scrollLeft=t.offsetLeft-strip.offsetLeft-strip.clientWidth/2+t.offsetWidth/2}
      each(tabs,function(t,j){var a=+t.getAttribute('data-k'),b=tabs[j+1]?+tabs[j+1].getAttribute('data-k'):n;t.classList.toggle('on',i>=a&&i<b)});
      st.classList.toggle('vid-on',!!vid(i));
      cap.querySelector('.cs-n').textContent=(i+1)+' / '+n;cap.querySelector('.cs-t').textContent=slides[i].getAttribute('data-cap');
      var v=vid(i);if(v&&v.src&&!reduce){try{v.currentTime=0}catch(e){}}
      run();
    }
    function next(){show(i+1)}
    function hand(k){held=true;show(k)}
    each(slides,function(s,k){
      var v=s.querySelector('video'),im=s.querySelector('img.fg');
      if(v)v.addEventListener('ended',function(){if(k!==i||reduce)return;if(n>1&&!held)next();else{v.currentTime=0;v.play()}});
      if(im&&lb.showModal)im.addEventListener('click',function(){
        lbs=Array.prototype.filter.call(slides,function(x){return x.querySelector('img.fg')});
        lbDone=function(x){hand(Array.prototype.indexOf.call(slides,x))};
        stop();lbShow(lbs.indexOf(s));document.documentElement.style.overflow='hidden';lb.showModal();
      });
    });
    var p=st.querySelector('.prev'),nx=st.querySelector('.next');
    if(p)p.addEventListener('click',function(){hand(i-1)});
    if(nx)nx.addEventListener('click',function(){hand(i+1)});
    if(n>1)swipe(st,function(d){hand(i+d)});
    each(ths,function(t,k){t.addEventListener('click',function(){hand(k)})});
    each(tabs,function(t){t.addEventListener('click',function(){hand(+t.getAttribute('data-k'))})});
    if(snd)snd.addEventListener('click',function(){
      sound=!sound;snd.setAttribute('aria-pressed',sound);snd.textContent=sound?'关声音':'开声音';
      var v=vid(i);if(v){v.muted=!sound;if(v.paused&&!reduce)v.play()}
    });
    function sp(){strip.style.setProperty('--sp','url('+new URL(strip.getAttribute('data-sp'),document.baseURI).href+')')}
    if('IntersectionObserver' in window){
      new IntersectionObserver(function(es,o){if(es[es.length-1].isIntersecting){load(i);if(strip)sp();o.disconnect()}},{rootMargin:'600px'}).observe(st);
      new IntersectionObserver(function(es){es.forEach(function(e){visible=e.isIntersecting;if(visible)run();else stop()})},{threshold:.35}).observe(st);
    }else{visible=true;load(0);if(strip)sp()}
    show(0);
  });
})();
