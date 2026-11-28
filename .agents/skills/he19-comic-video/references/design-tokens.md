# 何19 视频设计规范 Token 全表（1920 × 1080）

以下数值直接来自当前通过视觉验收与 `hyperframes check` 零错误校验的生产模板（[he19-theme.css](../../../../source/video/styles/he19-theme.css)、[compositions/](../../../../source/video/compositions/) 及 [walkthrough/template.html](../../../../kit/video/walkthrough/template.html)）。

---

## 1. 色彩系统（Palette Tokens）

### 背景与画布
| Token | 色值 | 用途 |
| --- | --- | --- |
| `--paper` | `#FAF5E8` | 暖米纸感主底色 |
| `--paper-hi` | `#FFFDF7` | 中心椭圆高光 & 漫画卡片/气泡表面 |
| `--paper-edge` | `#EFE3CA` | 画布四角暖米暗角 & 进度条轨道底 |
| `--paper-border` | `#DFD1B5` | 浅底卡片硬投影色 & 次级分割线 |
| `.bg-paper::after` | `rgba(20, 33, 58, 0.045)` | 1.4px 圆点纹理，间距 `28px × 28px`，透明度 `0.7` |
| `--dark-bg` | `#121824` | 深海炭蓝夜间/代码/避坑页主底色（局部叠 `rgba(255,174,54,0.16)` 与 `rgba(37,99,235,0.14)` 径向光晕） |
| `--dark-surface` | `#1B2436` | 深色页主面板背景（内部时间轴条目 `#141C2B`，代码芯片 `#0D121B`） |
| `--dark-border` | `#2D3B55` | 深色卡片内部边框 |

### 墨线、文本与角色服装
| Token | 色值 | 用途 |
| --- | --- | --- |
| `--ink` | `#14213A` | 主标题、卡面粗边框、深蓝字与「何19」胸口字样 |
| `--ink-line` | `#231B17` | 漫画人物、玩偶、抽绳与道具的暖黑描边 |
| `--muted` | `#5D534A` | 浅底副标题、卡片解释正文 |
| `--muted-dark` | `#C2CBD8` | 深底副标题与辅助说明文字 |
| 深底主标题 / 正文 | `#FFFDF7` / `#E2E8F0` | 深海炭蓝画布上的高对比白字 |
| 人物服装 / 银色 Mac | `#B4B9C2` | 暖灰带帽卫衣基准色调与拉丝银 MacBook 外壳 |

### 品牌主色与语义色
| Token | 主色 | 柔和底 / 配套深字 | 语义场景 |
| --- | --- | --- | --- |
| `--orange` | `#FFAE36` | `--amber-soft`: `#FFF4DC` / 深橙高光 `#E87D20` | 品牌主强调、高亮块、激活胶囊、字幕外框、篮球玩偶、箭头高光 |
| `--cobalt` | `#2563EB` | `--cobalt-soft`: `#EAF1FE` | 第 1 步、客户端节点、步骤编号 `01` |
| `--coral` | `#D64531` | `--coral-soft`: `#FCEAE6` / 深红字 `#9F2A1A` | 问题点、Bug 高亮圈、未命中 MISS、警示标签 |
| `--emerald` | `#1E7E4E` | `--emerald-soft`: `#E7F6EE` / 深绿字 `#135D39` | 命中 HIT、完成状态、正确方案、步骤编号 `03` |

---

## 2. 字体与字号体系（Typography）

### 字体文件与加载
- **中文字体 `He19Comic`**（Yuanti SC 圆润风格精简子集，覆盖 ASCII + GB2312 共 6,763 个常用汉字）：
  - 正文 `font-weight: 400` → `fonts/he19-body.ttf`
  - 标题 / 强调 `font-weight: 700` → `fonts/he19-display.ttf`
- **英文标签与代码 `JetBrains Mono`**：`font-weight: 700`（或由 HyperFrames Google Fonts 缓存注入）。
- **禁止**在 HTML 中依赖 `he19-ui.otf` 或本机未打包系统字体，避免 Linux/无头 Chrome 回退成生硬宋体/方体。

### 精确字号与行距规范（基于 1920 × 1080 画布）
| 元素角色 | 字体 | 字号 | 字重 | 行高 / 字距 |
| --- | --- | --- | --- | --- |
| **主页面大标题（开场 Hook）** | `He19Comic` | `74px` | `700` | `line-height: 1.16` · `letter-spacing: -0.02em` |
| **次级场景大标题（Walkthrough / 原理页）** | `He19Comic` | `62px – 68px` | `700` | `line-height: 1.16` · `letter-spacing: -0.02em` |
| **全局底部字幕（`.subtitle-text`）** | `He19Comic` | `36px` | `700` | `line-height: 1.3`（白字 `#FFFFFF` + 描边框） |
| **节点标题 / 总结条标题 / 方案标题** | `He19Comic` | `32px` | `700` | 常规 |
| **大卡片首行 / 流程 Lead / 模拟卡片标题** | `He19Comic` | `30px` | `700` | 常规 |
| **页面副标题（`.hero-sub`）** | `He19Comic` | `29px` | `400` | `line-height: 1.45` |
| **漫画卡顶栏 / 对话气泡 / Bug 按钮文字 / 深底时间轴文案** | `He19Comic` | `27px – 28px` | `700`（时间轴正文 `400`） | 气泡 `line-height: 1.32 – 1.38` |
| **签名条 / Bug 侦探注 / 正文解释（建议不低于 `28px` 优先，次要注释 `22–26px`）** | `He19Comic` | `22px – 26px` | `400` / `700` | `line-height: 1.4 – 1.45` |
| **步骤胶囊 / 指标数字 / 徽章标签** | `He19Comic` / `JetBrains Mono` | `20px – 26px` | `700` | `white-space: nowrap` |
| **右上角 `何19` 署名胶囊** | `He19Comic` | `22px` | `700` | 头像 `38px × 38px` 圆形 |
| **左上角章节 Kicker 胶囊（`.kicker-pill`）** | `JetBrains Mono` | `18px` | `700` | `letter-spacing: 0.08em`（需加 `data-layout-ignore` 避免 28px 字体底线警告） |

---

## 3. 圆角、描边与纸感投影体系（Radii, Borders & Shadows）

统一采用**「深海墨蓝粗描边 + 实色向下硬偏移投影」**（不做模糊弥散灰色阴影），体现漫画与卡片叠加的纸张厚度：

| 组件类型 | 圆角 `border-radius` | 边框 `border` | 阴影 `box-shadow` | 内边距 `padding` |
| --- | --- | --- | --- | --- |
| **人物反应大窗（`.presenter-card`）** | `26px` | `3px solid #14213A` | `0 10px 0 #DFD1B5` | 顶栏 `14px 20px`，内舞台边距 `8px 14px 14px` |
| **深色对比主面板（`.s3-panel`）** | `26px` | `3px solid rgba(255,174,54,0.72)` | `0 18px 42px rgba(0,0,0,0.35)` | `34px`，子项间距 `gap: 22px` |
| **标准漫画图解卡（`.comic-card`） / macOS 录屏窗（`.studio-window`）** | `24px` | `3px solid #14213A` | `0 9px 0 #DFD1B5`（录屏窗 `0 12px 0 #DFD1B5`） | 卡头 `16px 24px`（带 `3px solid #14213A` 底线），卡身 `24px` |
| **漫画对话气泡（`.comic-bubble`） / 节点图标框 / 总结列表项** | `22px` | `3px solid #14213A`（图标框 `2.5px`） | `0 6px 0 – 0 7px 0 #DFD1B5` | 气泡 `20px 26px`；总结卡 `22px 28px` |
| **内部反应区 / 内嵌 Mock 框 / 深色步骤卡 / 数字方块 / Bug 圈** | `18px – 20px` | `2px – 2.5px solid #14213A`（数字框 `3px`，Bug 红虚线圈 `4px dashed #D64531`） | 无或极轻 | 反应气泡 `16px 18px`；Mock `26px 28px` |
| **底部字幕胶囊（`.subtitle-text`） / 状态徽章 / 代码芯片** | `14px` | `2.5px solid #FFAE36`（状态徽章 `2.5px solid #14213A`） | 字幕 `0 8px 24px rgba(20,33,58,0.22)` | 字幕 `8px 24px` |
| **行内橙色高亮块 / 按钮 / 提示条** | `12px` | `2.5px solid #14213A` | 高亮块 `0 4px 0 #14213A` | 高亮 `2px 14px`；按钮 `14px 22px` |
| **Kicker / 品牌角标 / 步骤胶囊 / 进度条** | `999px`（全圆角） | `2.5px – 3px solid #14213A` | `0 4px 0 #DFD1B5`（激活步骤 `0 5px 0 #14213A`） | 胶囊 `9px 18px` ～ `14px 28px` |

---

## 4. 安全边距、动效与音频规范

- **画面安全区**：
  - 主容器边界：`top: 36–40px`，`left/right: 56–72px`（常规卡片区左右边距 `64–84px`）。
  - 底部字幕安全区：`left: 120px; right: 120px; bottom: 30px`，必须标注 `data-layout-allow-caption-zone`。
- **GSAP 动画曲线与节奏**：
  - 主元素入场：`duration: 0.42–0.48s`，`ease: "power3.out"`。
  - 玩偶/卡片弹性弹出：`duration: 0.40–0.46s`，`ease: "back.out(1.2–1.6)"`。
  - 节点强调脉冲：`duration: 0.45–0.50s`，`repeat` + `yoyo: true`，`ease: "sine.inOut"`。
  - 玩偶沿路径跑动 / 进度条：`ease: "power2.inOut"` 或 `"power1.inOut"`。
  - 场景横向推拉切换：`duration: 0.46–0.48s`，`ease: "power3.inOut"`，子场景交叠时长约 `0.48s`。
- **音效与音轨**：
  - 录屏画面 `<video>` 放 `data-track-index="0"`（`muted playsinline`）。
  - 录屏原生音轨放独立 `<audio>`，置于 `data-track-index="11"`，`data-volume="1"`。
  - UI 交互与转场音效统一置于 `data-track-index="10"`：
    - `pop.mp3`（气泡/卡片弹出）：`volume="0.45–0.48"`
    - `whoosh-short.mp3` / `whoosh.mp3`（切镜）：`volume="0.50"`
    - `click-soft.mp3` / `click.mp3`（点击/步骤切换）：`volume="0.48–0.55"`
    - `sparkle.mp3`（高亮/命中）：`volume="0.42–0.50"`
    - `chime.mp3`（写入/完成/片尾）：`volume="0.45–0.48"`
    - `error.mp3`（误区警示）：`volume="0.35"`
