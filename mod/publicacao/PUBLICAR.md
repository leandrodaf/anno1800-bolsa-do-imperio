# Publicação no mod.io

## Estado (18/12/2026)
- **Publicado e público:** https://mod.io/g/anno-1800/m/imperial-exchange (id 6601332, jogo 4169).
- Versão ativa 1.2.0 (arquivo 8629133, enviada pelo Action em 18/12/2026; ofertas disputadas, D39, e aviso de boas-vindas; testada no jogo na versão rápida). A 1.1.1 foi o arquivo 8628813 (correção das ofertas paradas, D40), a 1.1.0 o 8628221 e a 1.0.0 o 8627789.
- Release v1.2.0 no GitHub com o mesmo zip: https://github.com/leandrodaf/anno1800-bolsa-do-imperio/releases/tag/v1.2.0
- O Action envia também a página: descrição de `pagina_modio.html` (gerado de `pagina_modio.md` por `pagina_html.py`) e resumo de `resumo_modio.txt`, a cada versão e no disparo manual.
- Token do mod.io salvo no segredo `MODIO_TOKEN` (environment `mod.io`), restrito a este mod, válido até 18/12/2027.

## Como sai cada versão
Automático, pelo GitHub Action (ver README da raiz, "Releasing a new version"):
tag `vX.Y.Z` → build → release do GitHub → envio do zip ao mod.io como arquivo ativo.

## Uma vez só: o token do mod.io
1. Em https://mod.io/me/access → aba **Personal access tokens**: aceite os API Access Terms ("View & Accept"), dê um nome (por exemplo `GitHub Actions`), escolha **Anno 1800** e clique em **Generate token**. Copie o token: ele só aparece uma vez.
2. Salve no GitHub (o comando pede o valor sem mostrar):

```bash
gh secret set MODIO_TOKEN --env mod.io --repo leandrodaf/anno1800-bolsa-do-imperio
```

3. Para a v1.0.0, que já existe, rode o envio à mão:

```bash
gh workflow run build.yml -f tag=v1.0.0 --repo leandrodaf/anno1800-bolsa-do-imperio
```

O token expira (o mod.io fala em 1 ano). Quando o envio falhar com 401, gere outro e rode o passo 2 de novo.

## Material da página
| Campo | Arquivo |
|---|---|
| Capa | `capa_modio.png` |
| Resumo | `resumo_modio.txt` |
| Descrição | `pagina_modio.md` / `pagina_modio.html` (`python3 mod/tools/pagina_html.py`) |
| Galeria | `galeria/01…10` (`python3 mod/tools/vitrine.py`) |
| Notas de versão | `notas/<tag>.md` |

## Depois de publicar
- Conferir no navegador de mods do jogo se a Bolsa aparece e baixa.
- O PR de GUIDs (anno-mods/GuidRanges) continua aberto: avisar lá que o mod saiu.
