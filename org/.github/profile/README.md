<p align="center"><img src="banner.svg" alt="Sotaque" width="720"></p>

**Sotaque** é um tutor de idiomas para brasileiros, do A1 ao B2. Você conversa por texto ou áudio, recebe a correção na hora, explicada em português, e revisa o que errou no dia certo.

Seis idiomas, cada um com seu tutor: inglês (Sam), francês (Camille), espanhol (Lucía), italiano (Giulia), chinês (Lin) e árabe (Layla).

## Repositórios

| Repositório | O que é | Stack |
|---|---|---|
| `sotaque-core-api` | Núcleo do app: conta, lições, progresso e revisão espaçada | Django, Django Ninja, allauth, Postgres |
| `sotaque-agents` | Tutoria: conversa, correção, voz e propostas de cartões | FastAPI, Pydantic AI |
| `sotaque-channels` | Gateways do WhatsApp (Cloud API da Meta) e do Telegram | FastAPI |
| `sotaque-app` | App mobile | Expo, React Native |
| `sotaque-design-system` | Marca, tokens, componentes, pixel art e telas de referência | CSS, SVG |

## Como as peças conversam

```
app ──▶ core-api ──▶ agents
WhatsApp/Telegram ──▶ channels ──▶ agents (e, depois, core-api)
```

O `core-api` é dono dos dados do aluno; os agentes só recebem contexto e devolvem propostas.
