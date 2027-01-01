# 分镜格式

一份 UTF-8 JSON 驱动两种播放方式。以下内容保存为 `story.json` 即可试跑。画布为 1280 × 480，背景色为 `#0b2424`。第一层固定河岸，第二步让叶子沿水面运动。箭头和文字给出终点，使用者拖动时间轴时可以回看过程。

```json
{
  "title": "怎样看出水流的方向？",
  "subtitle": "观察一片落叶",
  "pages": [{
    "chapter": "观察",
    "title": "叶子离开了哪一块石头？",
    "steps": [
      {"label": "记住起点", "caption": "一片叶子落在左岸边的石头旁。", "seconds": 4},
      {"label": "跟着叶子走", "caption": "叶子向右漂，说明这里的表层水正向右流。", "notes": "这个判断假设没有明显的风。", "seconds": 6}
    ],
    "layers": [
      {"from": 1, "alt": "水面上伸出一块灰色石头。", "enter": "none",
       "svg": "<path d='M30 265 H1250' stroke='#8ddff0' stroke-width='8'/><ellipse cx='144' cy='240' rx='63' ry='31' fill='#8fa5ad'/>"},
      {"from": 1, "to": 1, "alt": "叶子在左侧。", "enter": "rise",
       "svg": "<path d='M240 246 Q275 172 330 246 Q285 276 240 246' fill='#b8ef76'/>"},
      {"from": 2, "alt": "叶子漂向右边。", "enter": "none",
       "svg": "<path d='M240 246 Q275 172 330 246 Q285 276 240 246' fill='#b8ef76'/>",
       "motion": {"dx": 740, "dy": 0, "seconds": 3.4}},
      {"from": 2, "alt": "箭头标出水流方向。", "enter": "draw", "duration": 3,
       "svg": "<path d='M300 340 H1010 M982 315 L1010 340 L982 365' stroke='#ffdb94' stroke-width='9' fill='none'/>"},
      {"from": 2, "alt": "水往右流。", "enter": "rise", "delay": 3.3,
       "svg": "<text x='900' y='150' font-size='40' fill='#ffdb94'>水往右流</text>"}
    ]
  }]
}
```

## 字段与计时

| 对象 | 必填 | 可选 |
|---|---|---|
| 顶层 | `title`、`pages` | `subtitle` |
| 每页 | `title`、`steps`、`layers` | `chapter` |
| 每步 | 按钮短语 `label`、完整字幕 `caption` | `notes`、`seconds`（默认 6）、`audio` |
| 每层 | `from`、`alt`、`svg` 或 `src` 二选一 | `to`、`enter`、`delay`、`duration`、`motion`，图片另可用 `x y width height` |
| 位移与缩放 | dx、dy、seconds | delay、scale |

- `from` 和 `to` 用本页从 1 起算的步号，包含首尾，省略 `to` 就保留至页末。数组中靠后的图层在上方。每步至少有一层可见，且至少新增或移除一层。让第一层以 `enter: "none"` 从第 1 步直接呈现。
- 入场方式有 `none`（立即显示）、`fade`（默认淡入）、`rise`（上浮）、`slide`（从左滑入）、`zoom`（缩放）、`reveal`（从画布左边向右揭开）、`grow`（水平展开）、`draw`（按线长描边，宜用无填充路径）。位移独立于入场，单位为画布坐标，向右、向下为正。motion 可额外设置正数 scale，以图层自身中心为原点，从原始大小同步缩放到目标倍数。只想改变大小时保留 dx 和 dy，均填 0。
- 时间单位为秒，两个 delay 都相对该层首次出现的步骤起点。入场延迟加时长、位移延迟加时长各自不能超过该步时长。入场默认至多 0.7 秒。动画结束后保持终态。手动操作会缩短预览，自播放保留真实时长。
- SVG 只写 XML 片段，允许 `g path line rect circle ellipse polyline polygon text tspan`，直接写几何、填色、描边和文字属性。不要加 svg 外框、命名空间、style、脚本、事件、链接或外部资源。按 XML 规范转义特殊字符。详见 [构建器](../scripts/build.py) 的 TAGS 和 ATTRS。
- 图片 `src` 是 PNG、JPEG、WebP 文件。位置和宽高默认为 0、0、1280、480，保持比例居中。旁白 `audio` 是逐步录制的 PCM WAV，实际时长覆盖 seconds，建议单声道 16 位。所有路径相对分镜所在目录，禁止绝对路径、上级目录和外链。构建时将素材完整嵌入两份 HTML，事先清除不宜发布的元数据。
- 调试单步时可以在打开的文件地址后加 `#film-2-1` 或 `#ppt-2-1` 再刷新。两个数字分别是页和步。示例必须有对应页，超出范围会停在范围边界。
