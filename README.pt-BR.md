# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; Apresente ao vivo. Reveja quando quiser.

[简体中文](README.zh-CN.md) · [English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português (Brasil)** · [Русский](README.ru.md)

**A IA transforma seu roteiro em dois arquivos HTML que funcionam offline. Controle cada etapa durante a apresentação e depois compartilhe a animação com legendas e reprodução automática.**

**Testar online**　[Ao vivo ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=pt-BR)　·　[Reprodução automática ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=pt-BR)　·　[Baixar a skill ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)

[![Compare duas ruas sob a mesma chuva e veja como um jardim de chuva retém parte da água e reduz o volume que chega à tubulação.](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=pt-BR)

*Prévia de 13 s · Reprodução automática a 1,65×*　·　[Testar online](https://r130201704.github.io/ppt-step-presentation/?lang=pt-BR)

## Como a cidade recebe a água da chuva?

Compare duas ruas sob a mesma chuva e veja como um jardim de chuva retém parte da água e reduz o volume que chega à tubulação.

Use ← e → para avançar ou voltar uma etapa e Page Up e Page Down para mudar de slide. Na versão automática, clique em Reproduzir uma vez. Troque o idioma ao lado do globo no canto superior direito sem perder a posição da reprodução.

A demonstração tem 3 slides e 10 etapas. Dura 82 segundos, sem narração. A interface oferece 10 idiomas. Para criar conteúdo multilíngue, peça à IA que preencha as tabelas de tradução do roteiro visual.

**Baixar**　[Ao vivo](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.ppt.html)　·　[Reprodução automática](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/rain.film.html)　·　[Roteiro visual original](examples/story.json)

## [Estúdio de prompts ↗](https://r130201704.github.io/ppt-step-presentation/?lang=pt-BR#studio)

Esta página só gera o prompt. O arquivo para download é o roteiro visual de exemplo com o tema escolhido. Cole o prompt no Codex com a skill instalada. Peça à IA que refaça as cenas e traduções, gere os dois arquivos HTML e os teste offline.

- **[Lado a lado](https://r130201704.github.io/ppt-step-presentation/?lang=pt-BR&layout=compare&theme=stage#studio)** · [Como a cidade recebe a água da chuva?](examples/story.json)　Como ao comparar duas ruas sob a mesma chuva, mostre lado a lado o mesmo ponto de partida, varie um fator e acompanhe como surgem as diferenças.
- **[Passo a passo](https://r130201704.github.io/ppt-step-presentation/?lang=pt-BR&layout=explain&theme=paper#studio)** · [Como uma rede neural reconhece um gato?](examples/cat.json)　Como no caminho dos pixels até o reconhecimento de um gato, mostre uma mudança por etapa, explique a causa e leve o resultado à etapa seguinte.
- **[Jornada](https://r130201704.github.io/ppt-step-presentation/?lang=pt-BR&layout=journey&theme=blueprint#studio)** · [A viagem de uma xícara de café pelo mundo](examples/coffee.json)　Siga o mesmo objeto do início ao fim, como um lote de café da fazenda à xícara. Mostre as ações e as mudanças em cada parada.

Tema visual　Projeção ao vivo `stage`　·　Apostila impressa `paper`　·　Desenho técnico `blueprint`

Ao adaptar, atualize o objetivo, as camadas, as legendas, as notas e todas as traduções em conjunto.

```sh
python scripts/build.py examples/cat.json --theme blueprint --out dist --name cat-blueprint
```

## Galeria de exemplos

Adapte a história com o prompt ou use o roteiro visual original para recriá-la com precisão.

### Como a cidade recebe a água da chuva?

[Testar online](https://r130201704.github.io/ppt-step-presentation/?lang=pt-BR&case=rain#gallery)　·　[Ao vivo](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=pt-BR)　·　[Reprodução automática](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=pt-BR)　·　[Roteiro visual original](examples/story.json)

<details>
<summary>Copiar prompt de adaptação</summary>

```text
$ppt-step-presentation Explique às crianças como um jardim de chuva reduz as poças. Compare duas ruas sob a mesma chuva e anime o escoamento, a retenção, a infiltração e o extravasamento. Mostre volumes ilustrativos e explique a influência do solo e da chuva. Traduza os textos das figuras, as legendas e as notas para os 10 idiomas disponíveis. Entregue e teste offline dois arquivos HTML para apresentação ao vivo e reprodução automática.
```

</details>

### Por que os aviões voam?

[Testar online](https://r130201704.github.io/ppt-step-presentation/?lang=pt-BR&case=flight#gallery)　·　[Ao vivo](https://r130201704.github.io/ppt-step-presentation/examples/flight.ppt.html?lang=pt-BR)　·　[Reprodução automática](https://r130201704.github.io/ppt-step-presentation/examples/flight.film.html?lang=pt-BR)　·　[Roteiro visual original](examples/flight.json)

<details>
<summary>Copiar prompt de adaptação</summary>

```text
$ppt-step-presentation Explique a sustentação da asa a adolescentes. Marque o fluxo de ar, o ângulo de ataque e as forças de pressão no perfil da asa. A resultante dessas forças e o desvio do ar para baixo explicam a mesma sustentação. Evite somá-las, supor tempos de percurso iguais ou dizer que aumentar o ângulo sempre ajuda. Traduza os textos das figuras, as legendas e as notas para os 10 idiomas disponíveis. Entregue e teste offline dois arquivos HTML para apresentação ao vivo e reprodução automática.
```

</details>

### Como uma rede neural reconhece um gato?

[Testar online](https://r130201704.github.io/ppt-step-presentation/?lang=pt-BR&case=cat#gallery)　·　[Ao vivo](https://r130201704.github.io/ppt-step-presentation/examples/cat.ppt.html?lang=pt-BR)　·　[Reprodução automática](https://r130201704.github.io/ppt-step-presentation/examples/cat.film.html?lang=pt-BR)　·　[Roteiro visual original](examples/cat.json)

<details>
<summary>Copiar prompt de adaptação</summary>

```text
$ppt-step-presentation Mostre a iniciantes como uma rede neural reconhece um gato. Amplie os pixels de um desenho original, deslize uma janela de convolução e combine respostas a bordas em pistas para classificar. Indique que é uma ilustração e não invente acurácia nem significados fixos para neurônios. Traduza os textos das figuras, as legendas e as notas para os 10 idiomas disponíveis. Entregue e teste offline dois arquivos HTML para apresentação ao vivo e reprodução automática.
```

</details>

### A viagem de uma xícara de café pelo mundo

[Testar online](https://r130201704.github.io/ppt-step-presentation/?lang=pt-BR&case=coffee#gallery)　·　[Ao vivo](https://r130201704.github.io/ppt-step-presentation/examples/coffee.ppt.html?lang=pt-BR)　·　[Reprodução automática](https://r130201704.github.io/ppt-step-presentation/examples/coffee.film.html?lang=pt-BR)　·　[Roteiro visual original](examples/coffee.json)

<details>
<summary>Copiar prompt de adaptação</summary>

```text
$ppt-step-presentation Mostre aos amantes de café o caminho da cereja até a xícara. Acompanhe um lote na colheita, no despolpamento, na secagem, no descascamento, na torra, na moagem e no preparo. Anime um navio do Brasil a Portugal em uma rota ilustrativa no mapa, sem inventar dados comerciais nem posições reais. Traduza os textos das figuras, as legendas e as notas para os 10 idiomas disponíveis. Entregue e teste offline dois arquivos HTML para apresentação ao vivo e reprodução automática.
```

</details>

### Da fila aos testes paralelos com IA

[Testar online](https://r130201704.github.io/ppt-step-presentation/?lang=pt-BR&case=parallel#gallery)　·　[Ao vivo](https://r130201704.github.io/ppt-step-presentation/examples/parallel.ppt.html?lang=pt-BR)　·　[Reprodução automática](https://r130201704.github.io/ppt-step-presentation/examples/parallel.film.html?lang=pt-BR)　·　[Roteiro visual original](examples/parallel.json)

<details>
<summary>Copiar prompt de adaptação</summary>

```text
$ppt-step-presentation Para uma equipe fictícia de produto, compare A, B e C em série e em paralelo na mesma linha do tempo. Produto organiza cenários e requisitos em quatro quadrantes. Engenharia escolhe métodos e passos principais. A IA cria protótipos em paralelo e a engenharia testa e apresenta cada um. Após reverem juntos as prioridades, redesenhe e valide uma solução por vez. Use 70% para o limite da exploração e 100% para a entrega como metáforas, sem prometer ganhos de velocidade. Traduza os textos das figuras, as legendas e as notas para os 10 idiomas disponíveis. Entregue e teste offline dois arquivos HTML para apresentação ao vivo e reprodução automática.
```

</details>


```sh
python scripts/build.py examples/story.json --out dist --name rain
python scripts/build.py examples/flight.json --out dist --name flight
python scripts/build.py examples/cat.json --out dist --name cat
python scripts/build.py examples/coffee.json --out dist --name coffee
python scripts/build.py examples/parallel.json --out dist --name parallel
```

## Crie sua animação

**[Baixar a skill · v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.4.0/ppt-step-presentation-v1.4.0.zip)**

Instale o Python 3.9 ou mais recente. Baixe o ZIP da skill e extraia os arquivos. Faça uma cópia de segurança de qualquer pasta anterior com o mesmo nome. Coloque a pasta extraída em `~/.codex/skills/ppt-step-presentation` e reinicie o Codex.

```text
Use $ppt-step-presentation para explicar a crianças em dois slides animados por que a sombra de uma mão na parede aumenta quando a mão se aproxima de uma lanterna. Identifique os raios de luz, a mão e a sombra em português do Brasil e inglês. Inclua legendas e notas do apresentador nos dois idiomas. Entregue um arquivo HTML para apresentar ao vivo e outro para reprodução automática. Teste ambos os arquivos e a troca de idioma offline.
```

## Guia de uso

[Notas da versão v1.4.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.4.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
