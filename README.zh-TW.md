# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; 現場逐步講。會後隨時看。

[简体中文](README.zh-CN.md) · [English](README.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**把講稿交給 AI，製作兩份可離線開啟的 HTML 檔案。現場由你控制每一步，會後讓聽眾跟著動畫與字幕看完講解。**

**線上體驗**　[現場講解版 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=zh-TW)　·　[自動播放版 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=zh-TW)　·　[下載技能包 ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)

[![同一場雨落在兩條街上，看看雨水花園如何留住部分雨水，減輕排水管的負擔。](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=zh-TW)

*13 秒實錄 · 放映片段 1.65 倍速*　·　[線上體驗](https://r130201704.github.io/ppt-step-presentation/?lang=zh-TW)

## 城市怎麼接住一場雨？

同一場雨落在兩條街上，看看雨水花園如何留住部分雨水，減輕排水管的負擔。

現場講解時，按 ← 和 → 逐步演示，用 Page Up 和 Page Down 翻頁。自動播放版只要按一次播放。使用右上角地球圖示旁的選單切換語言，播放進度會保留。

範例共 3 頁、10 步、82 秒，沒有配音。播放器內建 10 種介面語言。製作多語言作品時，請讓 AI 在分鏡中填好各語言的內容翻譯表。

**下載**　[現場講解版](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.ppt.html)　·　[自動播放版](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.film.html)　·　[原始分鏡](examples/story.json)



## 製作自己的動畫

**[下載技能包 · v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)**

安裝 Python 3.9 或更新版本。下載技能 ZIP 檔並解壓縮。先備份已有的同名資料夾，再將解壓縮後的技能資料夾放到 `~/.codex/skills/ppt-step-presentation`，然後重新啟動 Codex。

```text
請用 $ppt-step-presentation 為小學生製作兩頁動畫，說明手越靠近手電筒，牆上的影子為什麼越大。用繁體中文和英文標示光線、手和影子，加上雙語字幕及講稿。交付現場講解與自動播放兩份 HTML 檔案，並在離線時測試這兩份檔案和語言切換。
```

## 使用指南

[版本說明 v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.2.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
