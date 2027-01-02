# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; 现场逐步讲。会后随时看。

**简体中文** · [English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**把讲稿交给 AI，生成两份可离线打开的 HTML。一份由你控制每一步，另一份让听众跟着动画和字幕看完讲解。**

**在线体验**　[现场讲解版 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=zh-CN)　·　[自动放映版 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=zh-CN)　·　[下载技能包 ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)

[![同一场雨落在两条街上，看看雨水花园怎样留住部分雨水，减轻排水管的负担。](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=zh-CN)

*13 秒实录 · 放映片段 1.65 倍速*　·　[在线体验](https://r130201704.github.io/ppt-step-presentation/?lang=zh-CN)

## 一座城市怎样接住一场雨？

同一场雨落在两条街上，看看雨水花园怎样留住部分雨水，减轻排水管的负担。

现场讲解时，按 ← 和 → 逐步演示，用 Page Up 和 Page Down 翻页。自动放映时，点击一次播放。用右上角地球图标旁的菜单切换语言，播放进度保持不变。

示例共 3 页、10 步、82 秒，无配音。播放器内置 10 种界面语言。制作多语言作品时，请让 AI 在分镜里填好各语言的正文译表。

**下载**　[现场讲解版](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.ppt.html)　·　[自动放映版](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.film.html)　·　[源分镜](examples/story.json)

## [提示词工作台 ↗](https://r130201704.github.io/ppt-step-presentation/?lang=zh-CN#studio)

网页只生成提示词。下载的是选定视觉主题的示例分镜。请将提示词粘贴到已安装此技能的 Codex，让 AI 按你的题目重写画面和译文，生成两份 HTML 并离线检查。

- **[并排比较](https://r130201704.github.io/ppt-step-presentation/?lang=zh-CN&layout=compare&theme=stage#studio)** · [一座城市怎样接住一场雨？](examples/story.json)　像比较同一场雨中的两条街一样，左右并排展示相同起点，改变一个条件，跟踪差异产生的过程和结果。
- **[分步讲解](https://r130201704.github.io/ppt-step-presentation/?lang=zh-CN&layout=explain&theme=paper#studio)** · [神经网络怎样认出猫？](examples/cat.json)　像从像素到认出猫一样，每一步只展示一个关键变化，把上一步的结果接到下一步，并解释原因。
- **[流程旅程](https://r130201704.github.io/ppt-step-presentation/?lang=zh-CN&layout=journey&theme=blueprint#studio)** · [一杯咖啡的全球旅行](examples/coffee.json)　像跟随一批咖啡豆从产地走到杯中一样，沿路径追踪同一对象，标出每站的动作与变化。

视觉主题　现场投影 `stage`　·　纸刊讲义 `paper`　·　技术蓝图 `blueprint`

改编时请同步更新讲解目标、图层、字幕、讲稿和全部译文。

```sh
python scripts/build.py examples/cat.json --theme blueprint --out dist --name cat-blueprint
```

## 案例画廊

用提示词改编故事，用原始分镜准确重建演示。

### 一座城市怎样接住一场雨？

[在线体验](https://r130201704.github.io/ppt-step-presentation/?lang=zh-CN&case=rain#gallery)　·　[现场讲解版](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=zh-CN)　·　[自动放映版](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=zh-CN)　·　[源分镜](examples/story.json)

<details>
<summary>复制改编提示词</summary>

```text
$ppt-step-presentation 给小学生讲雨水花园怎样缓解积水。同一场雨下，并排展示两条街的径流、暂存、下渗和溢流。说明土壤和雨量会影响结果，水量仅作示意。用全部 10 种语言制作图注、字幕与讲稿，交付并离线测试现场讲解与自动放映两份 HTML。
```

</details>

### 飞机为什么能飞起来？

[在线体验](https://r130201704.github.io/ppt-step-presentation/?lang=zh-CN&case=flight#gallery)　·　[现场讲解版](https://r130201704.github.io/ppt-step-presentation/examples/flight.ppt.html?lang=zh-CN)　·　[自动放映版](https://r130201704.github.io/ppt-step-presentation/examples/flight.film.html?lang=zh-CN)　·　[源分镜](examples/flight.json)

<details>
<summary>复制改编提示词</summary>

```text
$ppt-step-presentation 给中学生讲机翼如何产生升力。用翼型侧视图标出来流、迎角和压力方向。用表面压力合力与气流向下偏转解释同一升力。不要重复相加、假设气流同时汇合或暗示迎角越大越好。用全部 10 种语言制作图注、字幕与讲稿，交付并离线测试现场讲解与自动放映两份 HTML。
```

</details>

### 神经网络怎样认出猫？

[在线体验](https://r130201704.github.io/ppt-step-presentation/?lang=zh-CN&case=cat#gallery)　·　[现场讲解版](https://r130201704.github.io/ppt-step-presentation/examples/cat.ppt.html?lang=zh-CN)　·　[自动放映版](https://r130201704.github.io/ppt-step-presentation/examples/cat.film.html?lang=zh-CN)　·　[源分镜](examples/cat.json)

<details>
<summary>复制改编提示词</summary>

```text
$ppt-step-presentation 给初学者讲神经网络怎样认出猫。放大原创猫图的像素，滑动卷积窗口，展示边缘响应怎样组合成分类线索。标明是原理示意，不虚构准确率或指定神经元的含义。用全部 10 种语言制作图注、字幕与讲稿，交付并离线测试现场讲解与自动放映两份 HTML。
```

</details>

### 一杯咖啡的全球旅行

[在线体验](https://r130201704.github.io/ppt-step-presentation/?lang=zh-CN&case=coffee#gallery)　·　[现场讲解版](https://r130201704.github.io/ppt-step-presentation/examples/coffee.ppt.html?lang=zh-CN)　·　[自动放映版](https://r130201704.github.io/ppt-step-presentation/examples/coffee.film.html?lang=zh-CN)　·　[源分镜](examples/coffee.json)

<details>
<summary>复制改编提示词</summary>

```text
$ppt-step-presentation 给咖啡爱好者讲红果怎样变成杯中咖啡。跟拍同一批豆的采收、去果肉、干燥脱壳、烘焙、研磨与冲煮。在地图上用船连接巴西与葡萄牙，注明示例航线，不编造贸易量或实时船位。用全部 10 种语言制作图注、字幕与讲稿，交付并离线测试现场讲解与自动放映两份 HTML。
```

</details>

### 从串行到 AI 并行探索

[在线体验](https://r130201704.github.io/ppt-step-presentation/?lang=zh-CN&case=parallel#gallery)　·　[现场讲解版](https://r130201704.github.io/ppt-step-presentation/examples/parallel.ppt.html?lang=zh-CN)　·　[自动放映版](https://r130201704.github.io/ppt-step-presentation/examples/parallel.film.html?lang=zh-CN)　·　[源分镜](examples/parallel.json)

<details>
<summary>复制改编提示词</summary>

```text
$ppt-step-presentation 给产品与研发团队讲如何并行探索。用虚构团队在同一时间轴对照 A、B、C 串行与并行。产品将场景和需求放进四象限。工程师逐项定路线与一级步骤，AI 并行试做，工程师逐项验证并演示。双方复审四象限后，一次专注一项重构验证。70% 指本轮探索边界，100% 指交付，均为分工比喻，不承诺效率倍数。用全部 10 种语言制作图注、字幕与讲稿，交付并离线测试现场讲解与自动放映两份 HTML。
```

</details>


```sh
python scripts/build.py examples/story.json --out dist --name rain
python scripts/build.py examples/flight.json --out dist --name flight
python scripts/build.py examples/cat.json --out dist --name cat
python scripts/build.py examples/coffee.json --out dist --name coffee
python scripts/build.py examples/parallel.json --out dist --name parallel
```

## 制作自己的动画

**[下载技能包 · v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)**

安装 Python 3.9 或更新版本。下载并解压技能 ZIP 包。先备份已有的同名文件夹，再把解压出的技能文件夹放到 `~/.codex/skills/ppt-step-presentation`，重启 Codex。

```text
请用 $ppt-step-presentation 为小学生制作两页动画，展示手靠近手电筒时，墙上的影子为什么变大。用中文和英语标注光线、手和影子，添加双语字幕和讲稿。交付现场讲解和自动放映两份 HTML，断网测试两份文件及语言切换。
```

## 使用指南

[版本说明 v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.4.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`



[按键操作与多语分镜制作](references/manual.zh-CN.md)
