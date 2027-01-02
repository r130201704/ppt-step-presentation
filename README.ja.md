# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; 会場では一歩ずつ。あとでいつでも再生。

[简体中文](README.zh-CN.md) · [English](README.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**原稿をもとに、AI がオフラインで使える HTML ファイルを 2 つ作ります。発表用は自分のペースで進め、配布用はアニメーションと字幕で最後まで再生できます。**

**オンラインで試す**　[発表用 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=ja)　·　[自動再生 ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=ja)　·　[スキルをダウンロード ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)

[![同じ雨が降る二つの通りを比べ、雨庭が雨水の一部をたくわえて排水管の負担を減らす仕組みを見てみましょう。](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=ja)

*13秒の実演 · 自動再生部分は1.65倍速*　·　[オンラインで試す](https://r130201704.github.io/ppt-step-presentation/?lang=ja)

## まちはどうやって雨を受け止めるの？

同じ雨が降る二つの通りを比べ、雨庭が雨水の一部をたくわえて排水管の負担を減らす仕組みを見てみましょう。

発表時は ← と → で 1 ステップずつ進んだり戻ったりできます。Page Up と Page Down でスライドを切り替えます。自動再生版では再生ボタンを 1 回押します。右上の地球アイコンの横で言語を変えても再生位置は変わりません。

サンプルはスライド 3 枚、全 10 ステップ、82 秒で、音声解説はありません。操作画面は 10 言語に対応しています。多言語の作品を作るときは、各言語の翻訳表を絵コンテに追加するよう AI に依頼してください。

**ダウンロード**　[発表用](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.ppt.html)　·　[自動再生](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.film.html)　·　[元の絵コンテ](examples/story.json)



## 自分のアニメーションを作る

**[スキルをダウンロード · v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)**

Python 3.9 以降をインストールし、スキルの ZIP をダウンロードして展開します。既存の同名フォルダーをバックアップしてから、展開したスキルのフォルダーを `~/.codex/skills/ppt-step-presentation` に配置し、Codex を再起動してください。

```text
$ppt-step-presentation を使って、手を懐中電灯に近づけると壁の影が大きくなる理由を小学生向けに説明するアニメーションスライドを 2 枚作ってください。光線、手、影のラベルと字幕、発表原稿は日本語と英語で用意してください。発表用と自動再生用の HTML を 1 つずつ作り、両方の動作と言語切り替えをオフラインで確認してください。
```

## 使い方

[リリースノート v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.2.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
