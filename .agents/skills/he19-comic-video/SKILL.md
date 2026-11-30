---
name: he19-comic-video
description: >-
  Create "何19" (He19) narrative-comic technical explainer and desktop tool walkthrough
  videos with HyperFrames. Use whenever building, scripting, designing, or rendering
  any 何19 video, slide-like motion diagram, or screen-recording walkthrough using the
  warm #FAF5E8 paper canvas, #14213A comic ink, #FFAE36 orange accents, #B4B9C2 grey
  hoodie character sprites, and basketball mascot system.
---

# 何19叙事漫画视频设计规范与制作 Skill

打造「何19」专属**暖色调 4.5–5 头身叙事漫画风**视频（支持 HyperFrames 本地确定性渲染），让人物与 `#FFAE36` 缝线篮球玩偶自然走进内容讲解与桌面实操，杜绝通用白板 PPT 感与角落水印贴片。

## 何时启用

- 需要为「何19」制作概念拆解、原理解析、技术对比或工具实操录屏视频时。
- 需要复用同一套暖米纸感画布、圆角漫画卡片、`He19Comic` 字体比例与人物互动模板时。

## 核心设计原则（不可偏离）

- **默认资产与字体根目录**：`/Users/hexing/Personal-Band`（含 `kit/identity/comic/` 默认暖灰卫衣 8/8、夏日条纹短袖 `summer-striped-tee/` 8/8、深蓝夹克 `navy-zip-jacket/` 8/8 差异化动作版、3 态篮球玩偶、4 套「何19」设计胸标 `logos/`、`kit/video/walkthrough/` 录屏合成器、`source/video/styles/he19-theme.css` 与 `source/video/fonts/he19-*.ttf`）。在其他仓库调用本 Skill 时，可直接从该目录拷贝 `assets/`、`fonts/`、`styles/` 或调用 `render.py`。

1. **统一画风、真人神态还原与服装/胸标选型**：
   - **面部与神态约束**：基于 [kit/identity/comic/](../../../kit/identity/comic/) 的统一 4.5–5 头身暖色调赛璐璐漫画立绘（柔和鹅蛋微圆脸廓、平顺碎刘海、大号细银丝方圆眼镜、略饱满鼻头、自然微笑抿唇而非露齿大笑、外侧稀疏上唇微须与浅下巴胡茬、白色 AirPods）。
   - **单侧小痣规范（必须弱化）**：全脸仅保留**唯一一颗**左脸颊浅暖棕色小痣，严格位于**角色左脸颊 / 左侧镜片下缘内侧偏外**（画面右侧），尺度轻薄克制（浅棕色、直径约 2.3–3.0px、不透明度约 0.68），严禁在右脸颊再画对称痣或点成粗黑圆点。
   - **多服装切换（按视频主题与季节气氛选择，严禁同一镜头混穿不同套服装）**：
     - `kit/identity/comic/`：默认暖灰 `#B4B9C2` 连帽卫衣（8/8 完整），适合通用技术讲解与品牌常驻。
     - `kit/identity/comic/summer-striped-tee/`：夏日黑白细条纹短袖 T 恤（8/8 完整齐备），可直接完整替换暖灰卫衣全部分镜，适合夏日、轻松开发日常、桌面轻工具视频。
     - `kit/identity/comic/navy-zip-jacket/`：深蓝红白条纹领拉链夹克（**8/8 完整 · 差异化动作包**），除 `avatar-comic.png` 与 `he19-bust.png` 外，专门配置了 6 个与前两套完全不同的动态姿势：`he19-wave-walk.png`（迈步挥手开场）、`he19-compare-hands.png`（双手对比架构）、`he19-eureka-finger.png`（灵光一闪举指点题）、`he19-tablet-notes.png`（站立手持平板画图）、`he19-arm-crossed-chill.png`（抱臂旁观思考）、`he19-peace-outro.png`（单手插兜比耶收尾 + 玩偶欢呼），适合架构对比、灵感速记、避坑吐槽与轻快节奏视频。
   - **4 套「何19」设计字体胸标（`kit/identity/comic/logos/`）**：制作片头角标、转场徽章、片尾署名或新服装渲染时，由 AI 按题材自由调用：
     - **方案 A（Kinetic Tech）** `logo-a-kinetic-{light,dark}`：斜切结构极客风，适合硬核架构、CLI/性能优化主题。
     - **方案 B（Comic Pop）** `logo-b-comic-{light,patch}`：粗墨线漫感贴纸风，适合故事感强、轻科普话题。
     - **方案 C（Tech Crest）** `logo-c-tech-{light,patch}`：终端符号与工牌徽章风，适合 Agent、工作流、自动化工具。
     - **方案 D（Street Varsity）** `logo-d-varsity-{light,patch}`：切角几何「何」+ 倾斜 `#FFAE36` 圆角徽章「19」（当前角色默认胸标），平衡潮流卫衣感与高对比可读性。
   - 严禁把人物缩在角落当静态贴纸；要让人物站进卡片背后（`z-index` 景深遮挡）、伸手指点时间轴/代码卡，或在实操录屏中住进左侧实时反应窗。
2. **双画布明暗节奏**：
   - **主讲解 / 开场 / 总结页**：`.bg-paper` 暖米纸感底（`#FAF5E8` 基底 + `#FFFDF7` 中心高光 + `#EFE3CA` 边角 + 28px 微弱点阵纹理）。
   - **误区对比 / 代码 / 终端避坑页**：`.bg-dark` 深海炭蓝（`#121824` 基底 + 暖橙 `rgba(255,174,54,0.16)` & 钴蓝局部光晕）。
3. **固定视觉组件语言**：
   - 完整颜色、字号、字体、圆角与硬阴影参数见 [design-tokens.md](./references/design-tokens.md)。
   - 禁止纯白 `#FFFFFF` 直角矩形、禁止细弱无描边阴影、禁止回退到系统无衬线字体（中文必须使用本地内嵌 `He19Comic`，英文 Kicker/代码使用 `JetBrains Mono`）。

## 制作工作流

### 路径 A：概念图解视频（模块化分镜）

参考工程与详尽分镜配方见 [scenes-and-qa.md](./references/scenes-and-qa.md) 与 [source/video/](../../../source/video/)：

1. **规划 4 段节奏**：提问开场（思考气泡 + 正反对比卡）→ 原理图解（半身立于步骤卡后 + 玩偶沿弧线跑通路径）→ 深底误区对比（指点时间轴 + 正确命令芯片）→ 总结收尾（编号记忆卡 + 竖拇指 + 玩偶挥手）。
2. **搭建 HyperFrames 工程**：
   - 宿主页 `index.html` 用 `#main-root`（不要命名为 `#root`，避免与子场景冲突），挂载 `<div data-composition-src="compositions/*.html" data-track-index="N">` 与同步 SFX（`data-track-index="10"`）。
   - 每个子场景必须将 `<link>`、`<style>`、`<div id="root">` 与 `<script>` 全部包裹在 `<template>` 内，并注册 `window.__timelines[id]`。

### 路径 B：工具实操录屏视频（Walkthrough V2）

直接复用 [kit/video/walkthrough/render.py](../../../kit/video/walkthrough/render.py)：

1. 剪辑真实操作录屏并确认关键操作时刻（秒）。
2. 复制 [snapgo.json](../../../kit/video/walkthrough/snapgo.json)，填写开场问题文案、故障高亮卡、步骤胶囊标签（`steps[].label`）、何19气泡与对应动作贴图（`he19-point-right.png` / `buddy-detective.png` / `he19-thumbs-up.png`）及底部字幕。
3. 运行合成脚本直接出片（会自动组装资源、运行 `hyperframes check` 并导出 1080p MP4）。

## 发布前强制校验

每次修改或新建视频后，必须按顺序执行（详细排查清单见 [scenes-and-qa.md](./references/scenes-and-qa.md)）：

```bash
npx --yes hyperframes@0.9.104 check <project-dir> --no-cache
npx --yes hyperframes@0.9.104 render <project-dir> --quality high --fps 30 --output <out.mp4>
```

导出后用 `ffprobe` 校验分辨率（`1920x1080`）、帧率（`30/1`）与音轨，再抽取关键帧图片人工目视确认：人物帽兜自然、中文全字重正常加载（无系统默认方体替代）、无文字重叠或被裁切。
