# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; Présentez en direct. Revoyez à loisir.

[简体中文](README.zh-CN.md) · [English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**L’IA transforme votre texte en deux fichiers HTML utilisables hors ligne. Avancez pas à pas pendant votre intervention, puis partagez la version animée et sous-titrée en lecture automatique.**

**Essayer en ligne**　[En direct ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=fr)　·　[Lecture automatique ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=fr)　·　[Télécharger la skill ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)

[![Comparez deux rues sous la même averse et voyez comment un jardin de pluie retient une partie de l’eau pour soulager la canalisation.](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=fr)

*Aperçu de 13 s · Lecture automatique à 1,65×*　·　[Essayer en ligne](https://r130201704.github.io/ppt-step-presentation/?lang=fr)

## Comment une ville recueille-t-elle la pluie ?

Comparez deux rues sous la même averse et voyez comment un jardin de pluie retient une partie de l’eau pour soulager la canalisation.

En direct, utilisez ← et → pour avancer ou reculer d’une étape et Page Up et Page Down pour changer de diapositive. En lecture automatique, cliquez une fois sur Lire. Changez la langue à côté du globe en haut à droite sans perdre votre position.

La démo comporte 3 diapositives et 10 étapes. Elle dure 82 secondes, sans narration audio. L’interface propose 10 langues. Pour créer une animation multilingue, demandez à l’IA de remplir les tables de traduction du storyboard.

**Télécharger**　[En direct](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.ppt.html)　·　[Lecture automatique](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.film.html)　·　[Storyboard d’origine](examples/story.json)

## [Atelier de prompts ↗](https://r130201704.github.io/ppt-step-presentation/?lang=fr#studio)

Cette page génère uniquement un prompt. Le fichier à télécharger contient le storyboard d’exemple avec le thème choisi. Collez le prompt dans Codex après avoir installé la skill. L’IA pourra recréer les scènes et les traductions, produire les deux HTML et les tester hors ligne.

- **[Côte à côte](https://r130201704.github.io/ppt-step-presentation/?lang=fr&layout=compare&theme=stage#studio)** · [Comment une ville recueille-t-elle la pluie ?](examples/story.json)　Comme pour deux rues sous la même averse, montre côte à côte deux situations de départ identiques, modifie un facteur et suis les écarts qui apparaissent.
- **[Pas à pas](https://r130201704.github.io/ppt-step-presentation/?lang=fr&layout=explain&theme=paper#studio)** · [Comment un réseau de neurones reconnaît-il un chat ?](examples/cat.json)　Comme pour passer des pixels à la reconnaissance d’un chat, montre un changement par étape, explique sa cause et réutilise le résultat à l’étape suivante.
- **[Parcours](https://r130201704.github.io/ppt-step-presentation/?lang=fr&layout=journey&theme=blueprint#studio)** · [Le tour du monde d’une tasse de café](examples/coffee.json)　Suis le même sujet du début à la fin, comme un lot de café de la plantation à la tasse. Montre les actions et les transformations à chaque étape.

Thème visuel　Projection en salle `stage`　·　Support imprimé `paper`　·　Plan technique `blueprint`

Lors de l’adaptation, actualisez ensemble l’objectif, les calques, les sous-titres, les notes et toutes les traductions.

```sh
python scripts/build.py examples/cat.json --theme blueprint --out dist --name cat-blueprint
```

## Galerie d’exemples

Adaptez le récit avec le prompt ou reproduisez-le à l’identique à partir du storyboard d’origine.

### Comment une ville recueille-t-elle la pluie ?

[Essayer en ligne](https://r130201704.github.io/ppt-step-presentation/?lang=fr&case=rain#gallery)　·　[En direct](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=fr)　·　[Lecture automatique](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=fr)　·　[Storyboard d’origine](examples/story.json)

<details>
<summary>Copier le prompt d’adaptation</summary>

```text
$ppt-step-presentation Explique aux écoliers comment un jardin de pluie réduit les flaques. Compare deux rues sous la même averse et anime le ruissellement, la rétention, l’infiltration et le trop-plein. Précise que les volumes sont illustratifs et dépendent du sol et de la pluie. Traduis les légendes, les sous-titres et les notes dans les 10 langues proposées. Livre et teste hors ligne deux fichiers HTML pour le direct et la lecture automatique.
```

</details>

### Pourquoi les avions volent-ils ?

[Essayer en ligne](https://r130201704.github.io/ppt-step-presentation/?lang=fr&case=flight#gallery)　·　[En direct](https://r130201704.github.io/ppt-step-presentation/examples/flight.ppt.html?lang=fr)　·　[Lecture automatique](https://r130201704.github.io/ppt-step-presentation/examples/flight.film.html?lang=fr)　·　[Storyboard d’origine](examples/flight.json)

<details>
<summary>Copier le prompt d’adaptation</summary>

```text
$ppt-step-presentation Explique la portance aux collégiens. Indique sur un profil d’aile le flux, l’incidence et les forces de pression. La résultante de ces forces et la déviation de l’air vers le bas expliquent la même portance. Évite le double comptage, les temps de trajet supposés égaux et l’idée qu’augmenter l’incidence aide toujours. Traduis les légendes, les sous-titres et les notes dans les 10 langues proposées. Livre et teste hors ligne deux fichiers HTML pour le direct et la lecture automatique.
```

</details>

### Comment un réseau de neurones reconnaît-il un chat ?

[Essayer en ligne](https://r130201704.github.io/ppt-step-presentation/?lang=fr&case=cat#gallery)　·　[En direct](https://r130201704.github.io/ppt-step-presentation/examples/cat.ppt.html?lang=fr)　·　[Lecture automatique](https://r130201704.github.io/ppt-step-presentation/examples/cat.film.html?lang=fr)　·　[Storyboard d’origine](examples/cat.json)

<details>
<summary>Copier le prompt d’adaptation</summary>

```text
$ppt-step-presentation Montre aux débutants comment un réseau neuronal reconnaît un chat. Agrandis les pixels d’un dessin original, déplace une fenêtre de convolution et combine les réponses aux contours pour expliquer la classification. Présente une illustration sans inventer de taux de réussite ni de rôle fixe pour les neurones. Traduis les légendes, les sous-titres et les notes dans les 10 langues proposées. Livre et teste hors ligne deux fichiers HTML pour le direct et la lecture automatique.
```

</details>

### Le tour du monde d’une tasse de café

[Essayer en ligne](https://r130201704.github.io/ppt-step-presentation/?lang=fr&case=coffee#gallery)　·　[En direct](https://r130201704.github.io/ppt-step-presentation/examples/coffee.ppt.html?lang=fr)　·　[Lecture automatique](https://r130201704.github.io/ppt-step-presentation/examples/coffee.film.html?lang=fr)　·　[Storyboard d’origine](examples/coffee.json)

<details>
<summary>Copier le prompt d’adaptation</summary>

```text
$ppt-step-presentation Montre aux amateurs comment la cerise devient café. Suis un lot de la récolte à la tasse en passant par le dépulpage, le séchage, le déparchage, la torréfaction, la mouture et l’infusion. Sur une carte, anime le trajet fictif d’un navire du Brésil au Portugal sans inventer de chiffres commerciaux ni de suivi en direct. Traduis les légendes, les sous-titres et les notes dans les 10 langues proposées. Livre et teste hors ligne deux fichiers HTML pour le direct et la lecture automatique.
```

</details>

### De la file aux essais parallèles avec l’IA

[Essayer en ligne](https://r130201704.github.io/ppt-step-presentation/?lang=fr&case=parallel#gallery)　·　[En direct](https://r130201704.github.io/ppt-step-presentation/examples/parallel.ppt.html?lang=fr)　·　[Lecture automatique](https://r130201704.github.io/ppt-step-presentation/examples/parallel.film.html?lang=fr)　·　[Storyboard d’origine](examples/parallel.json)

<details>
<summary>Copier le prompt d’adaptation</summary>

```text
$ppt-step-presentation Pour une équipe produit fictive, compare sur la même chronologie les tâches A, B et C en série et en parallèle. Le produit place usages et besoins dans quatre quadrants. Les ingénieurs choisissent les méthodes et étapes clés. L’IA crée des prototypes en parallèle. Les ingénieurs testent et présentent chacun, réévaluent les priorités avec le produit puis reprennent et valident un seul projet à la fois. Utilise 70% et 100% comme images de la limite d’exploration et de la livraison, sans promettre de gain chiffré. Traduis les légendes, les sous-titres et les notes dans les 10 langues proposées. Livre et teste hors ligne deux fichiers HTML pour le direct et la lecture automatique.
```

</details>


```sh
python scripts/build.py examples/story.json --out dist --name rain
python scripts/build.py examples/flight.json --out dist --name flight
python scripts/build.py examples/cat.json --out dist --name cat
python scripts/build.py examples/coffee.json --out dist --name coffee
python scripts/build.py examples/parallel.json --out dist --name parallel
```

## Créez votre animation

**[Télécharger la skill · v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)**

Installez Python 3.9 ou une version ultérieure, puis téléchargez et décompressez le ZIP de la skill. Sauvegardez toute copie existante. Placez le dossier extrait dans `~/.codex/skills/ppt-step-presentation` et redémarrez Codex.

```text
Avec $ppt-step-presentation, explique à des élèves de primaire en deux diapositives animées pourquoi l’ombre d’une main sur un mur grandit quand la main se rapproche d’une lampe de poche. Nomme les rayons lumineux, la main et l’ombre en français et en anglais. Prépare les sous-titres et les notes de présentation dans les deux langues. Crée un fichier HTML pour le direct et un autre pour la lecture automatique. Teste les deux fichiers et le changement de langue hors ligne.
```

## Guide d’utilisation

[Notes de version v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.4.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
