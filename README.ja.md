# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; 会場では一歩ずつ。あとでいつでも再生。

[简体中文](README.zh-CN.md) · [English](README.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**原稿をもとに、AI がオフラインで使える HTML ファイルを 2 つ作ります。発表用は自分のペースで進め、配布用はアニメーションと字幕で最後まで再生できます。**

**オンラインで試す**　[発表用 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=ja)　·　[自動再生 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=ja)　·　[スキルをダウンロード ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)

[![同じ雨が降る二つの通りを比べ、雨庭が雨水の一部をたくわえて排水管の負担を減らす仕組みを見てみましょう。](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=ja)

*13秒の実演 · 自動再生部分は1.65倍速*　·　[オンラインで試す](https://r130201704.github.io/ppt-step-presentation/?lang=ja)

## まちはどうやって雨を受け止めるの？

同じ雨が降る二つの通りを比べ、雨庭が雨水の一部をたくわえて排水管の負担を減らす仕組みを見てみましょう。

発表時は ← と → で 1 ステップずつ進んだり戻ったりできます。Page Up と Page Down でスライドを切り替えます。自動再生版では再生ボタンを 1 回押します。右上の地球アイコンの横で言語を変えても再生位置は変わりません。

サンプルはスライド 3 枚、全 10 ステップ、82 秒で、音声解説はありません。操作画面は 10 言語に対応しています。多言語の作品を作るときは、各言語の翻訳表を絵コンテに追加するよう AI に依頼してください。

**ダウンロード**　[発表用](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.ppt.html)　·　[自動再生](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.film.html)　·　[元の絵コンテ](examples/story.json)

## [プロンプト作成室 ↗](https://r130201704.github.io/ppt-step-presentation/?lang=ja#studio)

このページで作るのはプロンプトだけです。ダウンロードできるのは選んだテーマを適用した見本の絵コンテです。スキルを導入した Codex にプロンプトを貼り付け、AI に場面と翻訳を作り直し、HTML を 2 つ作成してオフラインで確認するよう依頼してください。

- **[左右で比較](https://r130201704.github.io/ppt-step-presentation/?lang=ja&layout=compare&theme=stage#studio)** · [まちはどうやって雨を受け止めるの？](examples/story.json)　同じ雨が降る二つの通りを比べるように、左右を同じ状態から始め、条件を一つ変えて結果に差が生まれる過程を示してください。
- **[順を追って解説](https://r130201704.github.io/ppt-step-presentation/?lang=ja&layout=explain&theme=paper#studio)** · [ニューラルネットはどうやって猫を見分ける？](examples/cat.json)　画素から猫を見分けるまでのように、一度に一つの変化とその理由を示し、結果を次の段階につなげてください。
- **[過程をたどる](https://r130201704.github.io/ppt-step-presentation/?lang=ja&layout=journey&theme=blueprint#studio)** · [一杯のコーヒーの世界旅行](examples/coffee.json)　一つのロットの豆が農園から一杯のコーヒーになるまでのように、同じ対象を追って各地点での作業と変化を示してください。

表示テーマ　会場投影 `stage`　·　配布資料 `paper`　·　技術図面 `blueprint`

作り替えるときは、説明の目的、レイヤー、字幕、発表原稿、すべての訳文を一緒に更新してください。

```sh
python scripts/build.py examples/cat.json --theme blueprint --out dist --name cat-blueprint
```

## 作例ギャラリー

アレンジにはプロンプトを、正確な再現には元の絵コンテを使います。

### まちはどうやって雨を受け止めるの？

[オンラインで試す](https://r130201704.github.io/ppt-step-presentation/?lang=ja&case=rain#gallery)　·　[発表用](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=ja)　·　[自動再生](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=ja)　·　[元の絵コンテ](examples/story.json)

<details>
<summary>改作用のプロンプトをコピー</summary>

```text
$ppt-step-presentation 小学生に雨庭が水たまりを減らす仕組みを説明してください。同じ雨の下の二つの通りを並べ、流出、貯留、浸透、あふれる水を動かします。水量は例と明示し、土や雨量による違いを伝えます。図の文字、字幕、発表原稿を対応する全 10 言語で用意し、発表用と自動再生用の HTML をオフラインで確認して納品してください。
```

</details>

### 飛行機はなぜ飛べる？

[オンラインで試す](https://r130201704.github.io/ppt-step-presentation/?lang=ja&case=flight#gallery)　·　[発表用](https://r130201704.github.io/ppt-step-presentation/examples/flight.ppt.html?lang=ja)　·　[自動再生](https://r130201704.github.io/ppt-step-presentation/examples/flight.film.html?lang=ja)　·　[元の絵コンテ](examples/flight.json)

<details>
<summary>改作用のプロンプトをコピー</summary>

```text
$ppt-step-presentation 中学生に翼の揚力を説明してください。翼の断面に気流、迎角、圧力の向きを描き、圧力の合力と下向きに曲がる気流から同じ揚力を説明します。二重計算、等時間通過、迎角が大きいほどよいという誤解を避けます。図の文字、字幕、発表原稿を対応する全 10 言語で用意し、発表用と自動再生用の HTML をオフラインで確認して納品してください。
```

</details>

### ニューラルネットはどうやって猫を見分ける？

[オンラインで試す](https://r130201704.github.io/ppt-step-presentation/?lang=ja&case=cat#gallery)　·　[発表用](https://r130201704.github.io/ppt-step-presentation/examples/cat.ppt.html?lang=ja)　·　[自動再生](https://r130201704.github.io/ppt-step-presentation/examples/cat.film.html?lang=ja)　·　[元の絵コンテ](examples/cat.json)

<details>
<summary>改作用のプロンプトをコピー</summary>

```text
$ppt-step-presentation 初心者にニューラルネットが猫を見分ける仕組みを説明してください。自作の猫の絵を拡大し、画素上で畳み込み窓を動かし、輪郭の反応を分類の手掛かりにまとめます。模式図と明示し、精度や個々のニューロンの役割を決めつけません。図の文字、字幕、発表原稿を対応する全 10 言語で用意し、発表用と自動再生用の HTML をオフラインで確認して納品してください。
```

</details>

### 一杯のコーヒーの世界旅行

[オンラインで試す](https://r130201704.github.io/ppt-step-presentation/?lang=ja&case=coffee#gallery)　·　[発表用](https://r130201704.github.io/ppt-step-presentation/examples/coffee.ppt.html?lang=ja)　·　[自動再生](https://r130201704.github.io/ppt-step-presentation/examples/coffee.film.html?lang=ja)　·　[元の絵コンテ](examples/coffee.json)

<details>
<summary>改作用のプロンプトをコピー</summary>

```text
$ppt-step-presentation コーヒー好きに赤い実から一杯になる過程を見せてください。同じ豆の収穫、果肉除去、乾燥、脱穀、焙煎、粉砕、抽出を追います。地図でブラジルからポルトガルへ船を動かし、航路は例と明示します。貿易量や実際の位置の捏造は避けます。図の文字、字幕、発表原稿を対応する全 10 言語で用意し、発表用と自動再生用の HTML をオフラインで確認して納品してください。
```

</details>

### 順番待ちからAIの並行試作へ

[オンラインで試す](https://r130201704.github.io/ppt-step-presentation/?lang=ja&case=parallel#gallery)　·　[発表用](https://r130201704.github.io/ppt-step-presentation/examples/parallel.ppt.html?lang=ja)　·　[自動再生](https://r130201704.github.io/ppt-step-presentation/examples/parallel.film.html?lang=ja)　·　[元の絵コンテ](examples/parallel.json)

<details>
<summary>改作用のプロンプトをコピー</summary>

```text
$ppt-step-presentation 製品開発チーム向けに架空の案件 A、B、C の逐次作業と並行探索を同じ時間軸で比較してください。企画担当が場面と要望を四象限に配置し、技術者が方針と主要手順を決め、AI が並行で試作し、技術者が一件ずつ検証して実演します。共同で優先度を見直し、一件ずつ再設計と検証に集中します。70% は探索の限界、100% は納品を示す役割分担の比喩で、効率の倍率は示しません。図の文字、字幕、発表原稿を対応する全 10 言語で用意し、発表用と自動再生用の HTML をオフラインで確認して納品してください。
```

</details>


```sh
python scripts/build.py examples/story.json --out dist --name rain
python scripts/build.py examples/flight.json --out dist --name flight
python scripts/build.py examples/cat.json --out dist --name cat
python scripts/build.py examples/coffee.json --out dist --name coffee
python scripts/build.py examples/parallel.json --out dist --name parallel
```

## 自分のアニメーションを作る

**[スキルをダウンロード · v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)**

Python 3.9 以降をインストールし、スキルの ZIP をダウンロードして展開します。既存の同名フォルダーをバックアップしてから、展開したスキルのフォルダーを `~/.codex/skills/ppt-step-presentation` に配置し、Codex を再起動してください。

```text
$ppt-step-presentation を使って、手を懐中電灯に近づけると壁の影が大きくなる理由を小学生向けに説明するアニメーションスライドを 2 枚作ってください。光線、手、影のラベルと字幕、発表原稿は日本語と英語で用意してください。発表用と自動再生用の HTML を 1 つずつ作り、両方の動作と言語切り替えをオフラインで確認してください。
```

## 使い方

[リリースノート v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.4.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
