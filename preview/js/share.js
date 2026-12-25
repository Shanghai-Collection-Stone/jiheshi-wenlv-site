/* 微信内自定义分享（JS-SDK）：只在微信里运行。签名接口 /api/wx/sign 和集团站共用同一个服务，
   部署见集团站仓库 jiheshi-group-site 的 server/README.md；本站只需在 nginx 里把 /api/wx/ 反代过去。
   分享文案只改 SHARE；<head> 里的 og:/description 给 QQ、微博等平台的链接预览用（微信不读），最好同步改。
   注意：只有从公众号菜单/文章、扫码或别人转发的卡片打开本页，转发出去才是卡片；从聊天里的文字链接打开的，微信会降级成链接。
   排查：在微信里打开 ?wxdebug=1，会弹出每一步的结果。 */
(function(){
  if(!/MicroMessenger/i.test(navigator.userAgent))return;
  var SHARE={
    title:'集合石沉浸科技官网',                                 // 分享给朋友：标题
    desc:'沉浸式剧场全案策划与制作。景区提升、商业体沉浸剧场、主题街区、节目与影视置景，从策划到落地的全流程解决方案。', // 分享给朋友：描述
    timeline:'集合石沉浸科技｜沉浸式剧场全案策划与制作',       // 分享到朋友圈：只显示这一行标题
    img:'https://wenlv.superboxlink.com/img/share.jpg',         // 缩略图：https 绝对地址
    base:'https://wenlv.superboxlink.com/preview/'                      // 分享出去的链接，必须在 JS 接口安全域名下
  };
  var debug=/[?&]wxdebug=1(&|$)/.test(location.search);
  function fail(msg){if(debug)alert('[微信分享] '+msg);else if(window.console)console.warn('[微信分享]',msg)}
  // 分享链接带上当前所在的栏目（如 #works），朋友打开直接到那一节；首屏是 #top
  function link(){var h=location.hash,f=location.pathname.split('/').pop();if(f==='index.html')f='';return SHARE.base+f+(h&&h!=='#top'?h:'')}
  // 板块页（wenlv.html 等）用自己的标题
  if(/\w+\.html$/.test(location.pathname)&&!/index\.html$/.test(location.pathname))SHARE.title=SHARE.timeline=document.title;
  function apply(){
    var l=link();
    wx.updateAppMessageShareData({title:SHARE.title,desc:SHARE.desc,link:l,imgUrl:SHARE.img});
    wx.updateTimelineShareData({title:SHARE.timeline,link:l,imgUrl:SHARE.img});
  }
  var s=document.createElement('script');
  s.src='https://res.wx.qq.com/open/js/jweixin-1.6.0.js';
  s.onerror=function(){fail('JS-SDK 加载失败')};
  s.onload=function(){
    fetch('/api/wx/sign?url='+encodeURIComponent(location.href.split('#')[0]),{cache:'no-store'})
      .then(function(r){if(!r.ok)throw new Error('签名接口返回 '+r.status);return r.json()})
      .then(function(c){
        wx.config({debug:debug,appId:c.appId,timestamp:c.timestamp,nonceStr:c.nonceStr,signature:c.signature,jsApiList:['updateAppMessageShareData','updateTimelineShareData']});
        wx.ready(function(){apply();window.addEventListener('hashchange',apply)});
        wx.error(function(e){fail('config 失败：'+(e&&e.errMsg))});
      })
      .catch(function(e){fail(e.message||e)});
  };
  document.head.appendChild(s);
})();
