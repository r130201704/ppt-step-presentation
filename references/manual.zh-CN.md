# 现场怎样操作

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

[分镜规范与双语示例](storyboard.md#最小双语分镜)说明了具体格式。构建器不会调用外部翻译服务。只有界面语言内置于播放器，作品本身的译文由 AI 或作者写入分镜。对没有译文的旧稿，切换界面时仍显示原文，并标出原文语言。图片上的固有文字和已有录音会保留。

The player has ten built-in interface languages. For translated content, set the source `locale`, use `--strings` to extract the text, and have your AI or editor fill in one complete dictionary per target locale under `translations`. The builder validates the dictionaries and embeds them without network calls. Existing single-language stories still work. Images with baked-in text and recorded audio remain unchanged.

## 用命令行重建示例

在解压后的仓库根目录运行下列命令。

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

生成 `dist/rain.ppt.html` 和 `dist/rain.film.html`。要换主题，可让 AI 根据 [分镜说明](storyboard.md) 新建一份 JSON，再用同一命令构建。图片和可选的 WAV 都会嵌入文件。发布前请检查素材授权、隐私、讲稿及文件大小。

## 验收和回退

同名文件默认受保护。建议每次生成到新目录，验收通过后再替换。确需覆盖时加 `--force`，写入异常会尝试还原旧文件。两个文件分别替换，断电时仍需从备份恢复整对作品。

维护者可按 [检查和回退标准](release-checks.md) 执行单元测试、浏览器检查和独立试用。若新版本有缺页、错位、同步异常或隐私问题，先暂停分发，恢复上一份通过验收的版本，再修复复测。
