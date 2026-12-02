# Sotaque: identidade visual

Sotaque é um tutor de idiomas (francês, inglês, espanhol, italiano, chinês e árabe, do A1 ao B2) para brasileiros, que conversa pelo WhatsApp e, no futuro, por um app. A identidade nasce do banner original do projeto: o nome escrito com um acento de cada idioma sobre as vogais.

![Sotaque](brand/sotaque-logo.svg)

Pastas: `brand/` (logo, monograma, ícone, Tico em pixel art e os scripts que os geram a partir de `assets/banner.svg`), `tokens/` (cores, tipo, espaço e as classes `sq-*`), `screens/` (telas-base do app e da landing; as imagens apontam para `/_blob/…` do canvas, troque por `brand/` ao reaproveitar), `references/` (inspirações).

## Conteúdo e voz

- Fale como um amigo que já morou fora: caloroso, direto, sem jargão. Português do Brasil, "você", frases curtas.
- Corrigir é ajudar: diga o certo e o porquê em uma frase ("Para falar do passado, use o passé composé."). Nunca "errado!", nunca ironia.
- Sentence case em tudo (títulos, botões, abas). Caixa alta só nos códigos de idioma (FR, ZH).
- Botões são verbos: "Continuar", "Começar missão", "Revisar agora".
- Emoji com parcimônia e só onde o produto já usa no WhatsApp (✏️ Correções, 🔥 streak, 🎯 missão). Nunca como ícone de interface.
- O texto no idioma estudado aparece no `target` e nunca é traduzido na mesma linha; a tradução vem embaixo, em `ink-muted`.

Exemplos reais do produto: "✏️ Correções", "🎯 Missão: Na padaria", "Nada para revisar hoje 🎉", "Ok, saímos do modo prática. Pode mandar sua mensagem! 💬".

## Logo e mascote

- **Wordmark** (`sotaque-logo.svg`, `sotaque-logo-reverse.svg`): "sotaque" com caron, til, circunflexo e grave em `mostarda`. É o logo principal; não redesenhe, não troque os acentos, não anime fora do banner. Em fundo claro use a versão floresta; em `floresta` ou na Noite, a reverse (creme).
- **Monograma** (`sotaque-monogram.svg`, `sotaque-app-icon.svg`): o "ã" do wordmark. Ícone do app, favicon, avatar do bot no WhatsApp.
- **Tico** (`tico.svg`, `tico-reverse.svg`): um papagaio-verdadeiro em pixel art 16×16, verde com rosto amarelo, testa azul e o penacho em forma de acento. Papagaio repete a fala e pega o sotaque: é o espírito do produto. Ele aparece em boas-vindas, macetes, estados vazios e celebrações (`TicoSays`); nunca no lugar do tutor, que é quem corrige. Sempre em múltiplos inteiros (32, 48, 64, 96px) e com `image-rendering: pixelated`, para os pixels ficarem nítidos. Sobre `floresta` ou na Noite use `tico-reverse.svg` (bico creme). O Tico é o único elemento pixelado da marca: o resto é chapado e arredondado.
- **Tutores e ícones de tópico** (`brand/pixel/`): retratos 16×16 de Sam, Camille, Lucía, Luca, Lin e Layla (três homens e três mulheres), um por idioma, e ícones dos tópicos (conversa, padaria, metrô, café). Mesma regra do Tico: pixelados, múltiplos inteiros, sobre círculo `mostarda-soft`. O retrato substitui a inicial do tutor no chat, na chamada de áudio e no seletor de idioma.
- Área de respiro do logo: a altura do "a" em todos os lados. Tamanho mínimo do wordmark: 96px de largura.

## Cor

- `floresta` é a marca: faixas, capa, ícone, botão primário no Dia. Use em grandes campos que encostam nas bordas da tela.
- `mostarda` são os acentos: recompensa, streak, conquista, botão de destaque. Texto em floresta por cima, nunca mostarda como texto sobre claro.
- `bg` é o creme do banner; `surface` é branco para cartões.
- `success` e `danger` sempre com ícone ou palavra (✓/✗, risco), nunca só pela cor.
- Os discos `lang-*` só identificam idioma; não use como decoração.
- A Noite é a mesma marca de noite: fundo floresta profundo, botão primário vira mostarda (`primary`).

## Tipografia

- `display` (Fraunces, sempre com SOFT 100) para títulos, saudação e números grandes: é o serifado macio do wordmark.
- `text` (Figtree) para tudo que se lê: mensagens, botões, rótulos.
- `target` para texto no idioma estudado; cai para Noto Sans SC e Noto Naskh Arabic em chinês e árabe.
- Nada abaixo de 13px (`caption`). Títulos com no máximo duas linhas.

## Forma, espaço e profundidade

- Raios generosos: `radius-lg` (28px, o do banner) em cartões, `radius-md` em botões e bolhas, `radius-pill` em selos.
- Profundidade é uma borda inferior sólida (`shadow-card`, botões com 4px), nunca sombra difusa. Botões descem ao apertar.
- Margem lateral `space-4`; `space-6` entre blocos; `space-8` antes do botão principal.
- Ilustração: formas chapadas da paleta, sem gradiente; os acentos (´ ~ ^ ˇ `) e caracteres de vários idiomas (é, ñ, ç, ß, 你, ع) flutuando em balões são o padrão gráfico de apoio.

## Iconografia

- Ícones de traço 2px, cantos arredondados, 24px, em `currentColor`. Sem biblioteca definida ainda: os ícones das prévias (balão, cartas, gráfico, pessoa, chama) são desenhos próprios simples; ao escolher uma biblioteca, prefira traço arredondado (ex.: Lucide) e registre aqui.
- Nada de emoji como ícone de interface. O idioma é marcado por uma bandeira em círculo (`brand/flags/`, SVG próprio, nunca emoji, que no Windows vira letras): FR França, EN Reino Unido, ES Espanha, IT Itália, ZH China, AR Arábia Saudita (as mesmas de `domain/languages.py`). Sempre com o nome do idioma ao lado, porque idioma não é país.

## Acessibilidade

- Texto sempre 4.5:1 sobre o fundo nomeado no token (todas as notas de uso citam o fundo). Foco: anel `focus` de 3px.
- Alvos de toque de no mínimo 44px; botões têm 52px.

## Licença

O código deste repositório (tokens, CSS, scripts e o HTML das telas) está sob a licença MIT (`LICENSE`).

A marca **não** está incluída na licença MIT: o nome Sotaque, o wordmark, o monograma, o ícone do app, o Tico, os retratos dos tutores e as demais ilustrações em `brand/` e `assets/` são de Davi Alcanfor, com todos os direitos reservados. Use-os só nos projetos do Sotaque.

As fontes (Fraunces, Figtree, Noto) são carregadas do Google Fonts e seguem a SIL Open Font License; nenhuma é distribuída aqui.
