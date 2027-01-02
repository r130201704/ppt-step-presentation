# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; 現場逐步講。會後隨時看。

[简体中文](README.zh-CN.md) · [English](README.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**把講稿交給 AI，製作兩份可離線開啟的 HTML 檔案。現場由你控制每一步，會後讓聽眾跟著動畫與字幕看完講解。**

**線上體驗**　[現場講解版 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=zh-TW)　·　[自動播放版 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=zh-TW)　·　[下載技能包 ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)

[![同一場雨落在兩條街上，看看雨水花園如何留住部分雨水，減輕排水管的負擔。](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=zh-TW)

*13 秒實錄 · 放映片段 1.65 倍速*　·　[線上體驗](https://r130201704.github.io/ppt-step-presentation/?lang=zh-TW)

## 城市怎麼接住一場雨？

同一場雨落在兩條街上，看看雨水花園如何留住部分雨水，減輕排水管的負擔。

現場講解時，按 ← 和 → 逐步演示，用 Page Up 和 Page Down 翻頁。自動播放版只要按一次播放。使用右上角地球圖示旁的選單切換語言，播放進度會保留。

範例共 3 頁、10 步、82 秒，沒有配音。播放器內建 10 種介面語言。製作多語言作品時，請讓 AI 在分鏡中填好各語言的內容翻譯表。

**下載**　[現場講解版](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.ppt.html)　·　[自動播放版](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.film.html)　·　[原始分鏡](examples/story.json)

## [提示詞工作台 ↗](https://r130201704.github.io/ppt-step-presentation/?lang=zh-TW#studio)

網頁只產生提示詞。下載的是套用所選視覺主題的範例分鏡。請將提示詞貼到已安裝此技能的 Codex，讓 AI 依你的題目重做畫面與譯文，產生兩份 HTML 並離線檢查。

- **[並排比較](https://r130201704.github.io/ppt-step-presentation/?lang=zh-TW&layout=compare&theme=stage#studio)** · [城市怎麼接住一場雨？](examples/story.json)　像比較同一場雨中的兩條街一樣，並排呈現相同的起點，改變一項條件，追蹤差異如何產生及造成的結果。
- **[逐步講解](https://r130201704.github.io/ppt-step-presentation/?lang=zh-TW&layout=explain&theme=paper#studio)** · [神經網路怎麼認出貓？](examples/cat.json)　像從像素到辨識出貓一樣，每一步只呈現一項關鍵變化，說明原因，再把結果帶到下一步。
- **[流程之旅](https://r130201704.github.io/ppt-step-presentation/?lang=zh-TW&layout=journey&theme=blueprint#studio)** · [一杯咖啡的全球旅行](examples/coffee.json)　像跟著一批咖啡豆從產地走到杯中一樣，沿途追蹤同一個對象，標示每一站的動作和變化。

視覺主題　現場投影 `stage`　·　紙本講義 `paper`　·　技術藍圖 `blueprint`

改編時請一併更新講解目標、圖層、字幕、講稿和所有譯文。

```sh
python scripts/build.py examples/cat.json --theme blueprint --out dist --name cat-blueprint
```

## 案例畫廊

用提示詞改編故事，用原始分鏡精確重建簡報。

### 城市怎麼接住一場雨？

[線上體驗](https://r130201704.github.io/ppt-step-presentation/?lang=zh-TW&case=rain#gallery)　·　[現場講解版](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=zh-TW)　·　[自動播放版](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=zh-TW)　·　[原始分鏡](examples/story.json)

<details>
<summary>複製改編提示詞</summary>

```text
$ppt-step-presentation 向小學生解釋雨水花園如何減少積水。並排呈現同一場雨下兩條街的逕流、暫存、入滲和溢流。註明水量僅供示意，說明土壤及雨量會影響結果。以全部 10 種語言製作圖中標示、字幕及講稿，交付現場講解和自動播放兩份 HTML，並離線測試。
```

</details>

### 飛機為什麼能飛起來？

[線上體驗](https://r130201704.github.io/ppt-step-presentation/?lang=zh-TW&case=flight#gallery)　·　[現場講解版](https://r130201704.github.io/ppt-step-presentation/examples/flight.ppt.html?lang=zh-TW)　·　[自動播放版](https://r130201704.github.io/ppt-step-presentation/examples/flight.film.html?lang=zh-TW)　·　[原始分鏡](examples/flight.json)

<details>
<summary>複製改編提示詞</summary>

```text
$ppt-step-presentation 向中學生解釋機翼如何產生升力。在翼型側視圖上標出來流、迎角及壓力方向。用表面壓力合力和氣流向下偏轉解釋同一升力。避免重複計算、假設氣流同時會合或暗示迎角越大越好。以全部 10 種語言製作圖中標示、字幕及講稿，交付現場講解和自動播放兩份 HTML，並離線測試。
```

</details>

### 神經網路怎麼認出貓？

[線上體驗](https://r130201704.github.io/ppt-step-presentation/?lang=zh-TW&case=cat#gallery)　·　[現場講解版](https://r130201704.github.io/ppt-step-presentation/examples/cat.ppt.html?lang=zh-TW)　·　[自動播放版](https://r130201704.github.io/ppt-step-presentation/examples/cat.film.html?lang=zh-TW)　·　[原始分鏡](examples/cat.json)

<details>
<summary>複製改編提示詞</summary>

```text
$ppt-step-presentation 向初學者說明神經網路如何辨識貓。放大原創貓咪圖的像素，移動卷積視窗，將邊緣反應組合成分類線索。註明原理示意，不虛構準確率或指定神經元的固定意義。以全部 10 種語言製作圖中標示、字幕及講稿，交付現場講解和自動播放兩份 HTML，並離線測試。
```

</details>

### 一杯咖啡的全球旅行

[線上體驗](https://r130201704.github.io/ppt-step-presentation/?lang=zh-TW&case=coffee#gallery)　·　[現場講解版](https://r130201704.github.io/ppt-step-presentation/examples/coffee.ppt.html?lang=zh-TW)　·　[自動播放版](https://r130201704.github.io/ppt-step-presentation/examples/coffee.film.html?lang=zh-TW)　·　[原始分鏡](examples/coffee.json)

<details>
<summary>複製改編提示詞</summary>

```text
$ppt-step-presentation 向咖啡愛好者介紹紅果如何變成杯中咖啡。追蹤同一批豆子的採收、去果肉、乾燥脫殼、烘焙、研磨與沖煮。在地圖上畫出巴西到葡萄牙的示意航線，不虛構貿易量或即時船位。以全部 10 種語言製作圖中標示、字幕及講稿，交付現場講解和自動播放兩份 HTML，並離線測試。
```

</details>

### 從串行到 AI 平行探索

[線上體驗](https://r130201704.github.io/ppt-step-presentation/?lang=zh-TW&case=parallel#gallery)　·　[現場講解版](https://r130201704.github.io/ppt-step-presentation/examples/parallel.ppt.html?lang=zh-TW)　·　[自動播放版](https://r130201704.github.io/ppt-step-presentation/examples/parallel.film.html?lang=zh-TW)　·　[原始分鏡](examples/parallel.json)

<details>
<summary>複製改編提示詞</summary>

```text
$ppt-step-presentation 向產品與研發團隊說明如何並行探索。用虛構團隊在同一時間軸比較 A、B、C 依序和並行進行的差異。產品將情境和需求放進四象限。工程師逐項規劃技術路線與主要步驟，AI 並行試做，工程師逐項驗證和展示。雙方重看四象限後，每次專注一項重新設計及驗證。70% 表示本輪探索界線，100% 表示交付，兩者都是分工比喻，不承諾效率倍數。以全部 10 種語言製作圖中標示、字幕及講稿，交付現場講解和自動播放兩份 HTML，並離線測試。
```

</details>


```sh
python scripts/build.py examples/story.json --out dist --name rain
python scripts/build.py examples/flight.json --out dist --name flight
python scripts/build.py examples/cat.json --out dist --name cat
python scripts/build.py examples/coffee.json --out dist --name coffee
python scripts/build.py examples/parallel.json --out dist --name parallel
```

## 製作自己的動畫

**[下載技能包 · v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)**

安裝 Python 3.9 或更新版本。下載技能 ZIP 檔並解壓縮。先備份已有的同名資料夾，再將解壓縮後的技能資料夾放到 `~/.codex/skills/ppt-step-presentation`，然後重新啟動 Codex。

```text
請用 $ppt-step-presentation 為小學生製作兩頁動畫，說明手越靠近手電筒，牆上的影子為什麼越大。用繁體中文和英文標示光線、手和影子，加上雙語字幕及講稿。交付現場講解與自動播放兩份 HTML 檔案，並在離線時測試這兩份檔案和語言切換。
```

## 使用指南

[版本說明 v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.4.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
