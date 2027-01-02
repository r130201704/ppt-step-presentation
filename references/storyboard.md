# 分镜格式

一份 UTF-8 JSON 驱动两种播放方式。以下内容保存为 `story.json` 即可试跑。画布为 1280 × 480，默认画布底色为 `#0b2424`。第一层固定河岸，第二步让叶子沿水面运动。箭头和文字给出终点，使用者拖动时间轴时可以回看过程。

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

## 最小双语分镜

将下面这份独立分镜保存为 `work/story.json`。它只有一页、一步和一个图层。作品名和页标题相同，英文只需翻译一次。

```json
{
  "locale": "zh-CN",
  "title": "水往哪边流？",
  "pages": [{
    "title": "水往哪边流？",
    "steps": [{
      "label": "看箭头",
      "caption": "水向右流。",
      "notes": "请指出箭头的尖端。"
    }],
    "layers": [{
      "from": 1,
      "enter": "none",
      "alt": "蓝色箭头指向右边。",
      "svg": "<path d='M280 270 H1000 M940 210 L1000 270 L940 330' fill='none' stroke='#8ddff0' stroke-width='16'/><text x='640' y='170' text-anchor='middle' font-size='56' data-fit='440' fill='#ffdb94'>向右</text>"
    }]
  }],
  "translations": {
    "en": {
      "水往哪边流？": "Which way does the water flow?",
      "看箭头": "Look at the arrow",
      "水向右流。": "The water flows to the right.",
      "请指出箭头的尖端。": "Point to the tip of the arrow.",
      "蓝色箭头指向右边。": "A blue arrow points to the right.",
      "向右": "To the right"
    }
  }
}
```

在技能根目录运行第一条命令，检查原文清单。运行第二条命令，生成 `dist/flow.ppt.html` 和 `dist/flow.film.html`。两份文件都包含两种语言。

```sh
python -X utf8 scripts/build.py work/story.json --strings
python -X utf8 scripts/build.py work/story.json --out dist --name flow
```

### 提取原文和填写译文

1. 用顶层 `locale` 声明原文语言。支持 `zh-CN`（简体中文）、`en`（英语）、`zh-TW`（繁体中文）、`ja`（日语）、`ko`（韩语）、`es`（西班牙语）、`fr`（法语）、`de`（德语）、`pt-BR`（巴西葡萄牙语）、`ru`（俄语）。旧版单语分镜可直接构建，省略 `locale` 默认按 `zh-CN` 处理。其他语言的单语稿可只填 `locale`。
2. `--strings` 在内存中忽略已有的 `translations`，校验原分镜和素材，只向标准输出（stdout）写一份 JSON 对象。键是去掉首尾空白并去重的原文，值都是空字符串。上例输出 6 个键。命令不会改写分镜、生成 HTML 或调用 AI 自动翻译。
3. 为每种目标语言复制一份清单，由作者或 AI 填写并校对译文，再放入 `translations` 对应语言码下。目标语言不能与原文语言重复。每种语言的键必须与清单完全一致，译文必须是非空字符串。改稿后重新提取，对照增删条目，再正常构建以校验译表。
4. 清单包括作品名、副标题、页标题、章节、步骤名、字幕、讲稿、图层 `alt` 和 SVG `text` 内的文本。空白项跳过，`tspan` 内外的文字分段提取，XML 转义字符按解析后的文本填写。同一句原文在全稿共用同一译文，含义不同就先改写原文。译文只填纯文本，图片里的字需另做成 SVG 文字层才能切换。

### 图中文字和播放语言

- 仅 SVG `<text>` 可写 `data-fit`，填 1 至 1280 的整数，表示这个标注可用的宽度，单位为画布坐标。未填时以原文字宽为准。超宽时播放器可缩小字号、压缩字宽，已设 `textLength` 的文字沿用指定长度。给标注框留出内边距，长译文优先改短，逐种语言看实图。
- 播放器提供十种界面语言。切换时，已有译表的内容同步更新，页、步和播放进度保留。没有对应译表时，控件仍可切换，正文保留原文，并显示内容语言。打开文件时依次采用有效的 `?lang=` 参数、浏览器为同名作品记住的选择、浏览器偏好中有正文的语言、原文语言。
- 字幕按步骤显示，各语言共用时间轴。缺省 `notes` 时，讲稿面板显示当前字幕。每步最多嵌入一段共用的 PCM WAV，切换语言不会翻译、生成或切换旁白。无音频时按 `seconds` 计时。需要不同语言的配音时，分别替换录音并重新构建、复核时长。

## 从工作台构建示例

在浏览器打开技能根目录的 `index.html#studio`。用 `index.html?lang=en&layout=compare&theme=paper#studio` 可查看英文界面的并排比较模板和纸刊讲义风格。工作台用题目与听众生成提示词。下载的 JSON 是包含所选 `theme` 的十语示例，仍保留原案例的文字和画面。

| 叙事模板 | 原始分镜 | 改编时要保留的关系 |
|---|---|---|
| `compare` 并排比较 | [雨水花园](../examples/story.json) | 同一场雨，两条街的径流如何变化 |
| `explain` 分步讲解 | [认猫](../examples/cat.json) | 局部像素怎样逐步提供分类线索 |
| `journey` 流程旅程 | [咖啡之旅](../examples/coffee.json) | 同一批咖啡豆在各站的形态变化 |

[案例画廊](../index.html#gallery)还提供[机翼升力](../examples/flight.json)和[并行探索](../examples/parallel.json)。`layout` 用于工作台选模板。叙事写在分镜的页面、步骤和图层中，JSON 顶层不添加 `layout`。

将下载文件另存为 `work/sample.json`，在技能根目录用 Python 3.9 或更高版本运行第一条命令。第二条命令用同一份源稿另建技术蓝图版。

```sh
python scripts/build.py work/sample.json --out dist/sample --name sample
python scripts/build.py work/sample.json --out dist/blueprint --name sample --theme blueprint
```

每个输出目录都应有 `sample.ppt.html` 和 `sample.film.html`，各自可以离线打开。要制作新内容，将工作台提示词粘贴到已安装此技能的 Codex，让 AI 重做图层、字幕、讲稿和全部译文，保存新分镜，再构建并检查两份成品。

### 视觉主题与优先级

顶层可写 `"theme": "paper"`，与 `title`、`pages` 同级。可选值为 `stage` 现场投影、`paper` 纸刊讲义、`blueprint` 技术蓝图。旧分镜无须添加此字段。

打开播放器时，按以下顺序采用第一个有效设置。

1. 播放器地址的 `theme` 查询参数，例如 `sample.film.html?lang=en&theme=stage#film-1-1`。
2. 构建命令的 `--theme` 覆盖值。只改变这次构建的两个文件，源 JSON 保持不变。
3. 分镜顶层的 `theme`。
4. 默认值 `stage`。

非法的分镜主题或命令行参数会导致构建失败。地址中的非法主题会被忽略。打开后可以在播放器内切换风格，当前页、步骤、语言、播放状态和时间进度保持不变。主题选择不持久化，重新打开时按上述顺序确定初始风格。

## 字段与计时

| 对象 | 必填 | 可选 |
|---|---|---|
| 顶层 | `title`、`pages` | `subtitle`、`locale`、`translations`、`theme` |
| 每页 | `title`、`steps`、`layers` | `chapter` |
| 每步 | 按钮短语 `label`、完整字幕 `caption` | `notes`、`seconds`（默认 6）、`audio` |
| 每层 | `from`、`alt`、`svg` 或 `src` 二选一 | `to`、`enter`、`delay`、`duration`、`motion`，图片另可用 `x y width height` |
| 位移与缩放 | dx、dy、seconds | delay、scale |

- `from` 和 `to` 用本页从 1 起算的步号，包含首尾，省略 `to` 就保留至页末。数组中靠后的图层在上方。每步至少有一层可见，且至少新增或移除一层。让第一层以 `enter: "none"` 从第 1 步直接呈现。
- 入场方式有 `none`（立即显示）、`fade`（默认淡入）、`rise`（上浮）、`slide`（从左滑入）、`zoom`（缩放）、`reveal`（从画布左边向右揭开）、`grow`（水平展开）、`draw`（按线长描边，宜用无填充路径）。位移独立于入场，单位为画布坐标，向右、向下为正。motion 可额外设置正数 scale，以图层自身中心为原点，从原始大小同步缩放到目标倍数。只想改变大小时保留 dx 和 dy，均填 0。
- 时间单位为秒，两个 delay 都相对该层首次出现的步骤起点。入场延迟加时长、位移延迟加时长各自不能超过该步时长。入场默认至多 0.7 秒。动画结束后保持终态。手动操作会缩短预览，自播放保留真实时长。
- SVG 只写 XML 片段，允许 `g path line rect circle ellipse polyline polygon text tspan`，直接写几何、填色、描边和文字属性。不要加 svg 外框、命名空间、style、脚本、事件、链接或外部资源。按 XML 规范转义特殊字符。详见 [构建器](../scripts/build.py) 的 TAGS 和 ATTRS。
- 图片 `src` 是 PNG、JPEG、WebP 文件。位置和宽高默认为 0、0、1280、480，保持比例居中。旁白 `audio` 是逐步录制的 PCM WAV，实际时长覆盖 seconds，建议单声道 16 位。所有路径相对分镜所在目录，禁止绝对路径、上级目录和外链。构建时将素材完整嵌入两份 HTML，事先清除不宜发布的元数据。
- 调试单步时，在文件地址后加 `#film-2-1` 或 `#ppt-2-1` 再刷新。两个数字分别是从 1 起算的页和步，超出范围会停在边界。指定语言时把查询参数放在 `#` 前。例如给雨水示例加上 `?lang=en#film-2-1` 即可用英语打开放映版第 2 页第 1 步。上面的单页双语例子可用 `?lang=en#ppt-1-1`。
