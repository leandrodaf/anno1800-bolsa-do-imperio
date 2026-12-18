---
tipo: sistema
status: rascunho
proposta_em: 2026-12-17
decidida_em: 2026-12-17
tags: [sistema, investimento, monumento, núcleo]
depende_de: ["[[Bolsa do Império (Prédio Central)]]", "[[Ciclo de Mercado]]"]
---

# 💼 Ofertas da Bolsa

← [[00 - Home]] · [[Propostas para as Lacunas]] · [[Bolsa do Império (Prédio Central)]]

> ✅ **Adotada na decisão D7 (2026-12-17).** É a forma de investir do mod. → [[Registro de Decisões]]
> 🧪 **A sonda A rodou em 17/12/2026 e a base funciona no jogo:** custo e prêmio em moedas, mão de obra zero e gatilhos. Os números seguem rascunho. → [[Questões Técnicas em Aberto#Resultado da sonda A]]

## Ideia
O jogador investe **abrindo uma oferta na Bolsa**, do mesmo jeito que abre uma exposição na Feira Mundial: escolhe o setor, escolhe o tamanho do aporte, espera e recebe o resultado. O que ele recebe depende da fase do mercado quando a oferta fecha.

## Base vanilla
Os **eventos de monumento**. A Feira Mundial, o Estádio e o Instituto de Pesquisa usam o mesmo sistema, e o mod new-world-cities já criou categorias próprias com custo em moedas.
→ [[Achados nos Arquivos do Jogo#5. Eventos de monumento]] · [[Mods Open Source de Referência#Monumento em fases e eventos de monumento]]

| Peça do jogo | Vira, na Bolsa |
|---|---|
| Categoria de exposição | **Setor**: Ferrovias, Mineração, Energia, Navegação… |
| Tamanho (modesta / grande / suntuosa) | **Aporte** pequeno / médio / grande |
| Custo em moedas do evento | **Capital aplicado**, preso até o fim |
| Mercadorias de preparação (opcionais) | **Carga** do empreendimento: aço, carvão, ferramentas |
| "Atratividade" da preparação | Qualidade da execução: sobe a faixa de prêmio |
| Tempo de preparação + duração | **Prazo** da oferta (≈ 30 min ⚠️ rascunho) |
| Prêmio por faixa | Retorno base |

## Fluxo
1. Na Bolsa, o jogador abre o painel de eventos (o mesmo da Feira Mundial).
2. Escolhe um setor e um tamanho. O jogo debita as moedas.
3. Opcional: entrega mercadorias do setor para melhorar a faixa de retorno.
4. A oferta corre. O [[Ciclo de Mercado]] continua girando.
5. No fechamento, um trigger soma **bônus** se a fase for a Euforia daquele setor, ou **perda** se for Pânico, e avisa o resultado.
6. O jogador retira o retorno base no prédio, escolhendo a faixa de prêmio que a preparação liberou (é o fluxo do jogo: "Evento concluído"). Testado na v0.1.

## Como o ciclo entra (tudo em XML)
- A fase atual é uma flag (um asset destravado por vez).
- Um trigger por combinação "setor × tamanho × desfecho" verifica:
  - `ConditionMonumentEventActive` (há oferta daquele setor e tamanho ativa);
  - `ConditionUnlocked` (a fase é Euforia do setor, ou Pânico);
  - e executa `ActionAddResource` com um valor **fixo**.
- Como XML não faz conta, os valores vêm de uma tabela pré-calculada. São muitos triggers parecidos: gerar por script.
- Todos com `UsedBySecondParties` = 0, para não rodarem também para cada rival de IA. → [[Rivais na Bolsa]]
- **Visto na sonda A:** o gatilho só enxerga a oferta **em andamento**, não na preparação, e dispara uma vez por partida. O fechamento se alcança com uma espera depois de "oferta em andamento".
- **Montagem da v0.1 (testada):** o fechamento liga uma marca; um gatilho por fase lê essa marca junto com a fase (`ConditionUnlockedList`), paga ou cobra e desliga a marca. O rearme é feito por dois gatilhos que se registram um ao outro: o rearme por tempo falhou. → [[Questões Técnicas em Aberto#Protótipo v0.1 no jogo]]

## Como as eras entram
- A era do jogador é uma flag (a fase mais alta da Bolsa que ele construiu).
- A mesma tabela de bônus e perda tem uma coluna por era: mais certeza, bônus menor. A média é igual em todas (decisão D9). → [[Precisão da Previsão]]
- Cada era destrava um tamanho: pequeno na Era 2, médio na Era 3, grande na Era 4 ⚠️ 50.000 / 200.000 / 1.000.000.
  - **Como (decisão D27):** cada fase do prédio declara as categorias da sua era, com uma, duas ou três ofertas. A trava de oferta não funciona para isso. → [[Registro de Decisões]]
- Cada tamanho é um empreendimento diferente do setor (decisão D15). → [[Catálogo de Empreendimentos]]
- A opção de receita da partida muda a perda e o ganho (decisão D14).

## O que isso resolve de uma vez
- **Como investir** sem tela nova (pilar 1 e regra anti-tédio 4).
- **Capital preso** ([[Questões Técnicas em Aberto#Capital "preso"]]): é o custo do evento.
- **Orçamento de decisões** (regra anti-tédio 2): um evento por vez, ≈ 30 min cada.
- **[[Empreendimentos]]**: a oferta *é* o empreendimento. As expedições deixam de ser necessárias para a v1.
- **Carteira automática** (regra anti-tédio 7): uma categoria "Títulos do Tesouro", com retorno baixo e fixo, que o ciclo não afeta.

## Como o jogador fica sabendo
- Antes: previsão pelo canal da era ([[Fluxo da Informação]]).
- Durante: o painel do monumento já mostra o tempo restante. A partir da [[Era 3 - Telégrafo]], o tooltip mostra fase e previsão.
- Depois: notificação de fechamento com o resultado, na voz do Sr. Whitcombe ([[Personagens]]).

## Passa nos pilares?
- [x] Reaproveita (eventos de monumento)
- [x] Fiel ao século XIX (subscrição de ações de companhias ferroviárias e de mineração)
- [x] Mexe com informação (o retorno depende de prever a fase do fechamento)
- [x] Opcional e silencioso (ninguém é obrigado a abrir oferta)
- [x] Cara de DLC (é o painel de um monumento oficial)

## Riscos e testes
| # | Dúvida | Se der errado… | Sonda A |
|---|---|---|---|
| 1 | Evento de monumento pode dar **moedas** como prêmio? (Vanilla dá itens e influência.) | O trigger de fechamento paga tudo. | ✅ Pode. 6.000 e 9.000 entraram no saldo. |
| 2 | Uma fase **não final** do prédio pode hospedar eventos? (Vanilla: só a final.) | Cada era vira um prédio pronto que é substituído, ou os eventos só existem a partir de certa fase. | ✅ Pode, se a fase usa a tela de ofertas e não tem obra pendente. A melhoria se inicia pelo atalho U e a oferta em andamento passa para a fase seguinte (P21). |
| 3 | O trigger consegue detectar o **momento do fechamento**? | Pagar bônus e perda na virada de fase, enquanto a oferta está ativa. | ✅ Com uma espera igual à duração, depois de "oferta em andamento". |
| 4 | Travar e destravar eventos por trigger funciona com o painel aberto? | Eventos fixos, só os bônus mudam. | ❌ A trava é ignorada: oferta travada aparece e roda. |

→ [[Questões Técnicas em Aberto#Testes no jogo]]

## Alternativas consideradas
- **Prédio-estaleiro com "navios" fictícios** (padrão do Serp): permite comprar e resgatar lotes a qualquer hora, mas mostra notificação de navio e polui as estatísticas. É trabalho em andamento no mod de origem.
- **Popup de decisão** (`A7_QuestDecision`): bom para a "ação opcional por fase" da [[Era 4 - Pregão]], fraco como mecânica principal (não tem prazo nem painel).
- **Expedições**: viáveis, porém caras (slot no mapa-múndi, 5 categorias fixas, sem custo em moedas, exige navio). Ficam para depois da v1.
- **Prédio que rende por manutenção negativa**: não existe no jogo base nem em mod. Descartado até alguém testar.

## O que mudou com a decisão
- [[Empreendimentos]]: de "expedição" para "oferta"; expedições viraram extra futuro.
- [[Catálogo de Empreendimentos]]: saiu "atributos testados"; entrou "setor" e "mercadorias pedidas".
- [[Bolsa do Império (Prédio Central)]]: as fases destravam setores e tamanhos.
- [[Roadmap]]: a primeira oferta entrou no protótipo; expedições foram para depois da v1.

## Ainda em aberto aqui
- Calibrar em jogo os valores de aporte, prazo e retorno ⚠️. → [[Precisão da Previsão]]
- Os textos de cada oferta e o evento de queda da Mineração. → [[Catálogo de Empreendimentos#Em aberto]]
- Contagem de gatilhos de bônus e perda: 6 combinações de era e tamanho × setores × 2 desfechos × 3 receitas. Com os 3 setores da v1 (decisão D24), 108.
- Mão de obra: funciona com exigência zero (T13 passou). Exigir mão de obra cria um cadeado no painel até a ilha ter aquele tanto.
- Bônus e perda: a forma aninhada (oferta em andamento, depois fase certa) pagou na sonda A. Falta ver o caso em que a fase muda **durante** a oferta. → [[Questões Técnicas em Aberto#Resultado da sonda A]]
- Carga: a mercadoria vai de carroça e a que chega atrasada é perdida. O prazo de preparação precisa cobrir a viagem; quantidades abaixo de 10 não contaram.
- Toda oferta precisa do campo `MonumentVariations`, senão nunca começa.
- Passagem de fase (decisão D28): testada inteira. A melhoria tem botão na barra de construção, a fase seguinte pode ficar travada e a passagem pode cobrar materiais.
- Com a D27, cada setor precisa de uma categoria por era. Testado: a mesma oferta pode estar em duas categorias, então a era seguinte repete as ofertas da anterior sem duplicar nada.
- Salvar e carregar com oferta em andamento: testado, a oferta fecha normalmente depois do carregamento.
- A tela de ofertas não mostra texto dinâmico: nome, descrição e retorno de cada oferta são textos fixos.

## Ligações
- [[Ciclo de Mercado]] · [[Precisão da Previsão]] · [[Regras Anti-Tédio]]
