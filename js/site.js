(function(){
  /* 手机端菜单：点按钮展开/收起，点菜单项、遮罩、站名或按 Esc 收起；变回宽屏时自动收起 */
  var bar=document.querySelector('.nav'),menu=document.getElementById('mainnav'),btn=bar.querySelector('.menu-btn');
  function setMenu(open){
    bar.classList.toggle('open',open);
    document.documentElement.classList.toggle('menu-open',open);
    btn.setAttribute('aria-expanded',open);
    btn.setAttribute('aria-label',open?'关闭菜单':'打开菜单');
  }
  btn.addEventListener('click',function(){setMenu(!bar.classList.contains('open'))});
  menu.addEventListener('click',function(e){if(e.target===menu||e.target.closest('a'))setMenu(false)});
  bar.querySelector('.brand').addEventListener('click',function(){setMenu(false)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&bar.classList.contains('open')){setMenu(false);btn.focus()}});
  var wide=window.matchMedia('(min-width:961px)');
  (wide.addEventListener?wide.addEventListener('change',function(){setMenu(false)}):wide.addListener(function(){setMenu(false)}));
})();
document.getElementById('copy').addEventListener('click',function(){
  var b=this,t=document.getElementById('mail').textContent;
  try{navigator.clipboard.writeText(t).then(function(){b.textContent='已复制';setTimeout(function(){b.textContent='复制邮箱'},1600)},function(){b.textContent='请手动复制'})}catch(e){b.textContent='请手动复制'}
});
/* 首页：滚到案例介绍时，顶栏高亮从“公司介绍”换到“案例介绍” */
(function(){
  var w=document.getElementById('works'),a=document.querySelector('#mainnav [data-nav="home"]'),b=document.querySelector('#mainnav [data-nav="works"]');
  if(!w||!('IntersectionObserver' in window))return;
  new IntersectionObserver(function(es){var on=es[es.length-1].isIntersecting;
    (on?b:a).setAttribute('aria-current','true');(on?a:b).removeAttribute('aria-current');
  },{rootMargin:'-45% 0px -54% 0px'}).observe(w);
})();
/* 板块页的本页目录：标出正在看的一节 */
(function(){
  var bar=document.querySelector('.bz-nav .wrap');if(!bar)return;
  var ls=[].slice.call(bar.querySelectorAll('a')),ts=ls.map(function(a){return document.querySelector(a.getAttribute('href'))}),cur=-2,t=false;
  function mark(){t=false;var k=-1;ts.forEach(function(e,i){if(e.getBoundingClientRect().top<200)k=i});
    if(k===cur)return;cur=k;ls.forEach(function(a,i){a.classList.toggle('on',i===k)});
    if(k>=0)bar.scrollLeft=ls[k].offsetLeft-bar.offsetLeft-bar.clientWidth/2+ls[k].offsetWidth/2}
  window.addEventListener('scroll',function(){if(!t){t=true;requestAnimationFrame(mark)}},{passive:true});mark();
})();
