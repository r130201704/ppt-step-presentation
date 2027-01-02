# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; 现场逐步讲。会后随时看。

**简体中文** · [English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**把讲稿交给 AI，生成两份可离线打开的 HTML。一份由你控制每一步，另一份让听众跟着动画和字幕看完讲解。**

**在线体验**　[现场讲解版 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=zh-CN)　·　[自动放映版 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=zh-CN)　·　[下载技能包 ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)

[![同一场雨落在两条街上，看看雨水花园怎样留住部分雨水，减轻排水管的负担。](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=zh-CN)

*13 秒实录 · 放映片段 1.65 倍速*　·　[在线体验](https://r130201704.github.io/ppt-step-presentation/?lang=zh-CN)

## 一座城市怎样接住一场雨？

同一场雨落在两条街上，看看雨水花园怎样留住部分雨水，减轻排水管的负担。

现场讲解时，按 ← 和 → 逐步演示，用 Page Up 和 Page Down 翻页。自动放映时，点击一次播放。用右上角地球图标旁的菜单切换语言，播放进度保持不变。

示例共 3 页、10 步、82 秒，无配音。播放器内置 10 种界面语言。制作多语言作品时，请让 AI 在分镜里填好各语言的正文译表。

**下载**　[现场讲解版](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.ppt.html)　·　[自动放映版](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.film.html)　·　[源分镜](examples/story.json)



## 制作自己的动画

**[下载技能包 · v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)**

安装 Python 3.9 或更新版本。下载并解压技能 ZIP 包。先备份已有的同名文件夹，再把解压出的技能文件夹放到 `~/.codex/skills/ppt-step-presentation`，重启 Codex。

```text
请用 $ppt-step-presentation 为小学生制作两页动画，展示手靠近手电筒时，墙上的影子为什么变大。用中文和英语标注光线、手和影子，添加双语字幕和讲稿。交付现场讲解和自动放映两份 HTML，断网测试两份文件及语言切换。
```

## 使用指南

[版本说明 v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.2.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`



[按键操作与多语分镜制作](references/manual.zh-CN.md)
