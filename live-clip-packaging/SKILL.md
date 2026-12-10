---
name: live-clip-packaging
description: Turn long livestreams, lectures, workshops, interviews, or courses into faithful short clips with transcript-based selection, subtitles, and cover copy. For 飞象老师 livestream replays, follow the four-clip vertical packaging workflow and show the website replay prompt only in the final 30 seconds.
---

# Live Clip Packaging

## Core Principle

Treat the task as editorial selection first, clipping second. Do not decide the best segment from a partial transcript unless the user explicitly asks for a quick rough cut.

Default to one high-value continuous original-speech segment. Avoid montage-style stitching unless the user asks for it.

## Workflow

1. Copy or reference the source video in the project workspace.
2. Inspect duration, resolution, audio streams, and available local tools.
3. Extract audio and produce a full timestamped transcript before judging content.
4. Read the full transcript and score candidate segments for:
   - high usefulness to the target audience
   - clear method or insight
   - emotional or memorable phrasing
   - share/save value
   - clean start and end boundaries
5. Recommend one segment under 5 minutes, preferably continuous.
6. Show the user the selected time range and the original-speech logic. Do not present rewritten narration as if it will appear in the video.
7. Wait for user confirmation before final editing.
8. Export:
   - a no-subtitle clean video
   - a matching `.srt` subtitle file
   - optionally a burned-subtitle version
   - 3 cover screenshot candidates when requested
9. Package the video for distribution with 3 choices for each copy layer.

## Editing Rules

- Preserve original speech. Do not add voiceover, summary narration, or rewritten logic.
- Trim only necessary breath gaps, obvious dead air, false starts, and long pauses.
- Keep the final video under 5 minutes unless the user explicitly changes the limit.
- Normalize speech loudness enough for clear mobile listening.
- Prefer clean 1080p H.264 MP4 output and separate SRT.
- If using a cloud editor such as ChatCut, first provide only the confirmed segment as the asset when possible, so the tool cannot pull unrelated parts of the source.
- If the cloud editor times out or returns server errors, continue locally with ffmpeg/Python rather than blocking the user.

## Packaging Rules

Use packaging copy for clicks and sharing first. The fixed output format is:

1. **Cover Main Title**: 3 choices. Use numbers, contrast, outcome, pain, or collection value.
2. **Method Line**: 3 choices. State the actionable method or framework in one line.
3. **Quote Box / Personal Insight**: 3 choices. Add emotion, belief, or a memorable teaching insight. Keep to one or two short sentences.

Do not make packaging copy too academic. Aim for a teacher to understand and want to click within one second.

## 飞象老师：四条直播切片

处理飞象老师直播回放时，读取 [references/feixiang-workflow.md](references/feixiang-workflow.md)。默认先完整转录、提出四个有独立论述的选题并核对原话，再由用户确定选题与封面标题后精剪；每条不超过 3 分钟。已确认的竖版包框、美术、字幕、音乐和官网提示都在该参考文件中说明。不要把标题中的推论写成嘉宾说过的结论。

## 飞象老师直播回放：结尾官网提示

处理飞象老师的竖版直播切片时，保留已确认的包框、横版画面、字幕和底部落款。**仅在每条成片的最后 30 秒**，在横版画面下方显示官网提示；此前画面和封面不显示。提示出现后保持到结束，不遮挡字幕。若成片不足 30 秒，从开头显示。

使用 [assets/feixiang_replay_cta_942x1672.png](assets/feixiang_replay_cta_942x1672.png) 作为已确认的透明叠层，按成片尺寸等比适配。可用 [scripts/apply_replay_cta.py](scripts/apply_replay_cta.py) 对最终成片添加该叠层。它是左侧对齐视频框的直线边框，顶部有小尖角；只含两行文字，没有视频标签或箭头。边框为品牌浅绿 `#CBF4BE`、基准宽度 2 px，「飞象学院」为品牌亮绿 `#38EA65`。文案固定为：

> AI 工作坊完整直播回放在  
> 飞象老师官网左侧「飞象学院」内定期更新。

这条信息用于回答观众“完整直播回放在哪看”的高频问题，并引导访问飞象老师官网。输出前检查提示出现前后各一帧、最后一帧，以及字幕可读性；音频和片长应与已确认的成片一致。

## Reference

Read `references/packaging-framework.md` when generating titles, method lines, quote boxes, or cover text.
