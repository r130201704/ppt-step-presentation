# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; Presenta en directo. Vuelve a verlo después.

[简体中文](README.zh-CN.md) · [English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português (Brasil)](README.pt-BR.md) · [Русский](README.ru.md)

**La IA convierte tu guion en dos archivos HTML que funcionan sin conexión. Tú decides cuándo avanzar en la presentación y tu público puede ver la versión animada con subtítulos a su ritmo.**

**Probar en línea**　[En directo ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=es)　·　[Reproducción automática ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=es)　·　[Descargar skill ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)

[![Compara dos calles bajo el mismo aguacero y descubre cómo un jardín de lluvia retiene parte del agua y alivia la carga del desagüe.](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=es)

*Demo de 13 s · Reproducción automática a 1,65×*　·　[Probar en línea](https://r130201704.github.io/ppt-step-presentation/?lang=es)

## ¿Cómo recoge la lluvia una ciudad?

Compara dos calles bajo el mismo aguacero y descubre cómo un jardín de lluvia retiene parte del agua y alivia la carga del desagüe.

Usa ← y → para avanzar o retroceder paso a paso y Page Up y Page Down para cambiar de diapositiva. En la versión automática, pulsa Reproducir una vez. Cambia de idioma junto al globo de la esquina superior derecha sin perder el punto de reproducción.

La demo tiene 3 diapositivas y 10 pasos. Dura 82 segundos y no incluye narración. La interfaz admite 10 idiomas. Para crear contenido multilingüe, pide a la IA que complete las tablas de traducción del guion gráfico.

**Descargar**　[En directo](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.ppt.html)　·　[Reproducción automática](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.film.html)　·　[Guion gráfico original](examples/story.json)

## [Taller de prompts ↗](https://r130201704.github.io/ppt-step-presentation/?lang=es#studio)

Esta página solo genera el prompt. La descarga contiene el guion gráfico de ejemplo con el tema visual elegido. Pega el prompt en Codex con la skill instalada. Pide a la IA que rehaga las escenas y traducciones, genere los dos archivos HTML y los pruebe sin conexión.

- **[En paralelo](https://r130201704.github.io/ppt-step-presentation/?lang=es&layout=compare&theme=stage#studio)** · [¿Cómo recoge la lluvia una ciudad?](examples/story.json)　Como al comparar dos calles bajo la misma lluvia, muestra en paralelo dos situaciones con el mismo punto de partida, cambia una condición y sigue la evolución de las diferencias.
- **[Paso a paso](https://r130201704.github.io/ppt-step-presentation/?lang=es&layout=explain&theme=paper#studio)** · [¿Cómo reconoce un gato una red neuronal?](examples/cat.json)　Como al pasar de píxeles a reconocer un gato, muestra un cambio por paso, explica su causa y usa el resultado en el paso siguiente.
- **[Recorrido](https://r130201704.github.io/ppt-step-presentation/?lang=es&layout=journey&theme=blueprint#studio)** · [La vuelta al mundo de una taza de café](examples/coffee.json)　Sigue al mismo protagonista durante todo el recorrido, como un lote de café desde la finca hasta la taza. Indica qué ocurre y qué cambia en cada parada.

Tema visual　Proyección en vivo `stage`　·　Guía impresa `paper`　·　Plano técnico `blueprint`

Al adaptar el contenido, actualiza el objetivo, las capas, los subtítulos, las notas y todas las traducciones.

```sh
python scripts/build.py examples/cat.json --theme blueprint --out dist --name cat-blueprint
```

## Galería de ejemplos

Adapta la historia con el prompt o reprodúcela con precisión a partir del guion gráfico original.

### ¿Cómo recoge la lluvia una ciudad?

[Probar en línea](https://r130201704.github.io/ppt-step-presentation/?lang=es&case=rain#gallery)　·　[En directo](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=es)　·　[Reproducción automática](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=es)　·　[Guion gráfico original](examples/story.json)

<details>
<summary>Copiar prompt para adaptar</summary>

```text
$ppt-step-presentation Explica a escolares cómo un jardín de lluvia reduce los charcos. Compara dos calles bajo la misma lluvia y anima la escorrentía, la retención, la infiltración y el desborde. Las cantidades son ilustrativas. Explica el efecto del suelo y de la lluvia. Traduce rótulos, subtítulos y notas a los 10 idiomas disponibles. Entrega y prueba sin conexión dos archivos HTML para presentación en directo y reproducción automática.
```

</details>

### ¿Por qué vuelan los aviones?

[Probar en línea](https://r130201704.github.io/ppt-step-presentation/?lang=es&case=flight#gallery)　·　[En directo](https://r130201704.github.io/ppt-step-presentation/examples/flight.ppt.html?lang=es)　·　[Reproducción automática](https://r130201704.github.io/ppt-step-presentation/examples/flight.film.html?lang=es)　·　[Guion gráfico original](examples/flight.json)

<details>
<summary>Copiar prompt para adaptar</summary>

```text
$ppt-step-presentation Explica a estudiantes de secundaria la sustentación de un ala. Dibuja en un perfil alar el flujo, el ángulo de ataque y las fuerzas de presión. La presión y la desviación del aire hacia abajo explican la misma sustentación. Evita sumarlas, suponer tiempos iguales o afirmar que más ángulo siempre ayuda. Traduce rótulos, subtítulos y notas a los 10 idiomas disponibles. Entrega y prueba sin conexión dos archivos HTML para presentación en directo y reproducción automática.
```

</details>

### ¿Cómo reconoce un gato una red neuronal?

[Probar en línea](https://r130201704.github.io/ppt-step-presentation/?lang=es&case=cat#gallery)　·　[En directo](https://r130201704.github.io/ppt-step-presentation/examples/cat.ppt.html?lang=es)　·　[Reproducción automática](https://r130201704.github.io/ppt-step-presentation/examples/cat.film.html?lang=es)　·　[Guion gráfico original](examples/cat.json)

<details>
<summary>Copiar prompt para adaptar</summary>

```text
$ppt-step-presentation Enseña a principiantes cómo una red neuronal reconoce a un gato. Amplía los píxeles de un dibujo original, desplaza una ventana de convolución y combina respuestas a bordes en pistas para clasificar. Aclara que es una ilustración. No inventes cifras de precisión ni significados fijos de las neuronas. Traduce rótulos, subtítulos y notas a los 10 idiomas disponibles. Entrega y prueba sin conexión dos archivos HTML para presentación en directo y reproducción automática.
```

</details>

### La vuelta al mundo de una taza de café

[Probar en línea](https://r130201704.github.io/ppt-step-presentation/?lang=es&case=coffee#gallery)　·　[En directo](https://r130201704.github.io/ppt-step-presentation/examples/coffee.ppt.html?lang=es)　·　[Reproducción automática](https://r130201704.github.io/ppt-step-presentation/examples/coffee.film.html?lang=es)　·　[Guion gráfico original](examples/coffee.json)

<details>
<summary>Copiar prompt para adaptar</summary>

```text
$ppt-step-presentation Muestra a aficionados cómo una cereza llega a la taza. Sigue un lote por la cosecha, el despulpado, el secado, la trilla, el tueste, la molienda y la preparación. Anima un barco de Brasil a Portugal sobre un mapa ilustrativo, sin inventar cifras comerciales ni posiciones reales. Traduce rótulos, subtítulos y notas a los 10 idiomas disponibles. Entrega y prueba sin conexión dos archivos HTML para presentación en directo y reproducción automática.
```

</details>

### De la cola a las pruebas de IA en paralelo

[Probar en línea](https://r130201704.github.io/ppt-step-presentation/?lang=es&case=parallel#gallery)　·　[En directo](https://r130201704.github.io/ppt-step-presentation/examples/parallel.ppt.html?lang=es)　·　[Reproducción automática](https://r130201704.github.io/ppt-step-presentation/examples/parallel.film.html?lang=es)　·　[Guion gráfico original](examples/parallel.json)

<details>
<summary>Copiar prompt para adaptar</summary>

```text
$ppt-step-presentation Compara para un equipo ficticio de producto las tareas A, B y C en serie y en paralelo en una misma línea de tiempo. Producto ubica casos y requisitos en cuatro cuadrantes. Ingeniería elige rutas y pasos clave. La IA crea prototipos en paralelo e ingeniería prueba y muestra cada uno. Tras revisar las prioridades juntos, rediseñan y verifican una tarea a la vez. El 70% simboliza el límite de exploración y el 100% la entrega. No prometas ganancias de velocidad. Traduce rótulos, subtítulos y notas a los 10 idiomas disponibles. Entrega y prueba sin conexión dos archivos HTML para presentación en directo y reproducción automática.
```

</details>


```sh
python scripts/build.py examples/story.json --out dist --name rain
python scripts/build.py examples/flight.json --out dist --name flight
python scripts/build.py examples/cat.json --out dist --name cat
python scripts/build.py examples/coffee.json --out dist --name coffee
python scripts/build.py examples/parallel.json --out dist --name parallel
```

## Crea tu propia animación

**[Descargar skill · v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)**

Instala Python 3.9 o posterior. Descarga y descomprime el ZIP de la skill. Si ya tienes una copia, haz una copia de seguridad. Coloca la carpeta extraída en `~/.codex/skills/ppt-step-presentation` y reinicia Codex.

```text
Usa $ppt-step-presentation para explicar a niños de primaria en dos diapositivas animadas por qué la sombra de una mano en la pared crece al acercarla a una linterna. Identifica los rayos de luz, la mano y la sombra en español e inglés. Incluye subtítulos y notas para el presentador en ambos idiomas. Entrega un HTML para presentar en directo y otro de reproducción automática. Comprueba ambos archivos y el cambio de idioma sin conexión.
```

## Guía de uso

[Notas de la versión v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.4.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
