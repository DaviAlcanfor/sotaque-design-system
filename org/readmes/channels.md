## Sobre

Os gateways que levam o Sotaque para o chat. Eles só traduzem formatos: recebem a mensagem do canal, chamam o [sotaque-agents](https://github.com/DaviAlcanfor/sotaque-agents) e devolvem a resposta. Nenhuma lógica pedagógica mora aqui.

| Pasta | Canal | O que faz |
|---|---|---|
| `whatsapp-gateway/` | WhatsApp, pela Cloud API oficial da Meta | Valida a assinatura `X-Hub-Signature-256`, deduplica por `wamid`, formata para o WhatsApp e cai no template aprovado fora da janela de 24h |
| `telegram-gateway/` | Telegram, pela Bot API oficial | Polling local para testar do PC e webhook em produção |

## Como se encaixa

```text
WhatsApp (Meta) ──► whatsapp-gateway ──┐
                                       ├──HTTP──► agents
Telegram        ──► telegram-gateway ──┘
```

## Começando

Pré-requisitos: [uv](https://docs.astral.sh/uv/), Python 3.12+ e o sotaque-agents rodando.

```sh
cd telegram-gateway      # recomendado para começar: sem risco de ban, sem número de telefone
cp ../../sotaque-agents/.env.example .env   # use a seção do gateway
uv sync
uv run python poll_local.py
```

```sh
cd whatsapp-gateway
uv sync
uv run fastapi dev --port 8001
```

## Configuração

| Gateway | Variáveis |
|---|---|
| WhatsApp | `META_ACCESS_TOKEN`, `META_PHONE_NUMBER_ID`, `META_APP_SECRET`, `META_VERIFY_TOKEN`, `META_NUDGE_TEMPLATE`, `ALLOWED_NUMBERS`, `AGENT_API_URL`, `INTERNAL_API_KEY` |
| Telegram | `TELEGRAM_BOT_TOKEN`, `TELEGRAM_WEBHOOK_SECRET`, `ALLOWED_CHAT_IDS`, `AGENT_API_URL`, `INTERNAL_API_KEY` |

O `INTERNAL_API_KEY` é o mesmo do sotaque-agents. Mensagem proativa só vai para quem está na allowlist.

## Testes e qualidade

Em cada pasta:

```sh
uv run pytest
uv run mypy src
uv run ruff check . && uv run ruff format --check .
```

## Deploy

Cada gateway é um app no FastAPI Cloud (`uv run fastapi deploy` dentro da pasta). Depois, registre o webhook: Telegram por `setWebhook`, WhatsApp no painel da Meta em *WhatsApp > Configuration*. Passo a passo em [sotaque-agents/docs/deploy.md](https://github.com/DaviAlcanfor/sotaque-agents/blob/main/docs/deploy.md).

## Documentação

| Documento | Conteúdo |
|---|---|
| [ARCHITECTURE.md (agents)](https://github.com/DaviAlcanfor/sotaque-agents/blob/main/ARCHITECTURE.md) | Contrato HTTP entre gateways e tutor |
| [ADR 0008](https://github.com/DaviAlcanfor/sotaque-agents/blob/main/docs/decisions/0008-whatsapp-cloud-api.md) | Por que a Cloud API oficial da Meta |

O gateway do WhatsApp guarda uma cópia dos modelos de resposta do agents em `agent_client.py`: se o contrato mudar lá, muda aqui no mesmo dia.
