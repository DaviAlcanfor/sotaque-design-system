# Padrão dos READMEs

Todo repositório do Sotaque segue o mesmo formato. O topo e o rodapé são gerados por [`build_readmes.py`](build_readmes.py), para ficarem idênticos; só o miolo muda.

## Igual em todos

1. **Topo centralizado:** logo (versão clara no modo escuro do GitHub) com link para o site, nome do repositório, uma frase do que ele é, selos de stack e licença.
2. **Linha "Parte do Sotaque":** os seis repositórios, com o atual em negrito.
3. **Rodapé:** licença (nos repositórios de conteúdo, o aviso de que a marca não entra na MIT; onde houver, o link do NOTICE) e assinatura.

## Miolo por tipo

| Tipo | Repositórios | Seções, nesta ordem |
|---|---|---|
| Serviço | core-api, agents, channels | Sobre · Como se encaixa · Começando · Configuração · Testes e qualidade · Deploy · Documentação |
| App | app | Sobre (com a tabela de telas) · Começando · Configuração · Testes e qualidade · Estrutura · Documentação |
| Conteúdo | design-system, site | Sobre · O que tem aqui · Como usar · (Deploy) |

Seção que não se aplica fica de fora; não deixe seção vazia.

## Regras de texto

- Português do Brasil, frases curtas, sentence case nos títulos, sem emoji nos títulos.
- "Começando" funciona copiando e colando: pré-requisitos, comandos e o endereço que abre no fim.
- "Configuração" é uma tabela de variáveis com o motivo de cada uma; os valores ficam no `.env.example`.
- Links entre repositórios usam a URL completa do GitHub; dentro do repositório, caminho relativo.
- Mudou o comportamento, a rota ou o comando? O README muda no mesmo commit.

## Como gerar

O miolo de cada repositório fica em [`readmes/<repo>.md`](readmes/), sem topo nem rodapé. Edite ali e rode a partir da pasta que contém os clones `sotaque-*`:

```sh
python sotaque-design-system/org/build_readmes.py sotaque-design-system/org/readmes .
```

Repositório novo entra na lista `REPOS` e no dicionário `META` do script.
