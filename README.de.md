# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; Live präsentieren. Später ansehen.

[简体中文](README.zh-CN.md) · [English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**Aus deinem Manuskript erstellt die KI zwei offline nutzbare HTML-Dateien. Im Vortrag bestimmst du das Tempo. Danach teilst du die automatisch ablaufende Animation mit Untertiteln.**

**Online testen**　[Live-Vortrag ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=de)　·　[Automatische Wiedergabe ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=de)　·　[Skill herunterladen ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)

[![Vergleiche zwei Straßen bei demselben Platzregen und sieh, wie ein Regengarten Wasser zurückhält und das Abflussrohr entlastet.](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=de)

*13 s Vorschau · Automatischer Teil mit 1,65× Tempo*　·　[Online testen](https://r130201704.github.io/ppt-step-presentation/?lang=de)

## Wie fängt eine Stadt den Regen auf?

Vergleiche zwei Straßen bei demselben Platzregen und sieh, wie ein Regengarten Wasser zurückhält und das Abflussrohr entlastet.

Mit ← und → wechselst du den Schritt, mit Bild ↑ und Bild ↓ die Folie. Für die automatische Wiedergabe klickst du einmal auf Start. Wechsle die Sprache oben rechts neben dem Globus. Die Wiedergabeposition bleibt erhalten.

Das Beispiel hat 3 Folien und 10 Schritte. Es dauert 82 Sekunden und enthält keinen gesprochenen Kommentar. Die Oberfläche bietet 10 Sprachen. Bitte die KI bei neuen mehrsprachigen Projekten, die Übersetzungstabellen im Storyboard auszufüllen.

**Herunterladen**　[Live-Vortrag](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.ppt.html)　·　[Automatische Wiedergabe](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.film.html)　·　[Original-Storyboard](examples/story.json)



## Eigene Animation erstellen

**[Skill herunterladen · v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)**

Installiere Python 3.9 oder neuer. Lade das ZIP-Archiv mit dem Skill herunter und entpacke es. Sichere einen vorhandenen gleichnamigen Ordner. Lege den entpackten Skill-Ordner unter `~/.codex/skills/ppt-step-presentation` ab und starte Codex neu.

```text
Erkläre Grundschulkindern mit $ppt-step-presentation auf zwei animierten Folien, warum der Schatten einer Hand an der Wand größer wird, wenn sich die Hand der Taschenlampe nähert. Beschrifte Lichtstrahlen, Hand und Schatten auf Deutsch und Englisch. Ergänze Untertitel und Vortragsnotizen in beiden Sprachen. Erstelle je eine HTML-Datei für den Live-Vortrag und die automatische Wiedergabe. Teste beide Dateien und den Sprachwechsel offline.
```

## Anleitung

[Versionshinweise v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.2.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
