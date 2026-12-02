## Sobre

O site do Sotaque, no ar em **https://davialcanfor.github.io/sotaque-site/**. Hoje é a landing page; depois entram a política de privacidade (as lojas exigem, porque o app grava a voz), os termos de uso e o suporte.

## O que tem aqui

| Arquivo | Conteúdo |
|---|---|
| `index.html` | A landing |
| `styles.css` | Tokens e componentes do design system, mais as regras para celular no fim |
| `main.js` | Animações: o chat do topo se montando e os blocos entrando ao rolar |
| `assets/` | Logo, Tico, tutores e ícones (SVG) |

Sem build e sem dependências. As animações respeitam o "reduzir movimento" do aparelho.

## Como usar

```sh
python -m http.server 8000   # http://localhost:8000
```

A primeira versão foi gerada da tela `screens/Landing.dc.html` do [sotaque-design-system](https://github.com/DaviAlcanfor/sotaque-design-system). A partir de agora o site é editado aqui.

## Deploy

GitHub Pages, publicando o `main` direto: cada push atualiza o site em um ou dois minutos.

## Falta antes de divulgar

- O botão "Abrir no WhatsApp" aponta para `#`: trocar por `https://wa.me/<número>` quando o número do bot for público (hoje é o número de teste da Meta, só para a allowlist).
- Política de privacidade e termos de uso.
- Imagem de compartilhamento (`og:image`).
