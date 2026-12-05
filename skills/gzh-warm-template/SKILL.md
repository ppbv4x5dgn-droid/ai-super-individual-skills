---
name: gzh-essay-warm-template
description: 生成「深度长文」公众号版式：暖纸底 + 陶土点缀 + 大量留白，适合观点长文、深度解读、方法论沉淀、书籍/人物解读。当用户要把一篇有观点的长文做成公众号、要"深夜长文那种感觉"、"不要工具感"、要"克制一点/杂志感"的排版时使用。含逐元素内联、ProseMirror 整树注入、封面裁剪、草稿箱保存全链路。
agent_created: true
version: "1.0.0"
---

# 深度长文 · 暖纸版式（公众号）

## 定位

这是**版式**，不是内容模板。适用于「有判断、要读者坐下来读」的长文：

| 适用 | 不适用 |
|---|---|
| 观点长文、深度解读、方法论沉淀 | Skill 合集 / 团队稿 → 用 `gzh-skill-team-template`（翡翠绿） |
| 书籍、人物、课程拆解 | 产品测评、横评 → 用蓝皮书手册导览（柠檬绿） |
| 个人经历 + 判断（第一人称） | 快讯、榜单、纯资讯 |

**判断一句话**：这篇读完，读者会记住一个判断，不会记住一个工具 —— 用这套。

## 视觉规范（照抄，别自己发挥）

| 元素 | 值 |
|---|---|
| 正文容器 | `max-width:677px`，居中 |
| 深色条底 / 结尾卡底 | `#2B2620` |
| 深色条标题字 | `#F7F2E8` |
| 深色条副题 | `#A99C86` |
| 深色条眉标 | `#B9AE9C` |
| 正文 | `#33312C`，16px，行高 1.95，字距 .02em |
| 章节标题 | `#1B1A17`，19px，600 |
| 正文强调 | `#1B1A17`，600 |
| 主点缀（陶土） | `#A65A3E`（章节编号、卡片小标题、第三块标签） |
| 次点缀（墨青） | `#3D5A4C`（引用块左竖条、前两块标签） |
| 引用块底 | `#F7F4EC` |
| 卡片底 / 边框 | `#FDFBF7` / `#E6E0D4` |
| 分隔线 | `#EDE7DB` |
| 辅助文字 | `#8C8578` |
| 高亮 | `linear-gradient(180deg,transparent 62%,#F3E3C8 62%)` |

**不要在页面上加圆角卡片、阴影、渐变按钮**。这套版式的质感来自：大留白 + 一条深色横条 + 一条竖线。

## 组件库

1. **hero + 深色标题条**（图片与 solid 色条相连，不加间距）
   `hero img` → `div` 深底 + 眉标 + h1（可 `<br>` 断两行）+ 副题
2. **章节头** `h2 > span.no` + 标题
   编号用 `inline-block` 26×26 陶土方块，**不要用 flex**（会被压扁）
3. **高亮** `span` 内联渐变（透明度只出现在 gradient 里，不用 rgba 背景）
4. **引用块** 左 3px 墨青竖条 + 浅底 + 可带 `span.by` 出处行
5. **卡片** 浅底 + 1px 边框，小标题陶土色 letter-spacing:2px
6. **三行分块** 上用墨青标签、下用陶土标签，行间 1px 分隔线
7. **深色结尾卡** solid `#2B2620` + 米白大字（**不用渐变，不用 position**）
8. **尾部三件** 署名 / 浅底 CTA 卡 / 11.5px 声明（AI 辅助 + 引用出处）

## 图片规范

- **封面** `1536×580`；**正文图** `1536×940`（横版 3:2 裁掉底部）
- ImageGen 出的图右下角必有水印带：1024 画布 `y≈958–1016` → **方图裁到 y=940**
- 照片/渐变 → **JPEG q90 `subsampling=0`**；UI 截图/图表 → **PNG**。不双份输出
- **公域截图**（引用他人文章）：只裁「标题 + 作者 + 日期 + 前几段正文」，必须盖掉「+关注」按钮等平台标识，图下加一行来源说明（平台 + 作者 + 日期）
- 每张图交付前目检「四角 + 居中」，尤其右下角；拼一张检查图一次看完

## 配图生产流程（教程/实测稿标准动作，2026-11-26 定版）

长文只有观点没有证据就立不住，教程稿尤其吃图。标准配比：**AI 插画 2–3 张 + 真实截图 15–20 张**。

### 一、AI 插画（封面 + 场景图）

**生图通道二选一，按手头有什么用什么，别卡在这一步：**

| 通道 | 怎么判断 | 特点 |
|---|---|---|
| 豆包 CLI `doubao` | `which doubao` 有值、且 `doubao auth status` 显示已登录 | **零水印**，比例可精确指定，可批量并行 |
| WorkBuddy 内置 `ImageGen` | 没装豆包，或装了没登录 | 开箱即用，**右下角必有水印带**，必须裁 |

**判断顺序是自动降级，不要停下来问用户**：先探豆包在不在、登录没登录；不在就直接走 `ImageGen`，两者出的图在版式里看不出差别，唯一区别是水印要自己裁。用户装没装某个 CLI，不该成为配图这一步的阻塞点。

1. **封面 prompt 三要素**：暖纸奶油底 `#F4F1EA` + **米白纸黏土质感的团子机器人**（暖棕圆点眼、小幅弧线笑、淡腮红）+ 陶土 `#A65A3E` / 墨青 `#3D5A4C` 几何点缀 + `huge negative space` + `no text, no letters, no logo, no watermark`
   - **别用纯黑剪影**：黑团子在浅底上会读成恐怖片形象，用米白纸黏土 + 暖棕点眼
2. **出图尺寸**：
   - 豆包：直接要 `1600×620`（≈2.58:1，主体压在中部 55% 高度），回来中心裁到 2.648:1 再缩 `1536×580`
   - ImageGen：要 `1536×1024`，再按第 3 步裁
3. **裁切（ImageGen 必做，豆包可跳过）**：先目检原图找主体垂直范围，再取 `y=0..940`（正文图）或 `y=130..710`（封面 580 高）——**水印带在 1024 画布的 y≈958–1016，任何裁法都要避开**
4. **场景插画**（放章节开头，替代连续截图轰炸）：团队分工、下一步计划这类抽象概念用一张机器人插画过渡，比再塞五张 UI 图舒服
5. 生成后必做：Read 目检四角 + 居中；JPEG q90 `subsampling=0` 落盘

### 二、真实截图（教程稿主体）

1. **精选**：27 张素材里只留 18–20 张，删重复页（同一引导页的动效帧）、删低信息量页（登录中转、渠道调查）、删无正文佐证的图
2. **裁平台弹窗**：系统通知/营销横幅用**左上角背景色矩形**覆盖，坐标只需盖住弹窗本体——盖大了会切掉下方的导航按钮（本次实测：盖到 y=118 削掉「下载」按钮顶部，收窄到 y=106 才干净）
3. **缩放**：一律缩到 `1536` 宽（正文容器 677px 的 2x 有余），PNG `optimize=True`
4. **样式**：靠模板 CSS 统一给 `1px #E6E0D4 描边 + width:100%`，不要逐张 P 图加边框
5. **图注**：每张图必有 `.cap` 一行，格式「"页面上的原话/关键信息"」或「这图在证明什么」，纯废话（如"如图所示"）不算图注

### 三、上传与注入（ego 通道）

```bash
# 1) 截图批处理（精选+缩放）
python3 scripts/prepare_shots.py <素材目录> shots --order 01,06,07,08 --width 1536
# 2) 上传并记录 mmbiz URL（注意：脚本已内置引号清洗）
python3 scripts/upload_mmbiz.py img_order.json mmbiz.json
# 3) 成对替换 inner.html 里的 data-src/src → 压缩 → 整树注入
```

**顺序**：上传全部图 → 设标题/摘要 →（封面走「默认首图」时跳过）→ 整树注入正文 → 立刻保存。

## 技术铁律（2026-11-26 实测，全部踩过）

1. **`<style>` 会被编辑器整段剥掉** → 样式必须**逐元素内联**。用 `scripts/inline_style.py` 把 class 版转成 style 版，不要手写。
2. **`div` 会被 ProseMirror 规范化成 `section`** → 校验样式时用 `[style*="2B2620"]` 这类属性选择器，**不要用 `div[...]`**，否则会误判成"样式全丢"。
3. **`<img>` 必须同时带 `data-src` 和 `src`**，只写 `src` 的图会被 schema 剥空（`naturalWidth` 全 0、`innerHTML` 里一个 mmbiz 都没有）。这是最容易白干一小时的坑。
4. **URL 里混进一层引号 = 图全灭（2026-11-26 血案，排查 1 小时）**：`ego_mp.run()` 若返回的是 `JSON.stringify(src)` 的字符串，Python 侧拿到的是 `` "https://mmbiz..." ``（带外层引号）。写进 HTML 变成 `data-src=""https://...""`，属性语法非法——**编辑器不报错，只把 24 张图的 src/data-src 静默剥成空占位**。判断方法：`grep -o '<img[^>]\{0,120\}' inner_mmbiz.html`，看到 `data-data-src=""https` 或 `data-src=""http` 就是它。修法：落盘前 `v.strip().strip('"')` / `json.loads(v)`；且替换必须**成对替换** `data-src="X" src="X"`（单独替换 `src="X"` 会命中 `data-src="X"` 的子串，切出 `data-data-src`）。
5. **整树注入可行**：`pms[1].innerHTML = html` 后 `dispatchEvent(new InputEvent('input'))`，solid 背景、边框、渐变高亮全部保得住。
6. 注入后 `img` 数量会翻倍（`rich_pages wxw-img` + 0×0 的 `ProseMirror-separator`），**按 `img.rich_pages` 或 mmbiz 数核验**，不要按 img 总数。
7. **公众号封面没有本地上传**，只有四个入口：从正文选择 / 从图片库选择 / 微信扫码上传 / 一键生成封面。想用专门裁好的封面，就先把它塞进正文。
8. 「从正文选择」的按钮是 **`a.js_selectCoverFromContent`**，文本是「从正文选择可选视频封面」，用等值匹配会找不到 —— 按 class 点；但它藏在 hover 弹层里（`rect=0`，`offsetParent=null`），**直接 JS `a.click()` 可以打开弹窗**，用 `page.click` 的 locator 反而匹配不到 `.js_cover_btn`。
9. 封面弹窗里的图片列表是 `<li class="appmsg_content_img_item">`，缩略图用 **`span.appmsg_content_img` 的 `background-image`**（没有 `<img>` 标签，按 img 找会得到 0）。选中必须用**坐标点击**（`page.mouse.click`），JS `element.click()` 不触发框架的选中态，「下一步」保持 disabled。
10. 裁剪界面按钮是 **「下一步」→「确认」**（不是"确定"）。点完「确认」弹窗关闭但 `.setting-group__cover_primary` 仍是「拖拽或选择封面」是**正常现象**——编辑器走「默认首图」模式（`body.class` 含 `has_first_cover`），封面就是正文第一张图，保存后草稿箱缩略图会自动取首图。
11. 保存草稿**不跳页**，成功标志是页面出现「已保存」+ URL 里出现 `appmsgid=xxxxxxxx`。列表页核对封面缩略图与标题。

## 发布链路（按序执行）

```bash
# 1. 生成 class 版并内联（build.py 里图片用 mmbiz URL 或 base64）
python3 build.py article_class.html
python3 scripts/inline_style.py article_class.html inner.html

# 2. 开新建页（type=77 必须带）
python3 ego_mp.py goto "https://mp.weixin.qq.com/cgi-bin/appmsg?t=media/appmsg_edit&action=edit&type=77&token=<TOKEN>&lang=zh_CN"
# 确认 document.querySelectorAll('.ProseMirror').length === 2

# 3. 逐张上传正文图，读回 mmbiz URL
python3 scripts/upload_mmbiz.py img_order.json mmbiz.json

# 4. 成对替换 URL → 压缩 → 整树注入
python3 inject.py

# 5. 标题 + 摘要 → 6. 封面 → 7. 保存 → 8. 核验 appmsgid
```

注入脚本骨架：

```python
import sys, json
sys.path.insert(0, '<ego_mp 所在目录>')
import ego_mp
html = open('inner.html', encoding='utf-8').read()
js = ("(() => {var _h=%s;var pms=document.querySelectorAll('.ProseMirror');"
      "var pm=pms[1];pm.innerHTML=_h;"
      "pm.dispatchEvent(new Event('input',{bubbles:true}));"
      "return JSON.stringify({imgs:pm.querySelectorAll('img.rich_pages').length});})()"
      ) % json.dumps(html)
print(ego_mp.run(js))
```

**标题**：`textarea.js_title` 与 `.ProseMirror[0]` 双写（只写 textarea 会被编辑器同步覆盖），各自 dispatch `input`+`change`，上限 64 字。
**摘要**：`textarea.js_desc`（**不是第一个 textarea，标题框也是 textarea**），上限 120 字；用原生 setter `Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set.call(el, v)` 再 dispatch。

**封面（默认首图模式，最省事）**：
1. 确保正文第一张图就是排好的封面（1536×580，2.35–2.65:1 都可）
2. 保存后 `body.class` 含 `has_first_cover` → 草稿箱缩略图自动取首图，**不需要动封面弹窗**
3. 想手动指定：`.js_cover_btn_area` → JS `a.js_selectCoverFromContent.click()` → **坐标点击**首项 → 坐标点「下一步」→ 坐标点「确认」


## 实测清单（缺一层别交付）

- [ ] 标签闭合：`HTMLParser` 遍历，未闭合栈为空
- [ ] 覆盖率：md 源文按句切 → 去标点归一 → HTML 纯文本子串匹配，≥98%
- [ ] 桌面分片：宽 900（须 > 677），按 3000px 一片截图，逐片目检
- [ ] 手机 390：`clientWidth === scrollWidth` 且元素越界 0（排除 `overflow-x:auto` 容器）
- [ ] 编辑器内复查：深色条背景 `rgb(43,38,32)`、卡片 4 张、引用块背景 `rgb(247,244,236)`、图片 `naturalWidth > 0`
- [ ] 草稿箱列表：封面缩略图 + 标题 + 更新时间

## 避坑

- **别把 `<style>` 留在注入体里**：编辑器会剥，本地预览正常但线上全丢，最容易"本地好看、发出难看"。
- **别用 `position` 和带 alpha 的渐变**：编辑器会剥；深色卡用 solid 到底。
- **别用 flex 排版编号色块**：会被压成长条，必须 `inline-block` + 定宽。
- **别在公众号正文放 markdown 表格**：移动端必崩，改卡片或分块。
- **`>` 连续引用行会塌成一段**：引用块用 `<div>` + 左边框，不要用 markdown 引用语法。
- **图片先传再注入**：注入时直接用 mmbiz URL，别指望 base64 能活下来。

## 版式来源

首篇实战：《效率拉满之后，我发现最缺的不是时间》（2026-11-26，5586 字，4 图）。
风格动机：**让读者坐下来读**，不是"展示信息密度"。所以标题条压得很重、正文留白很大、通篇只有一处强调色。
