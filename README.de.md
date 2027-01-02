# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; Live präsentieren. Später ansehen.

[简体中文](README.zh-CN.md) · [English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**Aus deinem Manuskript erstellt die KI zwei offline nutzbare HTML-Dateien. Im Vortrag bestimmst du das Tempo. Danach teilst du die automatisch ablaufende Animation mit Untertiteln.**

**Online testen**　[Live-Vortrag ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=de)　·　[Automatische Wiedergabe ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=de)　·　[Skill herunterladen ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)

[![Vergleiche zwei Straßen bei demselben Platzregen und sieh, wie ein Regengarten Wasser zurückhält und das Abflussrohr entlastet.](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=de)

*13 s Vorschau · Automatischer Teil mit 1,65× Tempo*　·　[Online testen](https://r130201704.github.io/ppt-step-presentation/?lang=de)

## Wie fängt eine Stadt den Regen auf?

Vergleiche zwei Straßen bei demselben Platzregen und sieh, wie ein Regengarten Wasser zurückhält und das Abflussrohr entlastet.

Mit ← und → wechselst du den Schritt, mit Bild ↑ und Bild ↓ die Folie. Für die automatische Wiedergabe klickst du einmal auf Start. Wechsle die Sprache oben rechts neben dem Globus. Die Wiedergabeposition bleibt erhalten.

Das Beispiel hat 3 Folien und 10 Schritte. Es dauert 82 Sekunden und enthält keinen gesprochenen Kommentar. Die Oberfläche bietet 10 Sprachen. Bitte die KI bei neuen mehrsprachigen Projekten, die Übersetzungstabellen im Storyboard auszufüllen.

**Herunterladen**　[Live-Vortrag](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.ppt.html)　·　[Automatische Wiedergabe](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.film.html)　·　[Original-Storyboard](examples/story.json)

## [Prompt-Werkstatt ↗](https://r130201704.github.io/ppt-step-presentation/?lang=de#studio)

Hier entsteht nur der Prompt. Der Download enthält das Beispiel-Storyboard im gewählten Design. Füge den Prompt in Codex mit installiertem Skill ein. Lass die KI Szenen und Übersetzungen neu erstellen, beide HTML-Dateien erzeugen und offline testen.

- **[Direktvergleich](https://r130201704.github.io/ppt-step-presentation/?lang=de&layout=compare&theme=stage#studio)** · [Wie fängt eine Stadt den Regen auf?](examples/story.json)　Starte wie bei zwei Straßen im selben Regen mit gleichen Bedingungen. Ändere einen Faktor und zeige nebeneinander, wie die Unterschiede entstehen.
- **[Schritt für Schritt](https://r130201704.github.io/ppt-step-presentation/?lang=de&layout=explain&theme=paper#studio)** · [Wie erkennt ein neuronales Netz eine Katze?](examples/cat.json)　Zeige wie beim Weg von einzelnen Pixeln zur Erkennung einer Katze pro Schritt eine Änderung. Erkläre ihre Ursache und nutze das Ergebnis im nächsten Schritt.
- **[Stationen einer Reise](https://r130201704.github.io/ppt-step-presentation/?lang=de&layout=journey&theme=blueprint#studio)** · [Die Weltreise einer Tasse Kaffee](examples/coffee.json)　Begleite dasselbe Objekt vom Start bis zum Ziel wie eine Charge Kaffee von der Farm bis zur Tasse. Zeige an jeder Station die Arbeitsschritte und Veränderungen.

Design　Projektion `stage`　·　Print-Handout `paper`　·　Technischer Plan `blueprint`

Passe beim Überarbeiten Ziel, Ebenen, Untertitel, Vortragsnotizen und sämtliche Übersetzungen gemeinsam an.

```sh
python scripts/build.py examples/cat.json --theme blueprint --out dist --name cat-blueprint
```

## Beispielgalerie

Nutze den Prompt zum Abwandeln oder das Original-Storyboard für eine genaue Reproduktion.

### Wie fängt eine Stadt den Regen auf?

[Online testen](https://r130201704.github.io/ppt-step-presentation/?lang=de&case=rain#gallery)　·　[Live-Vortrag](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=de)　·　[Automatische Wiedergabe](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=de)　·　[Original-Storyboard](examples/story.json)

<details>
<summary>Prompt zum Anpassen kopieren</summary>

```text
$ppt-step-presentation Erkläre Grundschulkindern, wie ein Regengarten Pfützen verringert. Vergleiche zwei Straßen bei gleichem Regen. Animiere Abfluss, Speicherung, Versickerung und Überlauf. Kennzeichne Wassermengen als Beispiele und erkläre den Einfluss von Boden und Regenmenge. Übersetze Beschriftungen, Untertitel und Notizen in alle 10 unterstützten Sprachen. Liefere und teste zwei HTML-Dateien offline für den Live-Vortrag und die automatische Wiedergabe.
```

</details>

### Warum fliegen Flugzeuge?

[Online testen](https://r130201704.github.io/ppt-step-presentation/?lang=de&case=flight#gallery)　·　[Live-Vortrag](https://r130201704.github.io/ppt-step-presentation/examples/flight.ppt.html?lang=de)　·　[Automatische Wiedergabe](https://r130201704.github.io/ppt-step-presentation/examples/flight.film.html?lang=de)　·　[Original-Storyboard](examples/flight.json)

<details>
<summary>Prompt zum Anpassen kopieren</summary>

```text
$ppt-step-presentation Erkläre Jugendlichen den Auftrieb. Zeichne Strömung, Anstellwinkel und Druckkräfte am Flügelprofil ein. Die resultierende Druckkraft und die Ablenkung der Luft nach unten erklären denselben Auftrieb. Vermeide Doppelzählung, gleiche Laufzeiten und die Annahme, mehr Anstellwinkel sei immer besser. Übersetze Beschriftungen, Untertitel und Notizen in alle 10 unterstützten Sprachen. Liefere und teste zwei HTML-Dateien offline für den Live-Vortrag und die automatische Wiedergabe.
```

</details>

### Wie erkennt ein neuronales Netz eine Katze?

[Online testen](https://r130201704.github.io/ppt-step-presentation/?lang=de&case=cat#gallery)　·　[Live-Vortrag](https://r130201704.github.io/ppt-step-presentation/examples/cat.ppt.html?lang=de)　·　[Automatische Wiedergabe](https://r130201704.github.io/ppt-step-presentation/examples/cat.film.html?lang=de)　·　[Original-Storyboard](examples/cat.json)

<details>
<summary>Prompt zum Anpassen kopieren</summary>

```text
$ppt-step-presentation Zeige Einsteigern, wie ein neuronales Netz eine Katze erkennt. Vergrößere die Pixel einer eigenen Zeichnung, verschiebe ein Faltungsfenster und kombiniere Kantenreaktionen zu Hinweisen für die Klassifikation. Kennzeichne das Beispiel als Schema. Erfinde keine Genauigkeitswerte oder festen Bedeutungen einzelner Neuronen. Übersetze Beschriftungen, Untertitel und Notizen in alle 10 unterstützten Sprachen. Liefere und teste zwei HTML-Dateien offline für den Live-Vortrag und die automatische Wiedergabe.
```

</details>

### Die Weltreise einer Tasse Kaffee

[Online testen](https://r130201704.github.io/ppt-step-presentation/?lang=de&case=coffee#gallery)　·　[Live-Vortrag](https://r130201704.github.io/ppt-step-presentation/examples/coffee.ppt.html?lang=de)　·　[Automatische Wiedergabe](https://r130201704.github.io/ppt-step-presentation/examples/coffee.film.html?lang=de)　·　[Original-Storyboard](examples/coffee.json)

<details>
<summary>Prompt zum Anpassen kopieren</summary>

```text
$ppt-step-presentation Zeige Kaffeefans den Weg der Kirsche zur Tasse. Begleite dieselbe Charge von der Ernte über Entpulpen, Trocknen, Schälen, Rösten und Mahlen bis zum Brühen. Animiere auf einer Karte eine Beispielroute per Schiff von Brasilien nach Portugal. Vermeide erfundene Handelszahlen und Live-Positionen. Übersetze Beschriftungen, Untertitel und Notizen in alle 10 unterstützten Sprachen. Liefere und teste zwei HTML-Dateien offline für den Live-Vortrag und die automatische Wiedergabe.
```

</details>

### Von der Warteschlange zu parallelen KI-Tests

[Online testen](https://r130201704.github.io/ppt-step-presentation/?lang=de&case=parallel#gallery)　·　[Live-Vortrag](https://r130201704.github.io/ppt-step-presentation/examples/parallel.ppt.html?lang=de)　·　[Automatische Wiedergabe](https://r130201704.github.io/ppt-step-presentation/examples/parallel.film.html?lang=de)　·　[Original-Storyboard](examples/parallel.json)

<details>
<summary>Prompt zum Anpassen kopieren</summary>

```text
$ppt-step-presentation Vergleiche für ein fiktives Produktteam A, B und C auf derselben Zeitachse seriell und parallel. Das Produktmanagement ordnet Szenarien und Anforderungen vier Quadranten zu. Die Technik legt Wege und Hauptschritte fest. KI erstellt parallel Prototypen, die Technik prüft und zeigt jeden einzeln. Nach gemeinsamer Priorisierung jeweils nur eine Lösung neu entwerfen und prüfen. Nutze 70% für die Erkundungsgrenze und 100% für die Auslieferung als Metaphern ohne Tempozusagen. Übersetze Beschriftungen, Untertitel und Notizen in alle 10 unterstützten Sprachen. Liefere und teste zwei HTML-Dateien offline für den Live-Vortrag und die automatische Wiedergabe.
```

</details>


```sh
python scripts/build.py examples/story.json --out dist --name rain
python scripts/build.py examples/flight.json --out dist --name flight
python scripts/build.py examples/cat.json --out dist --name cat
python scripts/build.py examples/coffee.json --out dist --name coffee
python scripts/build.py examples/parallel.json --out dist --name parallel
```

## Eigene Animation erstellen

**[Skill herunterladen · v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)**

Installiere Python 3.9 oder neuer. Lade das ZIP-Archiv mit dem Skill herunter und entpacke es. Sichere einen vorhandenen gleichnamigen Ordner. Lege den entpackten Skill-Ordner unter `~/.codex/skills/ppt-step-presentation` ab und starte Codex neu.

```text
Erkläre Grundschulkindern mit $ppt-step-presentation auf zwei animierten Folien, warum der Schatten einer Hand an der Wand größer wird, wenn sich die Hand der Taschenlampe nähert. Beschrifte Lichtstrahlen, Hand und Schatten auf Deutsch und Englisch. Ergänze Untertitel und Vortragsnotizen in beiden Sprachen. Erstelle je eine HTML-Datei für den Live-Vortrag und die automatische Wiedergabe. Teste beide Dateien und den Sprachwechsel offline.
```

## Anleitung

[Versionshinweise v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.4.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
