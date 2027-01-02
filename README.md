# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; Present it live. Watch it later.

[简体中文](README.zh-CN.md) · **English** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**Turn your script into two offline HTML files with AI. Lead the room one step at a time, then share a version that plays through with animation and captions.**

**Try online**　[Live slides ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=en)　·　[Autoplay ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=en)　·　[Download skill ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)

[![Follow the same downpour on two streets and see how a rain garden holds some water back, easing the load on the drain.](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=en)

*13 s preview · Autoplay footage at 1.65×*　·　[Try online](https://r130201704.github.io/ppt-step-presentation/?lang=en)

## How does a city catch the rain?

Follow the same downpour on two streets and see how a rain garden holds some water back, easing the load on the drain.

Use ← and → for individual steps and Page Up and Page Down to change slides. For autoplay, press Play once. Choose a language next to the globe at the top right without losing your place.

The demo has 3 slides and 10 steps. It runs for 82 seconds without narration. The player has 10 interface languages. For a new multilingual story, ask your AI to fill in the translation tables in the storyboard.

**Download**　[Live slides](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.ppt.html)　·　[Autoplay](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.film.html)　·　[Source storyboard](examples/story.json)

## [Prompt studio ↗](https://r130201704.github.io/ppt-step-presentation/?lang=en#studio)

This page generates a prompt only. The download is the sample storyboard with the selected theme. Paste the prompt into Codex with the skill installed. Ask the AI to redraw the scenes, rewrite the translations, build both HTML files and test them offline.

- **[Side by side](https://r130201704.github.io/ppt-step-presentation/?lang=en&layout=compare&theme=stage#studio)** · [How does a city catch the rain?](examples/story.json)　As in a comparison of two streets in the same storm, start both sides under identical conditions, change one factor and trace how the outcomes diverge.
- **[Step by step](https://r130201704.github.io/ppt-step-presentation/?lang=en&layout=explain&theme=paper#studio)** · [How does a neural network recognize a cat?](examples/cat.json)　As in tracing how pixels lead to recognizing a cat, show one key change at a time, explain why it happens and carry its result into the next step.
- **[Follow a journey](https://r130201704.github.io/ppt-step-presentation/?lang=en&layout=journey&theme=blueprint#studio)** · [A cup of coffee travels the world](examples/coffee.json)　Follow one subject from start to finish, like a batch of coffee beans from farm to cup. Show what happens at each stop and how the subject changes.

Visual theme　Live projection `stage`　·　Print handout `paper`　·　Technical blueprint `blueprint`

When adapting the story, update the goal, layers, captions, notes and all translations together.

```sh
python scripts/build.py examples/cat.json --theme blueprint --out dist --name cat-blueprint
```

## Example gallery

Use the prompt to adapt a story or the original storyboard to rebuild it exactly.

### How does a city catch the rain?

[Try online](https://r130201704.github.io/ppt-step-presentation/?lang=en&case=rain#gallery)　·　[Live slides](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=en)　·　[Autoplay](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=en)　·　[Source storyboard](examples/story.json)

<details>
<summary>Copy remix prompt</summary>

```text
$ppt-step-presentation Show children how a rain garden can reduce puddles. Animate runoff, storage, infiltration and overflow on two streets side by side in the same storm. Illustrate amounts only. Explain how soil and rainfall affect the outcome. Translate labels, captions and notes into all 10 supported languages. Deliver and test two offline HTML files for live slides and autoplay.
```

</details>

### Why can airplanes fly?

[Try online](https://r130201704.github.io/ppt-step-presentation/?lang=en&case=flight#gallery)　·　[Live slides](https://r130201704.github.io/ppt-step-presentation/examples/flight.ppt.html?lang=en)　·　[Autoplay](https://r130201704.github.io/ppt-step-presentation/examples/flight.film.html?lang=en)　·　[Source storyboard](examples/flight.json)

<details>
<summary>Copy remix prompt</summary>

```text
$ppt-step-presentation Explain wing lift to teens. Mark airflow, angle of attack and pressure forces on an airfoil profile. Use pressure forces and downward airflow to explain the same lift. Avoid double counting, equal transit times or implying that more angle always helps. Translate labels, captions and notes into all 10 supported languages. Deliver and test two offline HTML files for live slides and autoplay.
```

</details>

### How does a neural network recognize a cat?

[Try online](https://r130201704.github.io/ppt-step-presentation/?lang=en&case=cat#gallery)　·　[Live slides](https://r130201704.github.io/ppt-step-presentation/examples/cat.ppt.html?lang=en)　·　[Autoplay](https://r130201704.github.io/ppt-step-presentation/examples/cat.film.html?lang=en)　·　[Source storyboard](examples/cat.json)

<details>
<summary>Copy remix prompt</summary>

```text
$ppt-step-presentation Show beginners how a neural network can recognize a cat. Zoom into an original cat drawing, slide a convolution window over pixels and combine edge responses into clues for classification. Label the model as illustrative. Avoid invented accuracy or fixed meanings for neurons. Translate labels, captions and notes into all 10 supported languages. Deliver and test two offline HTML files for live slides and autoplay.
```

</details>

### A cup of coffee travels the world

[Try online](https://r130201704.github.io/ppt-step-presentation/?lang=en&case=coffee#gallery)　·　[Live slides](https://r130201704.github.io/ppt-step-presentation/examples/coffee.ppt.html?lang=en)　·　[Autoplay](https://r130201704.github.io/ppt-step-presentation/examples/coffee.film.html?lang=en)　·　[Source storyboard](examples/coffee.json)

<details>
<summary>Copy remix prompt</summary>

```text
$ppt-step-presentation Show coffee lovers how cherries become a drink. Follow one batch through picking, pulping, drying, hulling, roasting, grinding and brewing. Sail from Brazil to Portugal on an illustrative map. Avoid invented trade figures or live tracking. Translate labels, captions and notes into all 10 supported languages. Deliver and test two offline HTML files for live slides and autoplay.
```

</details>

### From a queue to parallel AI trials

[Try online](https://r130201704.github.io/ppt-step-presentation/?lang=en&case=parallel#gallery)　·　[Live slides](https://r130201704.github.io/ppt-step-presentation/examples/parallel.ppt.html?lang=en)　·　[Autoplay](https://r130201704.github.io/ppt-step-presentation/examples/parallel.film.html?lang=en)　·　[Source storyboard](examples/parallel.json)

<details>
<summary>Copy remix prompt</summary>

```text
$ppt-step-presentation Show a fictional product team how to explore in parallel. Compare serial and parallel work on A, B and C on one timeline. Product maps needs and scenarios to four quadrants. Engineers choose routes and core steps, AI prototypes in parallel, then engineers test and demo each result. Revisit priorities together before redesigning and verifying one item at a time. Use 70% for the exploration limit and 100% for delivery as metaphors. Avoid speed claims. Translate labels, captions and notes into all 10 supported languages. Deliver and test two offline HTML files for live slides and autoplay.
```

</details>


```sh
python scripts/build.py examples/story.json --out dist --name rain
python scripts/build.py examples/flight.json --out dist --name flight
python scripts/build.py examples/cat.json --out dist --name cat
python scripts/build.py examples/coffee.json --out dist --name coffee
python scripts/build.py examples/parallel.json --out dist --name parallel
```

## Make your own animation

**[Download skill · v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)**

Install Python 3.9 or later. Download and unzip the skill package. Back up any existing copy, place the extracted skill folder at `~/.codex/skills/ppt-step-presentation` and restart Codex.

```text
Use $ppt-step-presentation to make two animated slides for children. Show why a hand casts a larger shadow on the wall as it moves closer to a flashlight. Label the rays, hand and shadow in English and Chinese. Include captions and speaker notes in both languages. Deliver one HTML file for live slides and one for autoplay. Test both files and language switching offline.
```

## User guide

[Release notes v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.4.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
