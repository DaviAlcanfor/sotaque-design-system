# LanguageChip

Pílula de idioma com a bandeira em círculo e o nome; usada no seletor de idioma e no topo da Home.

- Bandeira: `<span class="sq-lang__code sq-lang__code--flag" role="img" aria-label="FR">` com o SVG 32×32 de `flags/<código>.svg` dentro. Nunca emoji de bandeira (no Windows aparece como "FR").
- País de cada idioma: FR França, EN Reino Unido, ZH China, AR Arábia Saudita, ES Espanha, IT Itália. O nome do idioma vem sempre ao lado, porque o idioma não é o país.
- `is-active` marca o idioma ativo com borda `ink`.
- Os tokens `lang-*` continuam valendo para fundos e destaques do idioma (ex.: avatar do tutor).
