# Organização no GitHub: proposta

Material pronto para quando o monorepo virar uma organização. Nada aqui foi criado no GitHub ainda.

## Repositórios

| Nome | Vem de | Descrição (campo "About") | Tópicos |
|---|---|---|---|
| `.github` | `org/.github/` | Perfil da organização e templates compartilhados | |
| `sotaque-core-api` | `services/core-api/` | Núcleo do app Sotaque: conta, lições, progresso e revisão espaçada. | `django`, `django-ninja`, `allauth`, `postgres`, `railway` |
| `sotaque-agents` | `services/agent-api/` | Tutoria do Sotaque: conversa, correção, voz e propostas de cartões com Pydantic AI. | `pydantic-ai`, `fastapi`, `llm`, `language-learning` |
| `sotaque-channels` | `services/whatsapp-gateway/`, `services/telegram-gateway/` | Gateways do WhatsApp (Cloud API da Meta) e do Telegram para o Sotaque. | `whatsapp-cloud-api`, `telegram-bot`, `fastapi` |
| `sotaque-app` | novo | App mobile do Sotaque. | `expo`, `react-native` |
| `sotaque-design-system` | `docs/design/`, `docs/assets/` | Marca, tokens, componentes, pixel art e telas de referência do Sotaque. | `design-system`, `design-tokens`, `pixel-art` |

Sobre os nomes que você sugeriu:

- `sotaque-core-api`, `sotaque-app` e `sotaque-design-system`: bons, ficam.
- `sotaque-agentic-service`: troquei por `sotaque-agents`, que é mais curto e diz o que tem dentro. `sotaque-tutor` também funciona.
- Faltava um repositório para os gateways. Proponho `sotaque-channels` (WhatsApp e Telegram juntos), porque são pequenos e mudam juntos.
- A landing page pode viver no `sotaque-design-system` até ter código de verdade. Quando tiver, cria-se um `sotaque-site`.

Avatar da organização: `org/avatar.png` (500×500, o monograma "ã"). Banner do perfil: `org/.github/profile/banner.svg`.

## Quando separar

O monorepo tem uma vantagem hoje: um PR muda o contrato dos dois lados (regra do AGENTS.md). Separado, uma mudança de contrato vira dois PRs coordenados. Por isso:

1. Separar quando o `sotaque-app` começar, porque é aí que entra uma segunda linguagem e um ciclo de release próprio.
2. Antes de separar, fixar os contratos em `/v1` e gerar os clientes pelo OpenAPI (o core expõe `/api/v1/openapi.json`; o agent-api, `/openapi.json`).
3. Docs que valem para tudo (decisões, planos, AGENTS.md) vão para o `.github` ou ficam no `sotaque-core-api`. Decidir antes da separação.

## Como separar mantendo o histórico

Com [git filter-repo](https://github.com/newren/git-filter-repo), um clone por repositório novo:

```sh
git clone https://github.com/<você>/sotaque sotaque-core-api
cd sotaque-core-api
git filter-repo --subdirectory-filter services/core-api
git remote add origin https://github.com/<org>/sotaque-core-api
git push -u origin main
```

Para os gateways (duas pastas num repositório só):

```sh
git filter-repo --path services/whatsapp-gateway --path services/telegram-gateway \
  --path-rename services/:
```

Depois de cada separação: configurar os secrets e variáveis de deploy no repositório novo e apontar o Railway e o FastAPI Cloud para ele.
