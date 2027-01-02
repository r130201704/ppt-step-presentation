# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; Présentez en direct. Revoyez à loisir.

[简体中文](README.zh-CN.md) · [English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**L’IA transforme votre texte en deux fichiers HTML utilisables hors ligne. Avancez pas à pas pendant votre intervention, puis partagez la version animée et sous-titrée en lecture automatique.**

**Essayer en ligne**　[En direct ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=fr)　·　[Lecture automatique ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=fr)　·　[Télécharger la skill ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)

[![Comparez deux rues sous la même averse et voyez comment un jardin de pluie retient une partie de l’eau pour soulager la canalisation.](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=fr)

*Aperçu de 13 s · Lecture automatique à 1,65×*　·　[Essayer en ligne](https://r130201704.github.io/ppt-step-presentation/?lang=fr)

## Comment une ville recueille-t-elle la pluie ?

Comparez deux rues sous la même averse et voyez comment un jardin de pluie retient une partie de l’eau pour soulager la canalisation.

En direct, utilisez ← et → pour avancer ou reculer d’une étape et Page Up et Page Down pour changer de diapositive. En lecture automatique, cliquez une fois sur Lire. Changez la langue à côté du globe en haut à droite sans perdre votre position.

La démo comporte 3 diapositives et 10 étapes. Elle dure 82 secondes, sans narration audio. L’interface propose 10 langues. Pour créer une animation multilingue, demandez à l’IA de remplir les tables de traduction du storyboard.

**Télécharger**　[En direct](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.ppt.html)　·　[Lecture automatique](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.film.html)　·　[Storyboard d’origine](examples/story.json)



## Créez votre animation

**[Télécharger la skill · v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)**

Installez Python 3.9 ou une version ultérieure, puis téléchargez et décompressez le ZIP de la skill. Sauvegardez toute copie existante. Placez le dossier extrait dans `~/.codex/skills/ppt-step-presentation` et redémarrez Codex.

```text
Avec $ppt-step-presentation, explique à des élèves de primaire en deux diapositives animées pourquoi l’ombre d’une main sur un mur grandit quand la main se rapproche d’une lampe de poche. Nomme les rayons lumineux, la main et l’ombre en français et en anglais. Prépare les sous-titres et les notes de présentation dans les deux langues. Crée un fichier HTML pour le direct et un autre pour la lecture automatique. Teste les deux fichiers et le changement de langue hors ligne.
```

## Guide d’utilisation

[Notes de version v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.2.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
