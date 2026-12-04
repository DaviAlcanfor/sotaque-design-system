<div align="center">

<a href="https://davialcanfor.github.io/sotaque-site/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/DaviAlcanfor/sotaque-design-system/main/brand/sotaque-logo-reverse.svg">
    <img src="https://raw.githubusercontent.com/DaviAlcanfor/sotaque-design-system/main/brand/sotaque-logo.svg" alt="Sotaque" width="260">
  </picture>
</a>

# sotaque-design-system

**Marca, tokens, componentes, pixel art e telas de referência.**

![Tokens](https://img.shields.io/badge/Tokens-12372F) ![Pixel art](https://img.shields.io/badge/Pixel_art-12372F) [![License MIT](https://img.shields.io/badge/License_MIT-F4B331)](LICENSE)

Parte do Sotaque, tutor de idiomas para brasileiros:<br>
[core-api](https://github.com/DaviAlcanfor/sotaque-core-api) · [agents](https://github.com/DaviAlcanfor/sotaque-agents) · [channels](https://github.com/DaviAlcanfor/sotaque-channels) · [app](https://github.com/DaviAlcanfor/sotaque-app) · [database](https://github.com/DaviAlcanfor/sotaque-database) · **design-system** · [site](https://github.com/DaviAlcanfor/sotaque-site)

</div>

---

## Sobre

A identidade visual do Sotaque e a fonte de verdade de cor, tipo, componentes e ilustração. Ela nasce do banner original do projeto: o nome escrito com um acento de cada idioma sobre as vogais. O app e o site copiam daqui; mudou aqui, muda lá.

As regras de uso (voz, logo, cor, tipografia, forma, iconografia e acessibilidade) estão no guia da marca, [BRAND.md](BRAND.md).

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `brand/` | Wordmark, monograma, ícone do app, Tico, bandeiras em `flags/`, tutores e ícones de tópico em `pixel/`, e os scripts que geram tudo |
| `tokens/` | `tokens.json` e `tokens.css` (temas Dia e Noite) e `bundle.css` com as classes `sq-*` |
| `components/` | Os 11 componentes (Button, ChatBubble, Correction, Flashcard…), cada um com prévia e regras |
| `screens/` | As 12 telas de referência do app e a landing, em HTML |
| `references/` | Inspirações usadas no começo |
| `assets/` | O banner original |
| `org/` | Material da organização no GitHub: avatar, perfil e o [padrão dos READMEs](org/readme-padrao.md) |

## Como usar

- **App (Compose):** as cores estão espelhadas em `designsystem/Color.kt` no sotaque-app, e os PNGs de pixel art saem dos SVGs de `brand/pixel/` (16×16, desenhados sem suavização).
- **Web:** importe `tokens/tokens.css` e `tokens/bundle.css` e use as classes `sq-*`.
- **Gerar a arte de novo:** `python brand/from_banner.py assets/banner.svg brand` (logo e monograma) e, depois dele, `python brand/pixel.py brand` (Tico, que substitui o rascunho vetorial do primeiro script), `python brand/sprites.py brand/pixel` (tutores e tópicos) e `python brand/flags.py brand/flags` (bandeiras).
- **Ver as telas:** sirva a pasta (`python -m http.server` dentro de `screens/`) e abra os `.dc.html`. É o export do artifact, com as imagens em `screens/assets/` e o que roda as páginas em `screens/_runtime/`; para atualizar, exporte o projeto de novo e troque a pasta inteira.

## Tutores

Três homens e três mulheres, um por idioma: Sam (inglês), Camille (francês), Lucía (espanhol), Luca (italiano), Lin (chinês) e Layla (árabe). O Tico, o papagaio, é o mascote: aparece em boas-vindas, macetes e estados vazios, nunca no lugar do tutor.

## Licença

Código sob a licença MIT ([LICENSE](LICENSE)). A marca (nome, logo, Tico, tutores e ilustrações) não entra na licença MIT: todos os direitos reservados. As fontes vêm do Google Fonts (SIL Open Font License).

<div align="center">

Feito por [Davi Alcanfor](https://github.com/DaviAlcanfor)

</div>
