# <img src="assets/mark.svg" alt="" width="38"> Step / Play &nbsp; · &nbsp; Apresente ao vivo. Reveja quando quiser.

[简体中文](README.zh-CN.md) · [English](README.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português (Brasil)** · [Русский](README.ru.md)

**A IA transforma seu roteiro em dois arquivos HTML que funcionam offline. Controle cada etapa durante a apresentação e depois compartilhe a animação com legendas e reprodução automática.**

**Testar online**　[Ao vivo ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.ppt.html?lang=pt-BR)　·　[Reprodução automática ↗](https://r130201704.github.io/ppt-step-presentation/examples/rain.film.html?lang=pt-BR)　·　[Baixar a skill ↓](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)

[![Compare duas ruas sob a mesma chuva e veja como um jardim de chuva retém parte da água e reduz o volume que chega à tubulação.](assets/demo.gif)](https://r130201704.github.io/ppt-step-presentation/?lang=pt-BR)

*Prévia de 13 s · Reprodução automática a 1,65×*　·　[Testar online](https://r130201704.github.io/ppt-step-presentation/?lang=pt-BR)

## Como a cidade recebe a água da chuva?

Compare duas ruas sob a mesma chuva e veja como um jardim de chuva retém parte da água e reduz o volume que chega à tubulação.

Use ← e → para avançar ou voltar uma etapa e Page Up e Page Down para mudar de slide. Na versão automática, clique em Reproduzir uma vez. Troque o idioma ao lado do globo no canto superior direito sem perder a posição da reprodução.

A demonstração tem 3 slides e 10 etapas. Dura 82 segundos, sem narração. A interface oferece 10 idiomas. Para criar conteúdo multilíngue, peça à IA que preencha as tabelas de tradução do roteiro visual.

**Baixar**　[Ao vivo](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.ppt.html)　·　[Reprodução automática](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/rain.film.html)　·　[Roteiro visual original](examples/story.json)



## Crie sua animação

**[Baixar a skill · v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/download/v1.2.0/ppt-step-presentation-v1.2.0.zip)**

Instale o Python 3.9 ou mais recente. Baixe o ZIP da skill e extraia os arquivos. Faça uma cópia de segurança de qualquer pasta anterior com o mesmo nome. Coloque a pasta extraída em `~/.codex/skills/ppt-step-presentation` e reinicie o Codex.

```text
Use $ppt-step-presentation para explicar a crianças em dois slides animados por que a sombra de uma mão na parede aumenta quando a mão se aproxima de uma lanterna. Identifique os raios de luz, a mão e a sombra em português do Brasil e inglês. Inclua legendas e notas do apresentador nos dois idiomas. Entregue um arquivo HTML para apresentar ao vivo e outro para reprodução automática. Teste ambos os arquivos e a troca de idioma offline.
```

## Guia de uso

[Notas da versão v1.2.0](https://github.com/r130201704/ppt-step-presentation/releases/tag/v1.2.0)　·　[SKILL.md](SKILL.md)　·　[storyboard.md](references/storyboard.md)　·　[release-checks.md](references/release-checks.md)

```sh
python scripts/build.py examples/story.json --out dist --name rain
```

`dist/rain.ppt.html`　+　`dist/rain.film.html`
