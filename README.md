# Imperial Exchange (Bolsa do Império): a mod for Anno 1800

![Imperial Exchange](mod/publicacao/capa_modio_1280.jpg)

A stock exchange for Anno 1800. It grows from scaffolding to a golden-domed Trading Floor. You read the forecasts, invest in railways, mines and plantations, ride the Booms, survive the Panics and earn six new specialists. Single-player, no DLC required.

*Uma bolsa de valores para o Anno 1800. Ela cresce dos andaimes até o Pregão de cúpula dourada. Você lê as previsões, investe em ferrovias, minas e plantações, aproveita as Euforias, sobrevive aos Pânicos e ganha seis especialistas novos. Para um jogador, sem DLC.*

- **Version / Versão:** 1.0.0 · [Releases](https://github.com/leandrodaf/anno1800-bolsa-do-imperio/releases) · [mod.io](https://mod.io/g/anno-1800/m/imperial-exchange)
- **Author / Autor:** leandrodaf
- **Credits and rights / Créditos e direitos:** [CREDITOS.md](CREDITOS.md)
- **Mod page text / Texto da página do mod:** [mod/publicacao/pagina_modio.md](mod/publicacao/pagina_modio.md)

## What is in this repository / O que há aqui

| Folder / Pasta | Content / Conteúdo |
|---|---|
| `mod/` | The mod's source: generator (`tools/gera_mod.py`), art sources, 3D model files, publishing material. See [mod/README.md](mod/README.md). / A fonte do mod: gerador, fontes das artes, arquivos do modelo 3D e material de publicação. |
| `vault/` | Design notes, decisions and roadmap (Obsidian vault, in Portuguese). / Notas de desenho, decisões e roadmap (vault do Obsidian, em português). |
| `sondas/` | Throwaway test mods used to answer technical questions in the game. / Mods de teste descartáveis usados para tirar dúvidas técnicas no jogo. |

## Building / Gerar o mod

```bash
python3 mod/tools/arte.py        # art sources -> DDS
python3 mod/tools/gera_mod.py    # writes mod/build/
python3 mod/tools/empacota.py    # checks the build, writes mod/dist/Imperial_Exchange_v<version>.zip
python3 mod/tools/vitrine.py     # cover and gallery for mod.io
```

Needs Python 3.12 and Pillow (`pip install pillow`). The GitHub Action [build.yml](.github/workflows/build.yml) runs the same steps on every change, and a `v*` tag publishes the zip as a GitHub release. / O GitHub Action faz o mesmo a cada mudança; uma tag `v*` publica o zip como release.

Not versioned, because they are generated or raw: `mod/arte/dds/` (run `arte.py`), `mod/build/`, `mod/build-rapido/`, the release zip (`mod/dist/`) and the raw game screenshots behind the gallery (`mod/publicacao/capturas/`, needed only to re-run `vitrine.py`). / Não entram no git, por serem gerados ou brutos: as DDS (rode o `arte.py`), os builds, o zip e as capturas cruas da galeria (só necessárias para rodar o `vitrine.py` de novo).

## Releasing a new version / Lançar uma versão nova

1. Change `VERSAO` in `mod/tools/gera_mod.py` (for example `1.0.1`). / Mude `VERSAO` no gerador.
2. Write the notes in `mod/publicacao/notas/v1.0.1.md`. They become the GitHub release text and the mod.io changelog. / Escreva as notas: viram o texto da release e o changelog do mod.io.
3. Commit, then tag and push / Commit, tag e push:

```bash
git tag -a v1.0.1 -m "Imperial Exchange 1.0.1" && git push origin main v1.0.1
```

The [Build](.github/workflows/build.yml) action then builds the mod, checks that the tag matches `VERSAO`, creates the GitHub release and uploads the same zip to mod.io as the live file. / O Action gera o mod, confere a versão, cria a release e envia o mesmo zip ao mod.io como arquivo ativo.

To send an existing release again (for example, if mod.io was down), run the Build workflow by hand with the `tag` field. / Para reenviar uma release que já existe, rode o workflow Build à mão com o campo `tag`:

```bash
gh workflow run build.yml -f tag=v1.0.0 --repo leandrodaf/anno1800-bolsa-do-imperio
```

The mod.io upload uses the `MODIO_TOKEN` secret of the `mod.io` environment, which only `v*` tags and manual runs on `main` can read. Create a personal access token for Anno 1800 at https://mod.io/me/access (tab Personal access tokens; it expires, renew it when uploads fail with 401) and save it with / O envio usa o segredo `MODIO_TOKEN` do environment `mod.io`, que só tags `v*` e execuções manuais na `main` leem. Crie o token e salve com:

```bash
gh secret set MODIO_TOKEN --env mod.io --repo leandrodaf/anno1800-bolsa-do-imperio
```

## Note / Aviso

Anno 1800 is a trademark of Ubisoft. This is an unofficial fan project, not affiliated with or endorsed by Ubisoft or Blue Byte. The 3D model in `mod/arte/bourse/` belongs to **jje1000** and is here with his permission for this mod only. Read [CREDITOS.md](CREDITOS.md) before reusing anything.

*Anno 1800 é marca da Ubisoft. Este é um projeto de fã, não oficial. O modelo 3D em `mod/arte/bourse/` é do **jje1000** e está aqui com autorização dele só para este mod. Leia [CREDITOS.md](CREDITOS.md) antes de reaproveitar qualquer coisa.*
