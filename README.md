# 动画 HTML PPT 与自动放映 · Animated HTML Slides & Autoplay

**给 AI 一份材料，得到两份可离线播放的 HTML。** 一份用于现场讲解，自己决定何时揭开下一步。另一份适合发给听众，点击播放后，画面和字幕会按同一份分镜连续推进。

**v1.1.0** · 简体中文 · English · 繁體中文 · 日本語 · 한국어 · Español · Français · Deutsch · Português (Brasil) · Русский

**Try it offline.** Download either example below and open it in your browser. Use the globe menu at the top right to change languages, even in full screen. Both examples include translated controls, slide titles, captions, speaker notes, character dialogue, diagram labels and image descriptions. The shared timeline keeps your place. No narration is included.

![同一场雨下，两条街道如何排水。左边是硬化路面，右边有雨水花园。](examples/preview.png)

**试看片段**　《一座城市怎样接住一场雨？》 · 3 页 · 10 步 · 82 秒 · 10 种语言的字幕和讲稿，无配音

[下载现场讲解版](examples/rain.ppt.html)　·　[下载动画放映版](examples/rain.film.html)　·　[查看可编辑分镜](examples/story.json)

GitHub 文件页会展示源码。使用文件页的 **Download raw file** 下载，或下载整个仓库的 ZIP，解压后双击示例 HTML。两个文件可独立拷走。

## 切换语言 · Language

点击画面右上角的地球图标旁的语言菜单，两份示例都可以随时切换语言。首次打开会参考浏览器偏好。有本地存储权限时，浏览器会记住你为同名演示选择的语言。用 `?lang=en#film-2-1` 可以直接进入英文放映版第 2 页第 1 步。拖动时间轴、全屏或切换模式都保留语言选择。

### Make your own slides

Install Python 3.9+ and copy the extracted `ppt-step-presentation` folder into `~/.codex/skills/`. Back up any existing copy first. Restart Codex and try this prompt.

> Use $ppt-step-presentation to make a two-slide explanation of shadows for primary school students. Include complete English and Japanese translations, from the labels in the drawings to the speaker notes. Build both HTML files and test offline language switching.

## 让 AI 制作一套新演示

1. 安装 Python 3.9 或更新版本。构建器只用标准库。观看者只需较新的桌面浏览器，推荐 Chrome 或 Edge。
2. 下载并解压仓库，将含有 `SKILL.md` 的目录命名为 `ppt-step-presentation`，放进本机的技能目录。Codex 可使用 `~/.codex/skills/ppt-step-presentation/`，Windows 下对应 `%USERPROFILE%\.codex\skills\ppt-step-presentation\`。如果已有同名目录，先备份。重启 Codex 并新建会话。
3. 给能访问本地文件和运行 Python 的 AI 发送一段话，例如下方的请求。也可以在其他编程智能体里直接指定本仓库的 [SKILL.md](SKILL.md)。

> 请用 $ppt-step-presentation 给第一次接触光学的小学生讲清楚影子怎样形成。先演示光线在哪里被挡住，再让手向手电筒移动，观察墙上影子的大小。用两页原创动画，提供中文、英语和日语三种语言。请翻译标题、图中文字、字幕和讲稿。交付可以现场逐步讲的 HTML PPT 和可以自动播放的 HTML，并断网测试。

AI 负责理解材料、设计场景、画图和安排动作。构建器依据分镜打包文件。需要保留原稿时，请指定原稿和目标版本。演示默认有字幕，提供分步录制的 PCM WAV 后可同步旁白。工具本身没有内置语音合成，输出格式为 HTML，不导出原生 PPTX 或 MP4。

## 现场怎样操作

| 想做的事 | 操作 |
|---|---|
| 控制每一个动作 | 左右方向键前后各走一步。页末继续前进会翻页，页首后退会回到上一页的最后一步 |
| 跳过一页余下的讲解 | 选「下一页」或按 Page Down，上一页用 Page Up。Home 和 End 跳至首页和末页 |
| 在一页内演示完整过程 | 选「页内连播」，到本页末步会停下。按「重置本页」可以再讲一次 |
| 切换到放映 | 点「切换到动画」后播放。空格暂停或继续，拖动进度条回看。切到 PPT 时留在同一步 |
| 现场展示或复习 | F 切换全屏，点「讲稿」查看本步备注，手机竖屏可放大画面。打印时按步骤排版 |

放映版打开时显示首帧，需要点击一次播放。切到后台会暂停。开启系统的减少动态效果后，画面直接展示各步终态，时间轴仍然可用。

## 制作多语分镜 · Localizing a story

分镜里的 `locale` 表示原文语言。先完成原稿，再运行以下命令提取需要翻译的文字。把各语言的译文填入 `translations` 后构建。原文有改动时，构建器会检查漏译、多余条目和空白译文。

```sh
python -X utf8 scripts/build.py examples/story.json --strings
```

[分镜规范与双语示例](references/storyboard.md#最小双语分镜)说明了具体格式。构建器不会调用外部翻译服务。只有界面语言内置于播放器，作品本身的译文由 AI 或作者写入分镜。对没有译文的旧稿，切换界面时仍显示原文，并标出原文语言。图片上的固有文字和已有录音会保留。

The player has ten built-in interface languages. For translated content, set the source `locale`, use `--strings` to extract the text, and have your AI or editor fill in one complete dictionary per target locale under `translations`. The builder validates the dictionaries and embeds them without network calls. Existing single-language stories still work. Images with baked-in text and recorded audio remain unchanged.

## 用命令行重建示例

在解压后的仓库根目录运行下列命令。

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

生成 `dist/rain.ppt.html` 和 `dist/rain.film.html`。要换主题，可让 AI 根据 [分镜说明](references/storyboard.md) 新建一份 JSON，再用同一命令构建。图片和可选的 WAV 都会嵌入文件。发布前请检查素材授权、隐私、讲稿及文件大小。

## 验收和回退

同名文件默认受保护。建议每次生成到新目录，验收通过后再替换。确需覆盖时加 `--force`，写入异常会尝试还原旧文件。两个文件分别替换，断电时仍需从备份恢复整对作品。

维护者可按 [检查和回退标准](references/release-checks.md) 执行单元测试、浏览器检查和独立试用。若新版本有缺页、错位、同步异常或隐私问题，先暂停分发，恢复上一份通过验收的版本，再修复复测。
