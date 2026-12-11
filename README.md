# 飞象老师直播回放切片 Skill

把 90 分钟左右的直播回放整理为四条可独立传播的竖版短视频。仓库包含 Codex skill、已确认的深绿包框素材、最后 30 秒的「飞象学院」提示叠层，以及给接手同事看的 [在线 HTML 交接说明](https://zijian1860.github.io/feixiang-live-clip-packaging/)。

## 接手方式

1. 阅读 [在线 HTML 交接说明](https://zijian1860.github.io/feixiang-live-clip-packaging/) 和 [skill 入口](live-clip-packaging/SKILL.md)。
2. 将 `live-clip-packaging` 文件夹复制到本机 `~/.codex/skills/`，然后在新会话里使用 `$live-clip-packaging`。
3. 向项目负责人取得本期的原直播视频、品牌标志、已授权配乐及既有包框成片；这些媒体文件不在仓库中。

```bash
cp -R live-clip-packaging ~/.codex/skills/
```

## 当前已确认的关键规则

- 完整转录后选题，通常做四条，每条不超过 3 分钟；先确认选题和标题再精剪。
- 标题写给教师观众，教学场景和方法要清楚，必须能由片中嘉宾原话支撑。
- 已确认的人声约 1.1 倍速，开头尽快出现人声；字幕逐句精校。
- 轻快、温暖的电子配乐随人声起伏，不用强鼓点压讲述；句尾接简洁音效。
- 竖版包框使用飞象老师深绿色系；横版直播画面居中，字幕放在画面下方。
- 「飞象学院」官网提示**只在最后 30 秒出现**，封面和此前画面保持原样。提示框左边线与视频框左边线对齐，不遮挡字幕。

完整流程与视觉参数在 [飞象老师工作流](live-clip-packaging/references/feixiang-workflow.md) 中。若已有未加提示的竖版成片，可使用 [结尾提示脚本](live-clip-packaging/scripts/apply_replay_cta.py)：

```bash
python3 live-clip-packaging/scripts/apply_replay_cta.py 原版.mp4 官网提示版.mp4
```

脚本需要 `ffmpeg` 与 `ffprobe`；仅重编码画面，复制原音轨，并检查输出时长。仓库不包含直播原视频、嘉宾肖像、付费配乐或登录凭据。
