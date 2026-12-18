---
tipo: referência
status: vivo
tags: [referência, ferramentas]
---

# 🛠️ Ferramentas de Modding

← [[00 - Home]] · [[Roadmap]]

Para quando sairmos da fase de ideia. Regras de uso em [[Boas Práticas de Modding]].

## Essenciais
- **Modloader embutido** no jogo desde o GU17; grava log em `Documents/Anno 1800/log/mod-loader.log`.
- **Anno Modding Tools (VS Code)** — autocomplete e validação de XML, análise de ModOps, deploy. https://marketplace.visualstudio.com/items?itemName=JakobHarder.anno-modding-tools
- **RDA Explorer** — extrair `assets.xml` dos arquivos `.rda` do jogo.
- **`~/dev/anno1800-ptbr/tools/rda.py`** — extrator próprio (Linux), já usado para tirar o `assets.xml`. Passo a passo em [[Achados nos Arquivos do Jogo]].
- **a1800.net** — busca de assets e GUIDs online.

## Guias
- Modding Guide da comunidade: https://github.com/anno-mods/modding-guide
  - Tutorial 3: nova cadeia de produção
  - Tutorial de Quests
  - Lua Scripting
  - Infotips (tooltips)
  - GuidRanges (reservar faixa de GUIDs)
- Documentação do modloader: https://jakobharder.github.io/anno-mod-loader

## Mods para estudar
→ [[Mods Open Source de Referência]] (27 repositórios lidos; os 5 mais úteis estão no topo da nota).

## GUIDs
- Faixa de testes pessoais: 2.001.000.000 a 2.001.009.999.
- Faixa segura para mods: 1.337.471.142 a 2.147.483.647.
- Reserva: PR em https://github.com/anno-mods/GuidRanges ou pedido no Discord.

## Comunidade
- Discord **Anno 1800 Modcorner** (canal #in-progress-mods).
- mod.io do Anno 1800: https://mod.io/g/anno-1800

## Helpers
- **[Shared] WhichPlayer Condition** (Serpens66) — checar qual jogador processa o trigger (útil para co-op). https://github.com/Serpens66/Anno-1800-SharedMods-for-Modders-
