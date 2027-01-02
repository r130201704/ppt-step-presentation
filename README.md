# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; Present it live. Watch it later.

[简体中文](README.zh-CN.md) · **English** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**Turn your script into two offline HTML files with AI. Lead the room one step at a time, then share a version that plays through with animation and captions.**

**Try online**　[Live slides ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=en)　·　[Autoplay ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=en)　·　[Download skill ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)

[![Follow the same downpour on two streets and see how a rain garden holds some water back, easing the load on the drain.](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=en)

*13 s preview · Autoplay footage at 1.65×*　·　[Try online](https://r130201704.github.io/ppt-step-presentation/?lang=en)

## How does a city catch the rain?

Follow the same downpour on two streets and see how a rain garden holds some water back, easing the load on the drain.

Use ← and → for individual steps and Page Up and Page Down to change slides. For autoplay, press Play once. Choose a language next to the globe at the top right without losing your place.

The demo has 3 slides and 10 steps. It runs for 82 seconds without narration. The player has 10 interface languages. For a new multilingual story, ask your AI to fill in the translation tables in the storyboard.

**Download**　[Live slides](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.ppt.html)　·　[Autoplay](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.film.html)　·　[Source storyboard](examples/story.json)



## Make your own animation

**[Download skill · v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)**

Install Python 3.9 or later. Download and unzip the skill package. Back up any existing copy, place the extracted skill folder at `~/.codex/skills/ppt-step-presentation` and restart Codex.

```text
Use $ppt-step-presentation to make two animated slides for children. Show why a hand casts a larger shadow on the wall as it moves closer to a flashlight. Label the rays, hand and shadow in English and Chinese. Include captions and speaker notes in both languages. Deliver one HTML file for live slides and one for autoplay. Test both files and language switching offline.
```

## User guide

[Release notes v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.2.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
