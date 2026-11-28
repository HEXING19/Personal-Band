# 何19 实操录屏融合视频模板（Walkthrough V2）

用统一暖色调叙事漫画角色（灰带帽卫衣 + 银色苹果 MacBook）与篮球玩偶，配合桌面录屏与同步步骤条，直接通过 HyperFrames 渲染 1080p 成片。

## 使用方法

在仓库根目录运行：

```bash
python3 kit/video/walkthrough/render.py \
  kit/video/walkthrough/snapgo.json \
  source/video/snapgo/recording.mp4 \
  output/he19-snapgo.mp4
```

如需保留中间工程目录做二次精调，可追加 `--project-dir source/video/snapgo-walkthrough`。

## 模板结构

- **开场钩子（Scene 1）**：3/4 正侧身桌前操作银色 MacBook 插画 + 桌面篮球玩偶 + 问题高亮侦探卡，交代「为什么要看这段录屏」。
- **实操演示（Scene 2）**：暖米色纸感工作台背景 + 顶部同步步骤胶囊 + 左侧圆角叙事人物反应窗（随操作切换指点、侦探、点赞状态）+ 右侧圆角 macOS 录屏视窗 + 底部高对比字幕。
- **复用新选题**：复制 `snapgo.json` 改写标题、钩子文案与各步骤时间戳即可。视觉设计细则见 [he19-comic-video Skill](../../../.agents/skills/he19-comic-video/SKILL.md)。
