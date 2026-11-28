---
name: He19 Narrative Comic
colors:
  paper: "#FAF5E8"
  paper-highlight: "#FFFDF7"
  paper-edge: "#EFE3CA"
  paper-border: "#DFD1B5"
  dark-bg: "#121824"
  dark-surface: "#1B2436"
  dark-border: "#2D3B55"
  ink: "#14213A"
  ink-line: "#231B17"
  muted: "#5D534A"
  muted-dark: "#C2CBD8"
  hoodie: "#B4B9C2"
  accent: "#FFAE36"
  accent-deep: "#E87D20"
  amber-soft: "#FFF4DC"
  coral: "#D64531"
  coral-soft: "#FCEAE6"
  cobalt: "#2563EB"
  cobalt-soft: "#EAF1FE"
  emerald: "#1E7E4E"
  emerald-soft: "#E7F6EE"
typography:
  headline:
    fontFamily: '"He19Comic", sans-serif'
    fontWeight: 700
    fontSize: "62px–74px"
    lineHeight: "1.16"
    letterSpacing: "-0.02em"
  body:
    fontFamily: '"He19Comic", sans-serif'
    fontWeight: 400
    fontSize: "24px–29px"
    lineHeight: "1.45"
  subtitle:
    fontFamily: '"He19Comic", sans-serif'
    fontWeight: 700
    fontSize: "36px"
    lineHeight: "1.3"
  kicker:
    fontFamily: '"JetBrains Mono", monospace'
    fontWeight: 700
    fontSize: "18px"
    letterSpacing: "0.08em"
rounded:
  presenterCard: "26px"
  darkPanel: "26px"
  card: "24px"
  window: "24px"
  bubble: "22px"
  subCard: "18px"
  badge: "14px"
  button: "12px"
  pill: "999px"
spacing:
  framePadding: "64px"
  cardGap: "28px"
  subtitleBottom: "30px"
motion:
  energy: medium
  easing:
    entry: "power3.out"
    playful: "back.out(1.2–1.6)"
    pulse: "sine.inOut"
    travel: "power2.inOut"
    exit: "power3.inOut"
  duration:
    entrance: 0.42
    transition: 0.46
---

# He19 Narrative Comic Design Spec

> 本文件作为 HyperFrames 工程根目录的 `frame.md` Spec 使用；更完整的使用指南与检查清单见项目内 Skill：[.agents/skills/he19-comic-video/SKILL.md](../../.agents/skills/he19-comic-video/SKILL.md)。

## Visual Rules

- **Canvas & Depth**: 概念讲解与总结默认使用暖米纸感画布（`#FAF5E8` 基底配 `#FFFDF7` 中心高光与 28px 微弱点阵纸纹），代码/避坑对比页切换深海炭蓝（`#121824`）配 `rgba(255,174,54,0.16)` 暖橙背光。
- **Character Integration**: 何19采用 4.5–5 头身暖色调赛璐璐漫画形象（银框眼镜、左眼下方小痣、白色 AirPods、`#B4B9C2` 暖灰带帽卫衣配深海墨蓝 `#14213A`「何19」字样、桌前场景搭银色苹果 MacBook），与 `#FFAE36` 缝线篮球玩偶共同出镜。优先让人物与卡片产生前后遮挡景深或动作呼应，并让篮球玩偶沿路径跑动演练流程。
- **Card & Diagram Grammar**: 标准卡片 `#FFFDF7` 奶油卡面、`3px solid #14213A` 描边、`24px` 圆角、顶部语义色带及纸感硬投影（`0 9px 0 #DFD1B5`）；对话气泡 `22px` 圆角配尖角尾；连接线使用带深蓝描边与高光虚线的弯曲立体箭头。
- **Screen Recordings**: 实操录屏置于暖色工作台上的 `24px` 圆角桌面视窗中；左侧常驻 `26px` 圆角 `HE19 // LIVE GUIDE` 人物反应窗，顶部用 `999px` 步骤胶囊同步提示进度。
- **Subtitles**: 底部居中白字（`36px`）配 `rgba(20,33,58,0.90)` 底与 `2.5px solid #FFAE36` 外描边，浅底深底均高对比易读。
