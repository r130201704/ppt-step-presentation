# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; Presenta en directo. Vuelve a verlo después.

[简体中文](README.zh-CN.md) · [English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**La IA convierte tu guion en dos archivos HTML que funcionan sin conexión. Tú decides cuándo avanzar en la presentación y tu público puede ver la versión animada con subtítulos a su ritmo.**

**Probar en línea**　[En directo ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=es)　·　[Reproducción automática ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=es)　·　[Descargar skill ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)

[![Compara dos calles bajo el mismo aguacero y descubre cómo un jardín de lluvia retiene parte del agua y alivia la carga del desagüe.](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=es)

*Demo de 13 s · Reproducción automática a 1,65×*　·　[Probar en línea](https://r130201704.github.io/ppt-step-presentation/?lang=es)

## ¿Cómo recoge la lluvia una ciudad?

Compara dos calles bajo el mismo aguacero y descubre cómo un jardín de lluvia retiene parte del agua y alivia la carga del desagüe.

Usa ← y → para avanzar o retroceder paso a paso y Page Up y Page Down para cambiar de diapositiva. En la versión automática, pulsa Reproducir una vez. Cambia de idioma junto al globo de la esquina superior derecha sin perder el punto de reproducción.

La demo tiene 3 diapositivas y 10 pasos. Dura 82 segundos y no incluye narración. La interfaz admite 10 idiomas. Para crear contenido multilingüe, pide a la IA que complete las tablas de traducción del guion gráfico.

**Descargar**　[En directo](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.ppt.html)　·　[Reproducción automática](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.film.html)　·　[Guion gráfico original](examples/story.json)



## Crea tu propia animación

**[Descargar skill · v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)**

Instala Python 3.9 o posterior. Descarga y descomprime el ZIP de la skill. Si ya tienes una copia, haz una copia de seguridad. Coloca la carpeta extraída en `~/.codex/skills/ppt-step-presentation` y reinicia Codex.

```text
Usa $ppt-step-presentation para explicar a niños de primaria en dos diapositivas animadas por qué la sombra de una mano en la pared crece al acercarla a una linterna. Identifica los rayos de luz, la mano y la sombra en español e inglés. Incluye subtítulos y notas para el presentador en ambos idiomas. Entrega un HTML para presentar en directo y otro de reproducción automática. Comprueba ambos archivos y el cambio de idioma sin conexión.
```

## Guía de uso

[Notas de la versión v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.2.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
