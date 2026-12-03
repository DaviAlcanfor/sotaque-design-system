"""Monta o README de cada repositório: topo e rodapé iguais em todos, miolo por repositório.

Uso: build_readmes.py <pasta com os miolos> <pasta dos repositórios>
"""

import sys
from pathlib import Path

GH = "https://github.com/DaviAlcanfor"
RAW = "https://raw.githubusercontent.com/DaviAlcanfor/sotaque-design-system/main/brand"
SITE = "https://davialcanfor.github.io/sotaque-site/"

REPOS = ["core-api", "agents", "channels", "app", "database", "design-system", "site"]


def badge(label: str, color: str, logo: str = "", link: str = "") -> str:
    logo_part = f"?logo={logo}&logoColor=white" if logo else ""
    image = f"![{label}](https://img.shields.io/badge/{label.replace(' ', '_').replace('-', '--')}-{color}{logo_part})"
    return f"[{image}]({link})" if link else image


LICENSE = badge("License MIT", "F4B331", link="LICENSE")
PYTHON = badge("Python 3.12+", "12372F", "python")
TYPED = badge("mypy strict", "12372F")

META = {
    "core-api": ("Núcleo do app: conta, lições, progresso e revisão.", "serviço",
                 [PYTHON, badge("Django", "12372F", "django"), badge("Postgres", "12372F", "postgresql"), TYPED, LICENSE]),
    "agents": ("Tutoria: conversa, correção, voz e cartões, com Pydantic AI.", "serviço",
               [PYTHON, badge("FastAPI", "12372F", "fastapi"), badge("Pydantic AI", "12372F", "pydantic"), TYPED, LICENSE]),
    "channels": ("Gateways do WhatsApp e do Telegram.", "serviço",
                 [badge("Go 1.26", "12372F", "go"), badge("WhatsApp Cloud API", "12372F", "whatsapp"), badge("Telegram Bot API", "12372F", "telegram"), LICENSE]),
    "app": ("App mobile em Kotlin Multiplatform.", "app",
            [badge("Kotlin 2.4", "12372F", "kotlin"), badge("Compose Multiplatform", "12372F", "jetpackcompose"), badge("Android", "12372F", "android"), LICENSE]),
    "database": ("Schema de análise, views, triggers, procedures e dados fictícios para o BI.", "serviço",
                 [badge("PostgreSQL 16", "12372F", "postgresql"), badge("SQL", "12372F"), LICENSE]),
    "design-system": ("Marca, tokens, componentes, pixel art e telas de referência.", "conteúdo",
                      [badge("Tokens", "12372F"), badge("Pixel art", "12372F"), LICENSE]),
    "site": ("Site e landing page.", "conteúdo",
             [badge("HTML e CSS", "12372F", "html5"), badge("GitHub Pages", "12372F", "github", link=SITE), LICENSE]),
}


def header(repo: str) -> str:
    tagline, kind, badges = META[repo]
    ecosystem = " · ".join(f"**{r}**" if r == repo else f"[{r}]({GH}/sotaque-{r})" for r in REPOS)

    return f"""<div align="center">

<a href="{SITE}">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="{RAW}/sotaque-logo-reverse.svg">
    <img src="{RAW}/sotaque-logo.svg" alt="Sotaque" width="260">
  </picture>
</a>

# sotaque-{repo}

**{tagline}**

{' '.join(badges)}

Parte do Sotaque, tutor de idiomas para brasileiros:<br>
{ecosystem}

</div>

---

"""


def footer(repo: str) -> str:
    kind = META[repo][1]
    brand = "" if kind != "conteúdo" else (
        " A marca (nome, logo, Tico, tutores e ilustrações) não entra na licença MIT: todos os direitos reservados."
        " As fontes vêm do Google Fonts (SIL Open Font License)."
    )
    notice = " Avisos de terceiros em [NOTICE.md](NOTICE.md)." if repo in ("agents", "app") else ""

    return f"""
## Licença

Código sob a licença MIT ([LICENSE](LICENSE)).{brand}{notice}

<div align="center">

Feito por [Davi Alcanfor]({GH})

</div>
"""


bodies, repos = Path(sys.argv[1]), Path(sys.argv[2])
for repo in REPOS:
    body = (bodies / f"{repo}.md").read_text(encoding="utf8").strip()
    (repos / f"sotaque-{repo}" / "README.md").write_text(header(repo) + body + "\n" + footer(repo), encoding="utf8")
    print("ok", repo)
