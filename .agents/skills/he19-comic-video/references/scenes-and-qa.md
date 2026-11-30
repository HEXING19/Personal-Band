# 角色动作索引、场景配方与质量校验流程

## 1. 人物、多服装包、「何19」胸标与玩偶素材清单（`kit/identity/comic/`）

所有图片均已去除白边与杂边并按真人神态与弱化单侧左脸颊浅棕小痣规范精修，可直接拷贝至具体视频工程的 `assets/comic/` 使用（默认目录为 `#B4B9C2` 暖灰带帽卫衣，桌前场景为拉丝银色苹果 MacBook）：

| 文件名 | 尺寸 | 姿态说明 | 推荐使用位置 |
| --- | --- | --- | --- |
| `avatar-comic.png` | 512 × 512 | 暖橙底深蓝框圆形漫画头像 | 右上角 `.brand-chip` 常驻胶囊、片尾署名 |
| `he19-full-buddy.png` | 407 × 717 | 全身站立怀抱玩偶、左掌欢迎 | 讲者介绍开场、大视角封面 |
| `he19-bust.png` | 403 × 655 | 正面半身微抿浅笑像 | 圆角介绍窗口、小窗人物头像 |
| `he19-think.png` | 315 × 480 | 托下巴歪头提问 + 怀抱好奇玩偶 | Hook 场景左半区提出反常识问题（配合气泡与星芒） |
| `he19-behind-cards.png` | 578 × 644 | 正面半身伸手讲解（专配遮挡景深） | 放在步骤卡之后（`z-index: 2` 低于卡片 `z-index: 4`） |
| `he19-point-right.png` | 419 × 545 | 3/4 侧身抱玩偶指点右侧 | 站在左侧指向右侧深色时间轴、代码区或录屏反应窗 |
| `he19-desk-coding.png` | 600 × 631 | 3/4 正侧身坐木桌操作银色 MacBook + 玩偶蹲桌角 | 工具实操开场右侧主画面，交代为什么要打开软件 |
| `he19-thumbs-up.png` | 345 × 717 | 全身站姿微抿浅笑竖起大拇指 | 总结收尾与点赞引导 |
| `buddy-run-packet.png` | 536 × 341 | 篮球玩偶抱数据包奔跑 | 沿 SVG 贝塞尔轨迹动态跑完架构流程 |
| `buddy-detective.png` | 398 × 334 | 篮球玩偶举放大镜排查 | 配合问题卡片/故障红框提示细节错误 |
| `buddy-wave.png` | 399 × 330 | 篮球玩偶招手互动 | 与 `he19-thumbs-up.png` 组合收尾告别 |

### 1.1 多服装包目录与选用策略

除根目录默认的暖灰带帽卫衣（8/8 完整）外，还可整套拷贝子目录替换 `assets/comic/`，但同一支视频或连续分镜内应保持服装一致：

| 服装套组 | 路径 | 当前完成度 | 已包含素材与适用场景 |
| --- | --- | --- | --- |
| **夏日黑白条纹短袖 T 恤** | `kit/identity/comic/summer-striped-tee/` | **8/8 完整** | 含 `avatar-comic.png`、`he19-bust.png`、`he19-full-buddy.png`、`he19-think.png`、`he19-behind-cards.png`、`he19-point-right.png`、`he19-desk-coding.png`、`he19-thumbs-up.png`（`335×717`）；可整套替代暖灰卫衣用于夏日轻松技术视频 |
| **深蓝红白条纹领拉链夹克** | `kit/identity/comic/navy-zip-jacket/` | **8/8 完整**（含 6 个全新动作） | 含 `avatar-comic.png`（`512×512`）、`he19-bust.png`（`403×655`）、**`he19-wave-walk.png`**（`386×717` 迈步挥手抱玩偶）、**`he19-compare-hands.png`**（`489×655` 双手托举对比 A/B）、**`he19-eureka-finger.png`**（`464×655` 举指点题 + 玩偶）、**`he19-tablet-notes.png`**（`419×655` 手持银色平板触控笔讲解）、**`he19-arm-crossed-chill.png`**（`471×655` 抱臂旁观思考 + 玩偶趴肩）、**`he19-peace-outro.png`**（`363×717` 单手插兜比耶收尾 + 玩偶互动） |

### 1.2 4 套「何19」设计胸标（`kit/identity/comic/logos/`，共 16 个文件）

每套均导出 SVG 与高清 PNG，供视频片头、左下角品牌水印、卡片徽章或新服装渲染时由 AI 按视频基调自由挑选：

| 方案 | 文件名 | 风格特点与适用场景 |
| --- | --- | --- |
| **方案 A · Kinetic Tech** | `logo-a-kinetic-light.{svg,png}` · `logo-a-kinetic-dark.{svg,png}` | 锐利 14° 斜切「何」+ 等宽几何「19」，偏系统架构、网络协议、CLI 极客片 |
| **方案 B · Comic Pop** | `logo-b-comic-light.{svg,png}` · `logo-b-comic-patch.{svg,png}` | 粗墨线圆润笔触配暖橙微倾贴纸块，偏轻松故事感科普与口播 |
| **方案 C · Tech Crest** | `logo-c-tech-light.{svg,png}` · `logo-c-tech-patch.{svg,png}` | 含终端符号 `>=` 的工牌徽章框架，偏 AI Agent、自动化工作流与编码实战 |
| **方案 D · Street Varsity** | `logo-d-varsity-light.{svg,png}` · `logo-d-varsity-patch.{svg,png}` | **当前人物胸标默认款**：切角几何「何」+ 微倾 `#FFAE36` 圆角徽章「19」，街头卫衣感强且小字号缩略图依旧醒目 |

---

## 2. 两类标准视频工程用法

### A. 概念图解类（参考 `source/video/`）

- 宿主 `index.html` 挂载 4 个独立子场景：
  1. **`s1-hook.html`（0–5.68s）**：左 `he19-think.png` + 对话气泡 + SVG 闪烁星芒；右双张 `.comic-card`（珊瑚红对比卡 vs 翡翠绿对比卡）+ 动态进度条。
  2. **`s2-architecture.html`（5.2–15.22s）**：3 列 472px 架构卡（`CLIENT → CACHE → ORIGIN`）+ `he19-behind-cards.png` 站在中间卡之后 + 弯曲 SVG 虚线脉冲箭头 + `buddy-run-packet.png` 先跑 MISS 回路再跑 HIT 秒回。
  3. **`s3-myth.html`（14.8–20.28s）**：切换 `.bg-dark` 夜间对比底；左 `he19-point-right.png` + 警示气泡；右 `.s3-panel` 列出时间轴（`10:00` → `10:01`）与渐变提示框 `.myth-fix` + 代码芯片。
  4. **`s4-recap.html`（19.8–24.0s）**：回暖米纸底；左 `3` 条编号记忆卡 `.recap-item` + 署名胶囊 `.s4-signoff`；右 `he19-thumbs-up.png` + `buddy-wave.png`。
- **HyperFrames 写法注意**：
  - 每个子场景必须将 `<link>`、`<style>`、`<div id="root" data-composition-id="...">` 和 `<script>` 全写在 `<template>` 内；
  - 宿主容器用 `#main-root`，`he19-theme.css` 中不要定义全局 `#root`，否则会覆盖子场景尺寸；
  - 装饰性角落胶囊（如 `18px` `.kicker-pill`）加 `data-layout-ignore`，避免触发 28px 可读字号底线误报。

### B. 工具实操录屏类（Walkthrough V2）

使用 [kit/video/walkthrough/render.py](../../../../kit/video/walkthrough/render.py) 一键生成与校检：

```bash
python3 kit/video/walkthrough/render.py \
  <script.json> \
  <recording.mp4> \
  <output.mp4> \
  --quality high
```

- 需要持久化工程文件方便微调时，可追加 `--project-dir <临时工作目录>`；仅校检不出片可加 `--no-render`。
- JSON 配置必填结构参考 [snapgo.json](../../../../kit/video/walkthrough/snapgo.json)：
  - `title` / `subtitle` / `kicker`
  - `bug_badge` / `bug_button_text` / `bug_note` / `hook_bubble` / `hook_caption`
  - `intro_duration`（建议 `4.2`）、`window_title`
  - `steps[]`：`at`（相对录屏起点的秒数）、`label`、`bubble`、`sprite`（来自 `kit/identity/comic/`）、`caption`。

---

## 3. 导出前验收 Checklist

1. **静态与动画编译校验**：
   `npx --yes hyperframes@0.9.104 check <project-dir> --no-cache`
   确认 **0 errors**（Contrast 需全数通过 WCAG AA；字幕区标注 `data-layout-allow-caption-zone`）。
2. **高画质成片导出**：
   `npx --yes hyperframes@0.9.104 render <project-dir> --quality high --fps 30 --output <output.mp4>`
3. **媒体轨与视觉抽帧复检**：
   - `ffprobe -v error -show_entries format=duration,size -show_entries stream=codec_type,width,height,r_frame_rate -of compact <output.mp4>`
   - 用 `ffmpeg` 在各转场中段抽取 PNG 拼成 2×2 预览图并打开目视检查：确认字体圆润粗体渲染正常、气泡尾巴贴合描边无断线、人物灰卫衣与玩偶叠加遮挡关系自然。
