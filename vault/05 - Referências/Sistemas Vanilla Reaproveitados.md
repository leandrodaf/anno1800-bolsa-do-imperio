---
tipo: referência
status: validado-por-pesquisa
tags: [referência, vanilla]
---

# 🧩 Sistemas Vanilla Reaproveitados

← [[00 - Home]] · [[Pilares de Design]] (pilar 1)

O que o Anno 1800 **já tem** e como o mod usa. Tudo vem de pesquisa (dezembro de 2026); a viabilidade técnica de cada um está em [[Questões Técnicas em Aberto]].

## 🥧 Ações de ilhas (jogo base)
- Pizza ao lado do nome da ilha; preço em dinheiro + influência, conforme tamanho e desenvolvimento.
- Cada fatia = 6% do saldo da ilha (5 fatias = 30%). Todas → compra da ilha.
- **Uso no mod:** [[Ações de Ilhas]].
- Fontes: https://steamcommunity.com/app/916440/discussions/0/3767857515019307248 · https://www.gamepressure.com/newsroom/anno-1800-how-to-buy-shares-and-is-it-worth-it/zd5996

## 📈 Mercado do cenário Pride & Peddlers (DLC New World Rising)
- Mercado muda em intervalos irregulares; modificadores a produção, população, comércio.
- Eventos positivos e negativos (ex.: óleo de peixe a 250%; protesto de fazendeiros −50%).
- **Previsão do próximo evento** mostrada ao jogador.
- Tendências parcialmente aleatórias, dependentes do progresso.
- **Uso no mod:** base do [[Ciclo de Mercado]].
- **Atualização 2026-12-17:** por dentro é o sistema `Season`, ligado pelo motor só nos cenários. Serve de modelo, não de peça. → [[Achados nos Arquivos do Jogo#1. Mercado do Pride & Peddlers]]
- Fonte: https://anno-union.com/tag/season-4-en (DevBlog "Pride & Peddlers", 02/12/2022)

## 🌦️ Interface de estações do Seasons of Silver
- Elemento no canto superior direito com estação atual, duração e buffs.
- **Uso no mod:** possível indicador do ciclo (a investigar).
- Fonte: https://anno-union.com/?p=16427

## 📰 Jornal
- Edições com artigos que afetam felicidade, consumo, revoltas e impostos; edições especiais em eventos grandes.
- Mais de 250 artigos possíveis; feito para não repetir.
- Propaganda via influência; uso excessivo gera desconfiança.
- **Uso no mod:** canal principal das [[Era 1 - Boatos|Eras 1]] e [[Era 2 - Boletim Comercial|2]]. Ver [[Manchetes de Jornal]].
- Fontes: https://anno-union.com/2019/01/ · https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/Anno1800

## 🖱️ Tooltips (infotips) moddáveis
- Blocos com condições de visibilidade, texto dinâmico puxado do jogo, comparações.
- Limitação: tooltips de seleção podem mostrar dado antigo; editar tooltip vanilla conflita fácil com outros mods (adicionar é mais seguro).
- **Uso no mod:** o "painel" da [[Bolsa do Império (Prédio Central)|Bolsa]].
- Fonte: https://github.com/anno-mods/modding-guide/blob/main/documentation/infotips.md

## 🧭 Expedições
- Aventura de "escolha seu caminho", com moral, atributos, itens.
- **Uso no mod:** [[Empreendimentos]].
- Fontes: https://anno-union.com/im-going-on-an-adventure/ · https://www.pcgamer.com/anno-1800-expeditions-morale-guide

## 🔬 Instituto de Pesquisa (Land of Lions)
- Monumento de 3 fases, um por jogador, Velho Mundo ou Cape Trelawney.
- **Uso no mod:** modelo do prédio central + [[Era 5 - Análise]].
- Fonte: https://www.anno-union.com/devblog-scholars-and-research

## ⚓ Docklands (contratos)
- Contratos de troca; a taxa exata aparece ao passar o mouse; histórico de trocas.
- **Uso no mod:** modelo de "informação que você vai buscar" e de monumento modular.
- Fontes: https://anno1800.fandom.com/wiki/Export/Import · https://www.anno-union.com/?p=12558

## 🎪 Eventos de monumento (Feira Mundial, Estádio, Instituto)
- Pagar moedas, escolher o tamanho, entregar mercadorias opcionais, esperar, receber prêmio por faixa.
- Três monumentos do jogo base usam; mods já criaram categorias próprias.
- **Uso no mod (proposta):** [[Ofertas da Bolsa]].
- Fonte: [[Achados nos Arquivos do Jogo]] (leitura do `assets.xml`, 17/12/2026)

## 🧪 Lua + Triggers
- Lua pode creditar dinheiro: `ts.Economy.MetaStorage.AddAmount(1010017, valor)`, sem depender da câmera. (A limitação "só com a câmera sobre uma ilha" vale para `ts.Area.Current...`, o estoque da ilha. Corrigido em 2026-12-17.)
- XML puro também credita e debita: `ActionAddResource` com valor negativo, usado pelo próprio jogo.
- Sorteio em XML puro: `ActionExecuteActionByChance` com chance fixa.
- Triggers (`Trigger` + `ConditionEvent` + `ActionExecuteScript`), `ActionResetTrigger` para repetir.
- Em co-op, o script roda para cada jogador humano.
- **Uso no mod:** lógica do [[Ciclo de Mercado]] e pagamentos.
- Fontes: https://anno-mods.github.io/modding-guide/Scripting/basics.html · https://anno-mods.github.io/modding-guide/Scripting/ExecutingScripts.html
