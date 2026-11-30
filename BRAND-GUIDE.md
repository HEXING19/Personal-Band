# 何19个人品牌与视频视觉规范（V2 叙事漫画体系）

核心视觉定位：**「统一暖色调叙事漫画世界」**——人物、**#FFAE36 篮球玩偶**、圆角图解卡片、立体弯曲箭头与录屏视窗共享同一套赛璐璐描边与色板，让何19自然走进讲解画面中。

- **AI 复刻工作流 Skill**：[.agents/skills/he19-comic-video/SKILL.md](.agents/skills/he19-comic-video/SKILL.md)（含精确 [Design Tokens 参考表](.agents/skills/he19-comic-video/references/design-tokens.md) 与 [分镜及 QA 清单](.agents/skills/he19-comic-video/references/scenes-and-qa.md)）
- **物料目录**：[kit/README.md](kit/README.md) · **视觉总览图**：[output/he19-brand-assets.png](output/he19-brand-assets.png) · **CSS 样式源码**：[source/video/styles/he19-theme.css](source/video/styles/he19-theme.css)

---

## 1. 色彩与字体速查

| 元素 | 规范 |
| --- | --- |
| **暖米纸感底（主画布）** | `#FAF5E8` 基底配 `#FFFDF7` 中心高光、`#EFE3CA` 边缘暗角及微弱圆点纸纹，卡面硬投影 `#DFD1B5`。 |
| **深海炭蓝底（对比/代码页）** | `#121824` 基底，局部叠 `rgba(255,174,54,0.16)` 暖橙背光；卡片 `#1B2436`，边框 `#2D3B55`。 |
| **墨线与正文** | 主标题、卡面描边与深蓝字统一 `#14213A`（浅底副文本 `#5D534A`）；漫画人物与玩偶外描边 `#231B17`；深底正文 `#FFFDF7`（副文本 `#C2CBD8`）。 |
| **品牌主色与角色服装** | 暖橙主强调 `#FFAE36`（深橙高光 `#E87D20`）；服装以 `#B4B9C2` 暖灰带帽卫衣为默认，并拓展夏日黑白细条纹短袖、深蓝红白条纹领拉链夹克（配 `#FFAE36` 徽章或「何19」设计字体胸标）与银色 MacBook。 |
| **图解语义辅助色** | 钴蓝 `#2563EB`（节点/步骤 `01`）、珊瑚红 `#D64531`（警示/MISS）、翡翠绿 `#1E7E4E`（命中/正确方案）。 |
| **视频字体（确定性本地内嵌）** | 中文 `He19Comic`（`Yuanti SC` 精简子集，400 用 [he19-body.ttf](source/video/fonts/he19-body.ttf)，700 用 [he19-display.ttf](source/video/fonts/he19-display.ttf)）；英文标签、Kicker 与代码用 `JetBrains Mono`。 |

---

## 2. 字号与圆角硬投影基准（1920 × 1080）

- **字号**：开场大标题 `74px`（次级 `62–68px`，行高 `1.16`）、底部字幕 `36px`、卡内大标题/节点 `30–32px`、副标题 `29px`、对话气泡/卡片顶栏/按钮 `27–28px`、正文说明 `22–26px`、角标 Kicker `18px`（标 `data-layout-ignore`）。
- **圆角与边框**：主漫画卡 / 录屏视窗 `24px`（反应大窗/深色大面板 `26px`），统一 `3px solid #14213A` + 硬偏移阴影 `0 9px–12px 0 #DFD1B5`；气泡/图标框/总结条 `22px`；内部小卡 `18–20px`；字幕胶囊 `14px`（配 `2.5px solid #FFAE36` 描边）；高亮标签与按钮 `12px`；步骤/Kicker/头像胶囊 `999px`。

---

## 3. 角色、多服装系统与「何19」胸标资产（[kit/identity/comic/](kit/identity/comic/)）

统一 4.5–5 头身暖色调赛璐璐画风，对齐真人相貌与松弛神态：柔和鹅蛋微圆脸廓、平顺碎刘海、单眼皮/微内双冷静杏眼、大号细银丝方圆眼镜、略饱满圆润鼻头、嘴角微抿的浅笑（非夸张露齿笑）、外侧稀疏上唇微须与浅下巴胡茬、白色 AirPods，以及**弱化克制的单侧左脸颊浅暖棕小痣**（严格仅此一颗，位于角色左脸颊/左侧镜片外下缘内侧，`radius ~2.3–3.0px`、低不透明度浅棕，禁止画成黑点或对称两颗），搭配 **#FFAE36 缝线篮球玩偶**：

- **默认服装 · 暖灰连帽卫衣（8/8 完整套件，[kit/identity/comic/](kit/identity/comic/)）**：
  - 常驻与开场：[avatar-comic.png](kit/identity/comic/avatar-comic.png) · [he19-full-buddy.png](kit/identity/comic/he19-full-buddy.png) · [he19-bust.png](kit/identity/comic/he19-bust.png)
  - 分镜融合动作：[he19-think.png](kit/identity/comic/he19-think.png)（提问） · [he19-behind-cards.png](kit/identity/comic/he19-behind-cards.png)（立于卡片背后讲解） · [he19-point-right.png](kit/identity/comic/he19-point-right.png)（指点时间轴/画面） · [he19-desk-coding.png](kit/identity/comic/he19-desk-coding.png)（桌前操作银色苹果 MacBook） · [he19-thumbs-up.png](kit/identity/comic/he19-thumbs-up.png)（点赞收尾）
- **可选服装 1 · 夏日黑白细条纹短袖 T 恤（8/8 完整套件，[kit/identity/comic/summer-striped-tee/](kit/identity/comic/summer-striped-tee/)）**：
  - 全套就绪：[avatar-comic.png](kit/identity/comic/summer-striped-tee/avatar-comic.png) · [he19-bust.png](kit/identity/comic/summer-striped-tee/he19-bust.png) · [he19-full-buddy.png](kit/identity/comic/summer-striped-tee/he19-full-buddy.png) · [he19-think.png](kit/identity/comic/summer-striped-tee/he19-think.png) · [he19-behind-cards.png](kit/identity/comic/summer-striped-tee/he19-behind-cards.png) · [he19-point-right.png](kit/identity/comic/summer-striped-tee/he19-point-right.png) · [he19-desk-coding.png](kit/identity/comic/summer-striped-tee/he19-desk-coding.png) · [he19-thumbs-up.png](kit/identity/comic/summer-striped-tee/he19-thumbs-up.png)
- **可选服装 2 · 深蓝红白条纹领拉链夹克（8/8 完整齐备 · 差异化动作包，[kit/identity/comic/navy-zip-jacket/](kit/identity/comic/navy-zip-jacket/)）**：
  - 常驻头像与半身：[avatar-comic.png](kit/identity/comic/navy-zip-jacket/avatar-comic.png) · [he19-bust.png](kit/identity/comic/navy-zip-jacket/he19-bust.png)
  - 6 套全新差异化动作：[he19-wave-walk.png](kit/identity/comic/navy-zip-jacket/he19-wave-walk.png)（迈步挥手抱玩偶开场） · [he19-compare-hands.png](kit/identity/comic/navy-zip-jacket/he19-compare-hands.png)（双手对比方案） · [he19-eureka-finger.png](kit/identity/comic/navy-zip-jacket/he19-eureka-finger.png)（灵光一闪举指点题 + 玩偶） · [he19-tablet-notes.png](kit/identity/comic/navy-zip-jacket/he19-tablet-notes.png)（站立手持平板与触控笔讲解） · [he19-arm-crossed-chill.png](kit/identity/comic/navy-zip-jacket/he19-arm-crossed-chill.png)（抱臂旁观思考 + 玩偶） · [he19-peace-outro.png](kit/identity/comic/navy-zip-jacket/he19-peace-outro.png)（单手插兜比耶收尾 + 玩偶互动）
- **玩偶伙伴状态**：[buddy-run-packet.png](kit/identity/comic/buddy-run-packet.png) · [buddy-detective.png](kit/identity/comic/buddy-detective.png) · [buddy-wave.png](kit/identity/comic/buddy-wave.png)
- **4 套专属「何19」设计胸标（SVG+PNG 双版本，[kit/identity/comic/logos/](kit/identity/comic/logos/)）**，供制作不同题材视频时由 AI 自主按场景调性选用：
  - **方案 A · Kinetic Tech（极简科技切角）**：[logo-a-kinetic-light.svg](kit/identity/comic/logos/logo-a-kinetic-light.svg) / [logo-a-kinetic-light.png](kit/identity/comic/logos/logo-a-kinetic-light.png) · [logo-a-kinetic-dark.svg](kit/identity/comic/logos/logo-a-kinetic-dark.svg) / [logo-a-kinetic-dark.png](kit/identity/comic/logos/logo-a-kinetic-dark.png) —— 锐利斜切「何」与等宽科技感「19」，适合架构解析、CLI 工具与极客技术片头。
  - **方案 B · Comic Pop（美式/日系漫感气泡贴纸）**：[logo-b-comic-light.svg](kit/identity/comic/logos/logo-b-comic-light.svg) / [logo-b-comic-light.png](kit/identity/comic/logos/logo-b-comic-light.png) · [logo-b-comic-patch.svg](kit/identity/comic/logos/logo-b-comic-patch.svg) / [logo-b-comic-patch.png](kit/identity/comic/logos/logo-b-comic-patch.png) —— 粗墨线圆润笔触配暖橙微倾贴纸底，适合轻松科普与日常口播。
  - **方案 C · Tech Crest（几何终端徽章）**：[logo-c-tech-light.svg](kit/identity/comic/logos/logo-c-tech-light.svg) / [logo-c-tech-light.png](kit/identity/comic/logos/logo-c-tech-light.png) · [logo-c-tech-patch.svg](kit/identity/comic/logos/logo-c-tech-patch.svg) / [logo-c-tech-patch.png](kit/identity/comic/logos/logo-c-tech-patch.png) —— `>= 19` 终端角标与工牌框体，适合开发工作流、自动化/Agent 实战。
  - **方案 D · Street Varsity（街头切角 + 徽章「19」· 当前人物默认胸标）**：[logo-d-varsity-light.svg](kit/identity/comic/logos/logo-d-varsity-light.svg) / [logo-d-varsity-light.png](kit/identity/comic/logos/logo-d-varsity-light.png) · [logo-d-varsity-patch.svg](kit/identity/comic/logos/logo-d-varsity-patch.svg) / [logo-d-varsity-patch.png](kit/identity/comic/logos/logo-d-varsity-patch.png) —— 切角几何「何」搭配 `#FFAE36` 微倾圆角矩形「19」与深墨蓝硬框，兼顾潮流服饰质感与高辨识度缩略图读取。

---

## 4. 两类视频模版（HyperFrames）

1. **概念图解类**（[source/video/](source/video/) → [he19-cache.mp4](output/he19-cache.mp4)）：`index.html` 挂载 `compositions/s1..s4.html` 四个独立子场景 + 同步音效；所有子场景模板包裹于 `<template>` 内并标注 `<div id="root">`。
2. **工具实操录屏类**（[kit/video/walkthrough/](kit/video/walkthrough/README.md) → [he19-snapgo.mp4](output/he19-snapgo.mp4)）：通过 `render.py` 读取 `JSON` 脚本与原生录屏，自动拼装「Scene 1 桌前银 Mac 开场 + Scene 2 左下角实时反应窗与圆角桌面视窗」并执行 `hyperframes check`。

每次修改导出前统一运行 `npx --yes hyperframes@0.9.104 check <dir> --no-cache` 确认 0 错误。
