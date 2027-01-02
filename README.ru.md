# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; Показывайте вживую. Пересматривайте позже.

[简体中文](README.zh-CN.md) · [English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · **Русский**

**ИИ создаёт по вашему тексту два HTML-файла, которые работают без интернета. На выступлении вы сами управляете каждым шагом, а затем можете поделиться анимацией с субтитрами и автовоспроизведением.**

**Попробовать онлайн**　[Ручной показ ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=ru)　·　[Автопоказ ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=ru)　·　[Скачать навык ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)

[![Сравните две улицы под одним ливнем и посмотрите, как дождевой сад задерживает часть воды и снижает нагрузку на водосток.](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=ru)

*Демо 13 с · Автопоказ ускорен в 1,65 раза*　·　[Попробовать онлайн](https://r130201704.github.io/ppt-step-presentation/?lang=ru)

## Как город ловит дождь?

Сравните две улицы под одним ливнем и посмотрите, как дождевой сад задерживает часть воды и снижает нагрузку на водосток.

Клавиши ← и → переключают шаги, а Page Up и Page Down меняют слайды. Для автоматического показа один раз нажмите «Пуск». Выбирайте язык рядом со значком глобуса в правом верхнем углу. Позиция воспроизведения сохранится.

В примере 3 слайда и 10 шагов. Показ длится 82 секунды, без озвучки. Интерфейс поддерживает 10 языков. При создании новой многоязычной презентации попросите ИИ заполнить таблицы переводов в раскадровке.

**Скачать**　[Ручной показ](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.ppt.html)　·　[Автопоказ](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.film.html)　·　[Исходная раскадровка](examples/story.json)

## [Мастерская промптов ↗](https://r130201704.github.io/ppt-step-presentation/?lang=ru#studio)

Здесь создаётся только промпт. Файл для скачивания содержит раскадровку примера с выбранным оформлением. Вставьте промпт в Codex с установленным навыком. Попросите ИИ заново создать сцены и переводы, собрать два HTML-файла и проверить их без интернета.

- **[Сравнение](https://r130201704.github.io/ppt-step-presentation/?lang=ru&layout=compare&theme=stage#studio)** · [Как город ловит дождь?](examples/story.json)　Как в сравнении двух улиц под одним ливнем, покажи рядом две ситуации с одинаковыми начальными условиями. Измени один фактор и проследи, как расходятся результаты.
- **[Шаг за шагом](https://r130201704.github.io/ppt-step-presentation/?lang=ru&layout=explain&theme=paper#studio)** · [Как нейросеть узнаёт кошку?](examples/cat.json)　Как при распознавании кошки по пикселям, показывай одно изменение за шаг, объясняй его причину и используй результат на следующем шаге.
- **[Маршрут](https://r130201704.github.io/ppt-step-presentation/?lang=ru&layout=journey&theme=blueprint#studio)** · [Кругосветное путешествие чашки кофе](examples/coffee.json)　Проследи путь одного объекта от начала до конца, как путь партии кофе от плантации до чашки. Отметь действия и изменения на каждой остановке.

Оформление　Для проектора `stage`　·　Для печати `paper`　·　Технический чертёж `blueprint`

При адаптации обновите цель, слои, субтитры, заметки докладчика и все переводы.

```sh
python scripts/build.py examples/cat.json --theme blueprint --out dist --name cat-blueprint
```

## Галерея примеров

Адаптируйте сюжет с помощью промпта или в точности повторите показ по исходной раскадровке.

### Как город ловит дождь?

[Попробовать онлайн](https://r130201704.github.io/ppt-step-presentation/?lang=ru&case=rain#gallery)　·　[Ручной показ](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=ru)　·　[Автопоказ](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=ru)　·　[Исходная раскадровка](examples/story.json)

<details>
<summary>Скопировать промпт для адаптации</summary>

```text
$ppt-step-presentation Объясни детям, как дождевой сад уменьшает лужи. Сравни две улицы под одним ливнем. Покажи сток, накопление, впитывание и перелив воды. Укажи, что объёмы условны и зависят от почвы и осадков. Переведи подписи, субтитры и заметки на все 10 языков. Подготовь два HTML-файла для ручного и автоматического показа и проверь их без интернета.
```

</details>

### Почему самолёты летают?

[Попробовать онлайн](https://r130201704.github.io/ppt-step-presentation/?lang=ru&case=flight#gallery)　·　[Ручной показ](https://r130201704.github.io/ppt-step-presentation/examples/flight.ppt.html?lang=ru)　·　[Автопоказ](https://r130201704.github.io/ppt-step-presentation/examples/flight.film.html?lang=ru)　·　[Исходная раскадровка](examples/flight.json)

<details>
<summary>Скопировать промпт для адаптации</summary>

```text
$ppt-step-presentation Объясни подросткам подъёмную силу крыла. На профиле покажи поток воздуха, угол атаки и силы давления. Объясни одну и ту же подъёмную силу через давление и отклонение потока вниз. Не складывай эти эффекты, не предполагай равного времени обтекания и не утверждай, что рост угла всегда полезен. Переведи подписи, субтитры и заметки на все 10 языков. Подготовь два HTML-файла для ручного и автоматического показа и проверь их без интернета.
```

</details>

### Как нейросеть узнаёт кошку?

[Попробовать онлайн](https://r130201704.github.io/ppt-step-presentation/?lang=ru&case=cat#gallery)　·　[Ручной показ](https://r130201704.github.io/ppt-step-presentation/examples/cat.ppt.html?lang=ru)　·　[Автопоказ](https://r130201704.github.io/ppt-step-presentation/examples/cat.film.html?lang=ru)　·　[Исходная раскадровка](examples/cat.json)

<details>
<summary>Скопировать промпт для адаптации</summary>

```text
$ppt-step-presentation Покажи новичкам, как нейросеть распознаёт кошку. Увеличь пиксели собственного рисунка, перемещай окно свёртки и объедини отклики на границы в признаки для классификации. Обозначь условность схемы, не выдумывай точность и фиксированные значения нейронов. Переведи подписи, субтитры и заметки на все 10 языков. Подготовь два HTML-файла для ручного и автоматического показа и проверь их без интернета.
```

</details>

### Кругосветное путешествие чашки кофе

[Попробовать онлайн](https://r130201704.github.io/ppt-step-presentation/?lang=ru&case=coffee#gallery)　·　[Ручной показ](https://r130201704.github.io/ppt-step-presentation/examples/coffee.ppt.html?lang=ru)　·　[Автопоказ](https://r130201704.github.io/ppt-step-presentation/examples/coffee.film.html?lang=ru)　·　[Исходная раскадровка](examples/coffee.json)

<details>
<summary>Скопировать промпт для адаптации</summary>

```text
$ppt-step-presentation Покажи любителям кофе путь ягоды до чашки. Проследи за одной партией от сбора через удаление мякоти, сушку, шелушение, обжарку и помол до заваривания. На карте проведи корабль из Бразилии в Португалию по условному маршруту без выдуманных торговых данных или отслеживания в реальном времени. Переведи подписи, субтитры и заметки на все 10 языков. Подготовь два HTML-файла для ручного и автоматического показа и проверь их без интернета.
```

</details>

### От очереди к параллельным пробам с ИИ

[Попробовать онлайн](https://r130201704.github.io/ppt-step-presentation/?lang=ru&case=parallel#gallery)　·　[Ручной показ](https://r130201704.github.io/ppt-step-presentation/examples/parallel.ppt.html?lang=ru)　·　[Автопоказ](https://r130201704.github.io/ppt-step-presentation/examples/parallel.film.html?lang=ru)　·　[Исходная раскадровка](examples/parallel.json)

<details>
<summary>Скопировать промпт для адаптации</summary>

```text
$ppt-step-presentation Покажи команде продукта на единой шкале времени последовательную и параллельную работу над A, B и C на вымышленном примере. Менеджер распределяет сценарии и требования по четырём квадрантам. Инженеры выбирают методы и основные шаги. ИИ параллельно создаёт прототипы, инженеры проверяют и показывают каждый из них. Вместе уточните приоритеты, затем перерабатывайте и проверяйте по одному решению. 70% и 100% обозначают границу поиска и поставку как метафоры. Не обещай ускорения. Переведи подписи, субтитры и заметки на все 10 языков. Подготовь два HTML-файла для ручного и автоматического показа и проверь их без интернета.
```

</details>


```sh
python scripts/build.py examples/story.json --out dist --name rain
python scripts/build.py examples/flight.json --out dist --name flight
python scripts/build.py examples/cat.json --out dist --name cat
python scripts/build.py examples/coffee.json --out dist --name coffee
python scripts/build.py examples/parallel.json --out dist --name parallel
```

## Создайте свою анимацию

**[Скачать навык · v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)**

Установите Python 3.9 или новее. Скачайте и распакуйте ZIP-архив навыка. Если папка с таким именем уже есть, сначала сделайте резервную копию. Поместите распакованную папку навыка по пути `~/.codex/skills/ppt-step-presentation` и перезапустите Codex.

```text
С помощью $ppt-step-presentation объясни младшим школьникам на двух анимированных слайдах, почему тень руки на стене растёт, когда руку приближают к фонарику. Подпиши лучи света, руку и тень на русском и английском языках. Добавь субтитры и заметки докладчика на обоих языках. Подготовь два HTML-файла для ручного и автоматического показа. Проверь оба файла и переключение языков без доступа к интернету.
```

## Руководство

[Описание версии v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.4.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
