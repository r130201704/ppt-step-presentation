# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; Показывайте вживую. Пересматривайте позже.

[简体中文](README.zh-CN.md) · [English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · **Русский**

**ИИ создаёт по вашему тексту два HTML-файла, которые работают без интернета. На выступлении вы сами управляете каждым шагом, а затем можете поделиться анимацией с субтитрами и автовоспроизведением.**

**Попробовать онлайн**　[Ручной показ ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=ru)　·　[Автопоказ ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=ru)　·　[Скачать навык ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)

[![Сравните две улицы под одним ливнем и посмотрите, как дождевой сад задерживает часть воды и снижает нагрузку на водосток.](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=ru)

*Демо 13 с · Автопоказ ускорен в 1,65 раза*　·　[Попробовать онлайн](https://r130201704.github.io/ppt-step-presentation/?lang=ru)

## Как город ловит дождь?

Сравните две улицы под одним ливнем и посмотрите, как дождевой сад задерживает часть воды и снижает нагрузку на водосток.

Клавиши ← и → переключают шаги, а Page Up и Page Down меняют слайды. Для автоматического показа один раз нажмите «Пуск». Выбирайте язык рядом со значком глобуса в правом верхнем углу. Позиция воспроизведения сохранится.

В примере 3 слайда и 10 шагов. Показ длится 82 секунды, без озвучки. Интерфейс поддерживает 10 языков. При создании новой многоязычной презентации попросите ИИ заполнить таблицы переводов в раскадровке.

**Скачать**　[Ручной показ](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.ppt.html)　·　[Автопоказ](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.film.html)　·　[Исходная раскадровка](examples/story.json)



## Создайте свою анимацию

**[Скачать навык · v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)**

Установите Python 3.9 или новее. Скачайте и распакуйте ZIP-архив навыка. Если папка с таким именем уже есть, сначала сделайте резервную копию. Поместите распакованную папку навыка по пути `~/.codex/skills/ppt-step-presentation` и перезапустите Codex.

```text
С помощью $ppt-step-presentation объясни младшим школьникам на двух анимированных слайдах, почему тень руки на стене растёт, когда руку приближают к фонарику. Подпиши лучи света, руку и тень на русском и английском языках. Добавь субтитры и заметки докладчика на обоих языках. Подготовь два HTML-файла для ручного и автоматического показа. Проверь оба файла и переключение языков без доступа к интернету.
```

## Руководство

[Описание версии v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.2.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
