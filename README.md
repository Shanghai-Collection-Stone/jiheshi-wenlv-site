# 集合石沉浸科技（文旅）官网

纯静态站点，任意静态托管（Nginx、GitHub Pages、对象存储）直接部署即可，服务器上不需要构建。

## 页面与修改方式

- `index.html` 首页：公司介绍、团队实力，后接「案例介绍」（板块标签 → 海报 → 点海报在下面展开详情）
- `wenlv.html` 文旅演出、`rpg.html` 沉浸式 RPG 剧场、`romance.html` 恋爱陪伴剧场、`drama.html` 环境式戏剧、`more.html` 其他板块（综艺与节目制作、沉浸技术开发）

这 6 个 html 都由脚本生成，**不要直接改**，改下面的文件后运行 `python3 tools/build.py`（需要 ImageMagick），再把生成结果一起提交：

- `tools/projects.py`：项目名、说明、参数、图片和视频
- `tools/pages/<页面名>.html`：板块页上半部分的商业逻辑（目前有 romance.html）；没有这个文件的板块页只显示页头和项目
- `tools/index.tpl.html`：首页公司介绍、能力、市场、团队各节
- `tools/build.py`：顶栏、板块页；`tools/contact.html`：联系区与页脚
- `css/`、`js/`：各页共用的样式和脚本（改完也要重新运行脚本，让页面里的版本号更新）

## 上线前待办

- 页脚 ICP 备案号暂时留空，拿到后补上
- www.superboxlink.com 配好 HTTPS 后，把文旅站页脚里指向集团官网的链接从 http 改成 https

## 微信分享卡片

和集团站（jiheshi-group-site）同一套做法，共用集团站的签名服务。

- 在微信聊天里直接发网址：对方看到的只是一条文字链接，微信不读 og 标签。`<head>` 里的 description / og 标签和 `img/share.jpg`（600×600）是给 QQ、微博、飞书等平台预览用的。
- 在微信里点「…」分享：用 JS-SDK 定制，签名接口 `/api/wx/sign` 用的是集团站服务器上的 `wx-share-sign` 服务，本仓库不另部署。
- 能出卡片的前提：网页要从公众号菜单或文章、扫二维码、别人转发来的卡片打开，再点「…」转发。从聊天里点文字链接打开的网页，转发出去会被微信降级成一条链接，接口都返回 ok 也一样；电脑版微信不支持定制分享。所以要推广的链接放进服务号菜单，或印成二维码。
- 改分享文案：改 `js/share.js` 里的 `SHARE`，`tools/index.tpl.html` 的 `<head>` 里的 og 标签最好同步改。

首次接入需要（服务本身的部署见集团站仓库 `server/README.md`）：

1. 公众号后台「JS 接口安全域名」加上 `wenlv.superboxlink.com`，把后台给的 `MP_verify_*.txt` 手动传到站点根目录。部署脚本已加保护规则，不会被删。
2. 签名服务的 `ALLOWED_HOSTS` 里要有 `wenlv.superboxlink.com`（服务默认值已包含）。
3. 宝塔「网站 → wenlv.superboxlink.com → 设置 → 配置文件」的 `server { … }` 里，放在其他 `location` 前面：

   ```nginx
   location ^~ /api/wx/ {
       proxy_pass http://127.0.0.1:3901;
       proxy_set_header Host $host;
       proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
   }
   ```

4. 在微信里打开 `https://wenlv.superboxlink.com/?wxdebug=1`，弹出 `config:ok` 即接通。看卡片效果要用手机微信扫码打开再转发，别从聊天里的文字链接点开测。

## 自动部署

参照 company-index：推送到 `main` 后，上海 self-hosted runner 拉取代码，用 `.github/scripts/deploy-static.sh` 把静态文件 rsync 到宝塔站点目录（工作流：`.github/workflows/deploy-shanghai.yml`，也可在 Actions 页面手动触发）。

首次使用前需要：

1. 在宝塔面板创建站点，根目录填 `/www/wwwroot/jiheshi-wenlv-site`（或在仓库 Variables 里设 `SITE_DIR` 指向实际目录）。目录不存在时部署会直接失败，不会自动创建。
2. 确认上海 runner 对本仓库可用（组织级 runner 需把本仓库加入可用范围）。
3. 可选：在仓库 Variables 里设 `SITE_HOST` 为站点域名，部署后会在服务器本机按域名请求首页做自检。
