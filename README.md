# 何19个人品牌（V2 叙事漫画视觉体系）

用于视频讲解、工具实操录屏与品牌内容创作的「何19」品牌资产库与创作 Skill。采用**暖色调 4.5–5 头身叙事漫画风**（暖灰带帽卫衣 + 银色 MacBook）与标志性 **#FFAE36 缝线篮球玩偶伙伴**，让人物自然融入图解与实操画面。

![何19品牌资产总览](output/he19-brand-assets.png)

[复用视频设计 Skill（.agents/skills/he19-comic-video）](.agents/skills/he19-comic-video/SKILL.md) · [品牌视觉与视频规范](BRAND-GUIDE.md) · [视频 Design Tokens（frame.md）](source/video/frame.md) · [完整素材目录](kit/README.md)

---

## 核心资产与工作流

| 模块 | 文件与入口 | 说明 |
| --- | --- | --- |
| **何19视频设计 Skill** | [.agents/skills/he19-comic-video/](.agents/skills/he19-comic-video/SKILL.md) | 固化真人脸型神态与弱化单侧小痣规范、多服装切换、4 套「何19」胸标选型、色板字体、圆角硬投影、GSAP 动效与 HyperFrames 验收清单 |
| **多服装漫画动作包 + 4 套「何19」胸标 + 篮球玩偶** | [kit/identity/comic/](kit/identity/comic/) · [预览总览](previews/comic-kit.png) | 默认暖灰连帽卫衣（8/8 完整）+ 夏日黑白条纹短袖（[summer-striped-tee/](kit/identity/comic/summer-striped-tee/)，8/8 完整）+ 深蓝条纹领夹克差异化动作包（[navy-zip-jacket/](kit/identity/comic/navy-zip-jacket/)，8/8 完整）+ 4 套矢量胸标（[logos/](kit/identity/comic/logos/)，16 文件）+ 三态篮球玩偶 |
| **概念图解样片（24s · 1080p）** | [播放缓存样片](output/he19-cache.mp4) · [关键帧预览](previews/video-keyframes.png) | HyperFrames 模块化子场景（[s1-hook](source/video/compositions/s1-hook.html) → [s2-architecture](source/video/compositions/s2-architecture.html) → [s3-myth](source/video/compositions/s3-myth.html) → [s4-recap](source/video/compositions/s4-recap.html)），人物站在缓存卡片后讲解，篮球玩偶沿弧线跑完 MISS/HIT |
| **工具实操模板与样片（15.5s · 1080p）** | [Walkthrough V2 模板](kit/video/walkthrough/README.md) · [播放实操样片](output/he19-snapgo.mp4) · [关键帧预览](previews/snapgo-action.jpg) | 3/4 桌前银色 MacBook 开场 + 暖色工作台圆角录屏视窗 + 同步步骤胶囊 + 左下角实时人物反应窗 |
| **通用简介与口播文案** | [PROFILE-COPY.md](kit/copy/PROFILE-COPY.md) | 个人介绍、视频开场/片尾口播句式模板 |
