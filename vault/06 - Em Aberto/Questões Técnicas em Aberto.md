---
tipo: questões
status: vivo
atualizado: 2026-12-17
tags: [questões, técnico, risco]
---

# ❓ Questões Técnicas em Aberto

← [[00 - Home]] · [[Roadmap]]

As 7 questões originais, com o que a investigação de 17/12/2026 respondeu. Evidência em [[Achados nos Arquivos do Jogo]] (arquivos do jogo) e [[Mods Open Source de Referência]] (código de mods).

> ⚠️ Na tabela abaixo, "respondida" quer dizer **respondida por leitura**. As três sondas rodaram no jogo em 17/12/2026: ver [[#Testes no jogo]], [[#Resultado da sonda A]] e [[#Resultado das sondas B e C]].

| # | Questão | Risco antes | Situação | Risco agora |
|---|---|---|---|---|
| 1 | Mercado do Pride & Peddlers fora do cenário | 🔴 alto | Respondida: não portar, recriar | 🟡 baixo |
| 2 | Artigos de jornal customizados | 🟠 médio | Respondida: mods já fazem | 🟢 |
| 3 | Expedições customizadas | 🟠 médio | Respondida: viável, mas caro | 🟠 médio |
| 4 | Tooltips dinâmicos | 🟡 baixo | Respondida: mods já fazem | 🟢 |
| 5 | Pizza de ações editável | 🟡 baixo | Respondida: editável, mas estática | 🟢 |
| 6 | Aleatoriedade e multiplayer | 🟠 médio | Sorteio resolvido; multiplayer despriorizado em 2026-12-17, a pedido do Leandro | 🟢 baixo para a v1 |
| 7 | Capital "preso" | 🟡 baixo | Respondida (decisão D7) | 🟢 |

---

## Mercado do Pride & Peddlers fora do cenário
- **Pergunta:** os eventos de mercado do cenário são assets (buffs + triggers) que dá para ativar no modo livre? Existe a previsão como dado?
- **Resposta:** são assets, mas de um sistema próprio (`Season` / `SeasonPool` / `SeasonFeature`), não triggers. A previsão existe como dado (`[Season NextSeasonName]`). O motor liga esse sistema pelo tipo de cenário; não há interruptor em XML e nenhum mod conseguiu usá-lo no modo livre.
- **Caminho:** recriar com timer + flags + contador, como o mod New Horizons faz. → [[Propostas para as Lacunas#5. Como montar o ciclo]]
- **Ainda vale um teste rápido:** adicionar uma `SeasonFeature` própria no modo livre e ver se algo acontece. Expectativa baixa.
- Liga com: [[Ciclo de Mercado]]

## Artigos de jornal customizados
- **Pergunta:** os 250+ artigos são assets? Dá para adicionar artigos e disparar por trigger?
- **Resposta:** sim e sim. São 355 `NewspaperArticle` e 84 de edição especial. Três formas de disparo já usadas por mods: edição especial forçada (`ActionForceNewspaper`), artigo enfileirado por Lua, artigo pendurado nos trackers do jogo.
- **Atenção:** edições normais saem a cada 30–120 min e levam 3 artigos. → [[Propostas para as Lacunas#6. Entrega do Boletim]]
- Liga com: [[Manchetes de Jornal]], [[Fluxo da Informação]]

## Expedições customizadas
- **Pergunta:** eventos e decisões de expedição são definidos no `assets.xml`? Dá para criar uma expedição nova com eventos próprios?
- **Resposta:** sim. O New Horizons tem expedições inteiras (1376 linhas de XML).
- **Custos:** slot novo + marcador no mapa-múndi; só 5 categorias fixas (`Archeological`, `Botanical`, `Discovery`, `PirateHunt`, `RescueMission`); não há custo em moedas; precisa de navio.
- **Caminho (decisão D7):** [[Ofertas da Bolsa]] cobre o papel dos empreendimentos; expedições ficam para depois da v1.
- Liga com: [[Empreendimentos]]

## Tooltips dinâmicos
- **Pergunta:** o tooltip consegue mostrar a fase atual (guardada num buff, item ou unlock)?
- **Resposta:** sim. Bloco visível por flag (`[Unlock IsUnlocked(GUID)]`) e número lido de um contador (`[Economy MetaStorage StorageAmount(GUID)]`). Dado guardado só em Lua continua ilegível, e nem persiste no save.
- **Formato:** `data/infotips/export.bin.xml` com ModOps.
- Liga com: [[Bolsa do Império (Prédio Central)]]

## Pizza de ações editável
- **Pergunta:** os 6% por fatia são um valor no `assets.xml`?
- **Resposta:** sim, `ShareIncomeTaxFactor` = 0.3 no asset 140986 (30% para as 5 fatias). Um mod pode mudar, mas o valor vale para a partida inteira: nenhum trigger o altera durante o jogo.
- **Caminho:** só adicionar informação. → [[Propostas para as Lacunas#8. Ações de ilhas]]
- Liga com: [[Ações de Ilhas]]

## Aleatoriedade e multiplayer
- **Sorteio:** resolvido em XML puro com `ActionExecuteActionByChance` e chance fixa (`FloatValue`). Sem Lua.
- **Multiplayer (⏸️ despriorizado em 2026-12-17, a pedido do Leandro):** triggers e flags são por jogador, então cada empresa sortearia sua própria fase. Co-op é tratável com os helpers do Serp; fase única entre empresas rivais não tem mecanismo comprovado.
- **Correção:** "dinheiro via Lua só cai com a câmera sobre uma ilha" vale para o estoque da ilha. O dinheiro do jogador (`MetaStorage`) não depende da câmera. E o débito e o crédito funcionam por XML (`ActionAddResource`), sem Lua.
- **Em co-op, Lua roda uma vez por parceiro:** crédito de 100 vira 200. Mais um motivo para manter a lógica em XML.
- **Gatilhos também rodam para a IA:** o padrão do jogo é `UsedBySecondParties` = 1. Todo gatilho do mod precisa declarar 0, senão cada rival roda o seu próprio ciclo. → [[Rivais na Bolsa#Cuidado técnico que vale para o mod inteiro]]
- Ver helpers em [[Ferramentas de Modding]].
- Liga com: [[Precisão da Previsão]]

## Capital "preso"
- **Pergunta:** como representar dinheiro aplicado?
- **Resposta (decisão D7):** o custo em moedas de um evento de monumento. O jogo debita na abertura e o retorno vem no fechamento. → [[Ofertas da Bolsa]]
- Para mostrar "capital aplicado" no tooltip: um contador (produto oculto) em unidades de 1.000 moedas. Há um teto relatado de 100.000 por produto.
- **Descartado por enquanto:** manutenção negativa em moedas (não existe no jogo nem em mod).
- Liga com: [[Regras Anti-Tédio]] (regra 7, carteira automática)

---

## Testes no jogo
O que a leitura não resolve. Ordem sugerida: do que mais destrava para o que menos.

| # | Teste | Destrava | Se falhar | Resultado |
|---|---|---|---|---|
| T1 | Monumento próprio com evento que custa moedas e **paga moedas** como prêmio | [[Ofertas da Bolsa]] | Trigger de fechamento paga | ✅ passou |
| T2 | Evento hospedado numa fase **não final** do monumento | Fases da Bolsa por era | Prédios separados por era | ✅ passou na segunda rodada: fase pronta com fase seguinte hospeda ofertas; fase com obra pendente não |
| T3 | Ciclo com timer + sorteio + flags **sobrevive a salvar e carregar** | [[Ciclo de Mercado]] | Contador de minutos em produto oculto | ✅ passou: marcas, contadores, tique e temporizador longo continuam de onde pararam |
| T4 | Bônus e perda por trigger com `ConditionMonumentEventActive` + flag de fase | Ligação ciclo ↔ oferta | Pagar só na virada de fase | ✅ passou, com rearme |
| T5 | `ActionForceNewspaper` com `OpenNewspaperUI` = 0 publica em silêncio? | Edição especial sem interromper (D13, revista pela D29) | A edição abre a tela a cada virada | 🟠 a edição especial sempre abre a tela; sem interromper há a notificação lateral e o artigo no jornal normal, os dois testados |
| T6 | Tooltip do prédio lendo flag e contador | Painel da Bolsa | Texto fixo por fase | ✅ passou no tooltip do menu de construção e no título do painel; a tela de ofertas não mostra texto dinâmico; o jogo não tem tooltip sobre prédio no mapa |
| T7 | Teto de 100.000 num produto-contador | "Capital aplicado" no tooltip | Unidades maiores | ✅ respondido: o teto existe; usar milhares |
| T8 | `ActionExecuteActionByChance` dá o mesmo resultado nos dois clientes em multiplayer | Multiplayer depois da v1 (D16) | Segue só para um jogador | ⏸️ despriorizado em 2026-12-17, a pedido do Leandro |
| T12 | Tooltip mostra dados de outro participante | Setor e ranking dos rivais no tooltip | Só no jornal | 🟠 só o nome; os dados do rival ficam em marcas do próprio jogador |
| T13 | Evento de monumento funciona com mão de obra zero ou bem baixa | Oferta pequena barata na Era 2 | Exigir uma mão de obra pequena | ✅ passou |

T9, T10 e T11 saíram: eram da ideia de dar dinheiro à IA, descartada na decisão D21. T8 (multiplayer) não bloqueia a v1 (D16) e está despriorizado: multiplayer e co-op ficam parados até segunda ordem.

Como rodar: três mods de sonda, com a do monumento primeiro.

## Sondas
> ✅ **Decisão D26 (2026-12-17):** código de teste descartável está liberado.

Ficam em `sondas/`, ao lado do vault. O conteúdo de cada sonda e o resultado completo estão em `sondas/README.md`. Regras seguidas: [[Boas Práticas de Modding]].

| Sonda | Situação | Responde |
|---|---|---|
| **A. Monumento e ofertas** | **rodou em 17/12/2026** (6 versões, 6 partidas novas, três rodadas) | T1, T2, T4, T13, a trava de ofertas, D27 e D28 |
| **B. Ciclo** | **rodou em 17/12/2026** | T3, T7 |
| **C. Jornal e tooltip** | **rodou em 17/12/2026** (4 versões, duas rodadas) | T5, T6, T12 |

### Resultado da sonda A
Jogo 18.4.1412158, modo livre, partidas novas só para o teste. O Claude rodou o jogo pelo terminal; cada item abaixo foi visto na tela ou no saldo.

**Confirmado**
- **Prédio próprio com ofertas.** Construído direto do menu (moldes `Monument` e `MonumentColony`) ou por fases de obra, ele mostra "Abrir ofertas" e abre o painel de eventos da Feira Mundial com as nossas categorias. Sem eletricidade. Dá para ter mais de um na ilha.
- **T1, custo e prêmio em moedas.** O custo é debitado ao confirmar. O prêmio em moedas entra no saldo quando o jogador recolhe: 6.000 e 9.000, conforme a faixa.
- **T13, mão de obra zero.** A oferta roda sem exigir trabalhadores.
- **T4, gatilhos.** "Oferta em andamento" pagou na hora; a espera de 30 s depois dela pagou; "oferta em andamento e marca ligada" pagou; o débito debitou; o temporizador solto pagou com 1 minuto.
- **Rearme.** Com `ResetTrigger` por tempo, o gatilho pagou de novo na segunda rodada da mesma oferta.
- **Fases de obra.** A cadeia de três prédios usa a tela de monumento do jogo: requisitos, "Iniciar fase", "Concluir fase".

**Derrubado ou diferente do esperado**
- **Sem `MonumentVariations` a oferta nunca começa:** fica em "Tempo de preparação" com o relógio parado. Dos campos testados em separado, só esse faz diferença.
- **A trava não segura uma oferta.** Uma oferta marcada como sempre travada apareceu liberada e rodou até o fim.
- **O painel mostra só três ofertas por categoria.** A quarta nunca aparece.
- **T2: uma fase em obra não dá acesso às ofertas,** mesmo declarando categorias. O painel só mostra a obra.
- **"Oferta ativa" só vale com a oferta em andamento,** não na preparação. Sem rearme, o gatilho dispara uma vez por partida.
- **Oferta herdada de um evento do jogo** (`BaseAssetGUID`) não apareceu no painel. Causa não investigada.

**Comportamentos novos**
- **Cadeado por mão de obra:** a oferta que exige 10 trabalhadores aparece com cadeado ("pré-requisito de desbloqueio 3/10") até a ilha ter esse tanto. A mão de obra não é descontada.
- **Sem mercadoria declarada, não há preparação:** a oferta entra em andamento na hora.
- **Mercadoria vai de carroça.** O estoque é debitado quando a carroça sai. Perto do armazém, os 10 de madeira chegaram em uns 25 s, a preparação acabou antes do prazo e a oferta rodou na faixa máxima. Longe, a carroça não chegou em 60 s: a madeira saiu do estoque e a oferta rodou na faixa 100 de 400.
- **Quantidades de 1 a 5** aparecem como "0/0" e não contam. Com 10 funcionou.
- **Prêmio:** cinco baús; o jogador escolhe um dos liberados. O prêmio espera ser recolhido e o prédio não aceita outra oferta antes disso.
- **Cancelar** na preparação não devolve o custo.
- **Eletricidade obrigatória** só mostra o aviso "Falta eletricidade": a oferta começou e o relógio andou mesmo assim.
- **Conquistas continuam ligadas com mods.** Um gatilho de +100.000 liberou a conquista "Gold Digger" do Ubisoft Connect na conta do Leandro.

**Segunda rodada: P20 e P21** (versão 0.5.0)
- **Cada prédio mostra só as categorias que declara,** e uma categoria pode ter uma, duas ou três ofertas. Um prédio de teste mostrou só a categoria "era 1", com uma oferta; depois de virar a fase seguinte, só a "era 2", com duas.
- **T2 passou, com uma condição.** Uma fase que tem fase seguinte hospeda ofertas e elas rodam até o fim, desde que o prédio use a tela de ofertas (`GUIType` `MonumentEvent`). Com a tela de obra (`Monument`), a mesma fase mostra só a obra.
- **A passagem de fase funciona a partir da tela de ofertas.** Com o prédio selecionado, o atalho de melhoria (U) inicia a fase: 5 minutos, o padrão do jogo quando não há materiais, com estrada até um armazém. No fim aparece "Pronto para finalizar" e U de novo troca o prédio pela fase seguinte.
- **A oferta passa junto.** Uma oferta encerrada, com o prêmio a recolher, continuou no prédio novo. Uma oferta em andamento na hora da troca continuou correndo e fechou normalmente.
- **Atenção:** a tela de ofertas não tem botão de melhoria. Só o atalho foi testado; o botão do modo de melhoria da barra de construção, não.
- Sem estrada, a oferta rodou, mas a faixa ficou em 300 de 400 (visto uma vez).

**Terceira rodada: o que faltava** (versão 0.6.0)
- **Fase seguinte travada segura a melhoria.** Com a fase seguinte travada, a melhoria não começa e as ofertas rodam normalmente. Quando um gatilho destrava, sai o aviso "Novos edifícios foram desbloqueados" e a melhoria começa (não esperei essa fase terminar).
- **Dá para cobrar materiais e mão de obra na passagem de fase.** O prédio com obra declarada e tela de ofertas pediu a mão de obra, terminou a fase e virou a fase seguinte. O consumo de madeira não foi medido.
- **A melhoria tem botão:** a ferramenta "Melhorar" da barra de construção, ao lado de "Demolir". É o mesmo que o atalho U. Quando a fase fica pronta, o jogo avisa ("Uma fase da construção de ... foi concluída").
- **Salvar e carregar com oferta em andamento:** fechei o jogo com duas ofertas correndo; depois de carregar, as duas fecharam normalmente.
- **A mesma oferta em duas categorias** funciona. Cada era pode repetir as ofertas da era anterior.
- **A mesma oferta em dois prédios:** as duas correm; o gatilho "oferta em andamento" paga só na primeira, enquanto não rearma.

**Sem resposta ainda**
- Prédio com eletricidade ligada de verdade. Não bloqueia: a eletricidade obrigatória só mostra um aviso e não impede a oferta.

### Resultado das sondas B e C
Mesma partida da terceira rodada. Tempos comprimidos: um tique de 10 segundos faz o papel de um minuto do ciclo.

**Sonda B, ciclo**
- **T3 passou.** Depois de salvar, fechar o jogo e carregar, marcas de fase, contadores e tique repetitivo seguiram de onde estavam. Um temporizador de 10 minutos, salvo aos 8 e pouco, disparou na hora certa: o tempo decorrido fica no save.
- **T7: o teto de 100.000 existe.** O contador recebeu 60.000 + 60.000 + 900.000 e parou em 100.000.
- **Todas as peças do ciclo funcionam:** tique repetitivo, contador em produto global oculto, condição "contador em zero", sorteio de chance fixa, travar e destravar marcas, um gatilho registrando outro.
- **Defeito achado e corrigido:** um gatilho registrado no mesmo instante em que o contador é somado ainda lê o valor antigo, e cada fim de fase trocava de fase três vezes seguidas. Armando o gatilho de fim de fase 12 segundos depois da troca, o ciclo passou a trocar uma fase por vez.
- **Gatilhos novos entram em save antigo:** o ciclo corrigido foi acrescentado ao mod depois do save e começou a rodar ao carregar.

**Sonda C, jornal e tooltip**
- **T6 passou.** Um bloco nosso no tooltip do menu de construção, só para o nosso prédio, lê contador, mostra linhas conforme a marca ligada e troca número por texto.
- **Texto dinâmico funciona** nesse tooltip, no título do painel do prédio (o nome dele) e na manchete do jornal, ao vivo. **Não funciona** no rótulo do botão "Abrir ofertas" nem em nenhum texto da tela de ofertas: ali a expressão aparece crua.
- **T5: a forma prevista falhou.** Com `OpenNewspaperUI` = 0 e tipo `SpecialEdition`, a edição abriu a tela do mesmo jeito. Sem nenhuma das duas opções, o gatilho rodou e nada abriu, mas não saiu aviso e não achei onde reabrir a edição.
- **T12: só o nome.** O tooltip lê o nome de outro participante. A pontuação de outro participante veio vazia, e a API de texto não tem como ler marca ou contador de outro.

**Quarta rodada: jornal sem tela e tooltip no mapa** (sonda C 0.3.0 e 0.4.0, partida nova, jornal normal acelerado para 2 a 2,5 minutos)
- **Notificação lateral funciona:** não interrompe, soma no sino, fica na lista de notificações e lê marcas e contadores.
- **Artigo nosso no jornal normal funciona:** um `NewspaperArticle` comum, posto na fila por `ActionQueueNewspaperArticle`, saiu como manchete da edição normal seguinte.
- **O jornal normal não interrompe:** o Editor aparece num cartão no canto da tela; quem ignora tem a edição publicada sozinha. Todas as edições ficam na aba "Arquivos".
- **Artigo de edição especial só sai em edição especial**, que sempre abre a tela. Forçado sem opções ou posto na fila, ele não apareceu em sete edições.
- **O jogo não tem tooltip sobre prédio no mapa:** passar o mouse só realça o contorno, no nosso prédio e no porto.
- **O texto dinâmico é sempre o de agora:** na notificação antiga e na edição arquivada os números continuam mudando.

**Artigo que entra sozinho no jornal: resolvido** (sonda C 0.5.0)
- No jogo, a condição do próprio artigo não publica nada. Quem empurra os artigos são os **rastreadores de notícia**, e dois aceitam itens nossos por ModOp.
- **Rastreador de marca** (`UnlockNewsTracker`, asset 140093): "marca destravada → artigo". Os artigos de fase do ciclo de teste saíram em cinco edições seguidas, e a mesma fase voltou a sair a cada novo destravamento. Funcionou num save antigo.
- **Rastreador de obra** (`ObjectBuildNewsTracker`, asset 140099): "prédio construído → artigo". Saiu na edição seguinte à construção.
- Sem gatilho nosso no meio: o ciclo só destrava a marca da fase, como já faz, e o jornal cuida do resto.

### O que isso muda no desenho
- **A D7 fica de pé.** Custo, prêmio em moedas, mão de obra zero e gatilhos funcionam. → [[Ofertas da Bolsa]]
- **Três ofertas por categoria** casa com pequeno, médio e grande.
- **Bônus e perda:** o fechamento se alcança com a espera depois de "oferta em andamento". O rearme por tempo falhou no protótipo; o que vale é o par de gatilhos que se registram (ver abaixo).
- **Prazo:** com carga, a preparação precisa cobrir a viagem da carroça, e carga atrasada é perdida. Sem carga, o prazo é só a duração.
- **Tamanho por era (decisão D27):** a trava de oferta não serve; cada fase do prédio declara as categorias da sua era, com uma, duas ou três ofertas. Testado. → [[Registro de Decisões]]
- **Fases da Bolsa (decisão D28):** uma cadeia de fases em que cada uma usa a tela de ofertas. As ofertas seguem disponíveis durante a melhoria e passam para a fase seguinte. As três ressalvas foram testadas e passaram: a melhoria tem botão na barra de construção, a fase seguinte pode ficar travada até a era certa e a passagem pode cobrar materiais e mão de obra.
- **Ciclo (D12):** fica de pé. Duas regras de montagem: armar o gatilho de fim de fase alguns segundos depois da troca, e nunca deixar um contador passar de 100.000.
- **Capital aplicado no tooltip:** contar em milhares, por causa do teto de 100.000.
- **Onde mostrar a fase do mercado:** no título do painel da Bolsa, no tooltip do menu de construção, numa notificação lateral e no jornal. A tela de ofertas não mostra texto dinâmico e o jogo não tem tooltip sobre prédio no mapa.
- **Virada de fase (decisão D29, que revisa a D13):** a edição especial sempre abre a tela e ficou só para a entrada no Pânico. Nas demais viradas, valem os dois canais que não interrompem, ambos testados: a **notificação lateral** (na hora) e um **artigo no jornal normal** (na edição seguinte, que no jogo demora de 30 a 90 minutos, mais que uma fase do mercado).
- **Artigo de registro da virada (D29):** sai pelo rastreador de marca, sem gatilho extra. A inauguração de cada fase da Bolsa pode sair pelo rastreador de obra.
- **Notícia com texto fixo:** como o texto dinâmico mostra sempre o valor de agora, cada fase do mercado precisa do seu próprio artigo e da sua própria notificação, com texto fixo.
- **Rivais no tooltip:** só o nome vem do jogo. Setor e posição de cada rival precisam ficar em marcas e contadores do próprio jogador.
- **Crédito por gatilho conta para conquistas** de moedas. Vale lembrar ao calibrar bônus altos.

## Protótipo v0.1 no jogo
Testado em 17/12/2026 com a versão rápida do mod (tempos curtos), numa partida de teste com casas e mercado. Código em `mod/` (fora do vault).

**Funcionou**
- **Prédio:** o Escritório de Corretagem aparece no menu, constrói, cobra o custo e abre a tela de ofertas com o setor Ferrovias e a oferta Linha Férrea Costeira.
- **Ciclo:** começa quando o prédio fica pronto e passou várias vezes por Calmaria → Euforia → Pânico → Calmaria e pelo caminho Euforia → Calmaria. Sobreviveu a fechar o jogo e carregar.
- **Boletim:** a notificação lateral sai na hora de cada virada, com a previsão. Uma previsão de Pânico acertou e outra errou, como deve ser.
- **Jornal:** os três artigos de fase saíram sozinhos em edições seguidas, pelo rastreador de marca. A edição especial abriu na entrada no Pânico.
- **Fechamento:** a condição de duas marcas ao mesmo tempo (`ConditionUnlockedList`: "a oferta fechou" e a fase) funciona como condição de gatilho. A oferta que fechou na Calmaria avisou sem mexer no saldo; a que fechou na Euforia pagou os 10.000 de bônus.
- **Textos:** o pacote em português, como submod com `Group Condition="#traducao-ptbr-completa"`, trocou todos os textos. O carregador lê o submod sem aviso.

**Corrigido no caminho**
- **Rearme por tempo falhou.** O `ResetTrigger` com temporizador conta a partir do fim do gatilho (subgatilhos incluídos). Uma oferta aberta logo depois da anterior ficou sem detecção. Troca: o gatilho de fechamento não tem rearme; ao fechar, registra um segundo gatilho que, 5 s depois, registra o primeiro de novo. Testado: detecta a oferta seguinte e não gera fechamento falso com o retorno ainda por retirar.
- **O retorno não cai sozinho.** No fim da oferta, o jogo mostra "Evento concluído" e o jogador escolhe a faixa de prêmio para receber as moedas, como na Feira Mundial. O bônus ou a perda da fase é pago no fechamento, pelo gatilho.
- **A preparação começa com 100 de atratividade.** Uma faixa que pede 100 já vem liberada. As faixas extras pedem 200, 300 e 400.
- **O molde de monumento traz a descrição da Feira Mundial** no menu de construção (`InfoDescription` 100027). Declarar a própria.

**Não observado**
- **Fechamento no Pânico** (perda de 19.000): nenhuma oferta fechou dentro de um Pânico. A montagem é a mesma do fechamento na Euforia; a marca do Pânico funciona (artigo e edição especial saíram) e o débito por gatilho já foi testado na sonda B.

**Fica para a v0.2** (resolvido na v0.2, ver abaixo)
- **Textos fixos da Feira Mundial na tela de ofertas:** "Selecione o tema da sua exposição", "Maior ganho com exposições", "Alguns expositores compraram presentes para você…". Vêm da interface, não dos nossos assets.
- **Ícone da notificação:** o ícone emprestado é de um campo de flores.

## Protótipo v0.2 no jogo
Testado em 17/12/2026 com a versão rápida, na partida de teste "Sonda Bolsa 6" (só Camponeses). Plano em [[Plano da v0.2]]; código em `mod/`.

**Funcionou**
- **Fases da Bolsa:** a Sala do Telégrafo foi liberada com aviso e a melhoria correu pelo atalho U com o prédio selecionado: 5 minutos sem materiais, "Pronto para finalizar", U de novo. O mesmo do Telégrafo para o Pregão. Cada fase abre a tela de ofertas com as suas: Pequena; Pequena e Média; Pequena, Média e Grande.
- **Ciclo e fechamento depois da melhoria:** seguiram sem falha. A marca de era pelo `ObjectBuilt` da fase nova funciona, e só um bloco de era aparece por vez no tooltip.
- **Textos próprios na tela de ofertas** (`EventUITexts` dentro de `<Monument>`): "Escolha o setor", "Escolha o tamanho da subscrição", "Confiança do mercado", "Os livros estão fechados e o seu retorno está pronto para ser retirado".
- **Painel:** a linha de baixo do título mostra o texto dinâmico: "Mercado: Pânico (curta)", "Mercado: Euforia das Ferrovias, faltam 36 min". Na versão rápida, cada "min" é um tique de 5 s.
- **Tooltip do menu:** mercado, duração (faixa na era 3, minutos na era 4), próxima fase prevista, confiança (85% e 95%) e dividendos de ações de ilhas (0 na partida de teste).
- **Previsão:** as previsões de 85% e 95% observadas acertaram (poucas vezes; não é estatística).
- **Fechamento no Pânico:** a Média perdeu 7.600 (valor da versão rápida). Era a pendência da v0.1.
- **Fechamento na Euforia, era 4:** Grande +600, Média +400, Pequena +1.000 (valores da versão rápida). Na Calmaria, sem ajuste. Em oito fechamentos, nenhum pagamento saiu em dobro.
- **Jornal e notificações:** ícone de jornal (500894) nas notificações; edição especial "PÂNICO! ESTOURA A BOLHA DOS TRILHOS".
- **Rivais:** fala na virada ("O Pânico apanhou Willie Wibblesock com a gaveta cheia de títulos ferroviários…").

**Corrigido no caminho**
- **O `MonumentHeadline` não aparece** no painel nem na tela de ofertas, que mostram o nome do prédio. O texto dinâmico foi para `BuildingCategoryName`, a linha de baixo do título. O nome em si fica fixo, porque também aparece na tela de ofertas.
- **Ações do gatilho principal de um gatilho com subgatilho não rodaram de forma confiável.** O detector de fechamento ligava uma marca de "oferta em andamento" no gatilho principal e a desligava no subgatilho. Com avisos de depuração, a detecção não avisou nenhuma vez, enquanto o subgatilho (fechamento e pagamento) e o rearme avisaram. A marca não ligou na detecção; numa sessão anterior, ficou ligada sem explicação. Um contador somado no gatilho principal e subtraído no subgatilho mostrou valores sem sentido. Saída: o "capital aplicado" saiu do tooltip, e toda ação fica no subgatilho. O pagamento nunca dependeu do gatilho principal.

**Não verificado**
- **Efeito leve (D11):** a ilha de teste não tem Trabalhadores nem Investidores. Uma serraria posta como alvo de teste na versão rápida ficou sem mão de obra, e a produtividade mostra só "Sem produção". Testar numa partida com indústria pesada ou com Investidores. ✅ **Verificado em 18/12/2026** no modo criativo, que produz sem mão de obra: +5% na Euforia e −5 de felicidade no Pânico → [[Plano da v1.1#Efeito leve (D11): verificado em 18/12/2026]].
- **Versão normal:** liberação por população e usina, obras com materiais e mão de obra.
- Na versão rápida, os textos de fechamento citam os valores da versão normal ("20.000 moedas extras pagas", enquanto o pagamento foi de 600). É esperado.

Captura: `mod/teste-v02-pregao.jpg` (fora do vault).

## Protótipo v0.3 no jogo
Testado em 17/12/2026 com a versão rápida, na partida "Sonda Bolsa 6", que vinha da v0.2 com o Pregão pronto. Plano em [[Plano da v0.3]]; código em `mod/`.

**Funcionou:**
- O ciclo novo começou sozinho no save da v0.2. Ele começa pela marca de era, uma vez só, com um contador que confere.
- O Pregão mostra quatro categorias (Ferrovias, Mineração, Plantações, Títulos do Tesouro), cada uma com o seu fundo e as mercadorias do seu setor.
- O Tesouro sem mercadorias abre sem preparação, com a confiança já em 400, e paga o retorno fixo uma vez.
- Euforia setorial: aviso do setor na Calmaria, linha "Próxima Euforia prevista" no tooltip, "Euforia das Plantações" e "Pânico nas Ferrovias" no painel e nos avisos, e edição especial do setor. Três previsões de setor, três acertos (95% no Pregão).
- Troca de setor de uma Calmaria para a seguinte: Plantações → Ferrovias, com o código da fase certo no painel.
- Fechamentos: bônus no setor em alta (+200), perda no Pânico do setor (−3.800) e retorno base com outro setor agitado. Os pagamentos esperam a marca do setor, que liga alguns segundos depois da virada.
- Pedido e resposta (um gatilho geral liga um pedido; um gatilho por setor responde) funcionou na Calmaria, na Euforia e no Pânico.

**Corrigido no caminho:**
- Uma oferta com **uma faixa de prêmio só** conclui sem mostrar recompensa, e o prédio fica preso nela. O Tesouro passou a usar o mesmo prêmio nas quatro faixas. Depois da correção, o jogo pagou o prêmio novo e também o da oferta travada (efeito só desse save).
- A versão rápida passou a usar valores pequenos (aportes de 5.000, 10.000 e 15.000), porque a partida de teste não tem dinheiro.

**Não verificado:** o efeito leve (a ilha de teste não tem as indústrias dos setores) e a versão normal. (O efeito leve foi verificado na v1.1.)

**Observado:** as notificações da v0.2 guardadas no save aparecem em branco na lista, porque os textos mudaram de GUID. As novas aparecem com texto.

## Relato do mod.io: ofertas paradas na versão normal (1.1.1)
Em 18/12/2026, um jogador (etsubmariner13) contou que, com o Escritório de Corretagem, apareceu "Construction was paused" e as mercadorias de uma oferta nunca saíram dos armazéns, mesmo com três por perto. A partida dele já tinha passado dos Investidores.

**Hipótese (não confirmada no jogo):**
- Até a 1.1.0, as fases 1 e 2 da versão normal declaravam a obra da fase seguinte: insumos (`FactoryInputs`) e uma manutenção de 200 Artesãos ou Engenheiros, com desligamento abaixo de 40%.
- No jogo base, nenhuma fase de monumento tem obra e eventos juntos. Na Feira Mundial, as exposições só existem na fase pronta, sem insumos nem manutenção.
- O jogo tem os textos "Construction paused" (163011) e "The World's Fair is on hold or shut down, and preparations for the event cannot proceed" (9863). Com o prédio pausado ou desligado, a preparação da oferta para.
- Todos os testes usaram a versão rápida, que não tem obra (`obra_1_2` e `obra_2_3` = None). A versão normal nunca foi testada no jogo.

**Correção (D40):** a versão normal passa a usar a passagem da versão rápida, sem obra: a fase seguinte libera na era certa e a melhoria leva 5 minutos, sem material. Nenhum GUID muda.

**Teste de 18/12/2026 (parcial):** com um build de teste de preparação de 300 s, sem obra, a carroça entregou madeira na Bolsa em cerca de 80 s. O rótulo "Construção pausada" aparece sobre o prédio também sem obra: é o rótulo normal do jogo para uma fase com melhoria ainda não iniciada, não um defeito. Sem estrada até o armazém, o rótulo vira "Nenhum armazém ao alcance". A obra antiga não foi testada (pede vigas, janelas e 200 Artesãos).

**Ainda pendente:** versão normal numa partida avançada, com as três fases liberadas: oferta com mercadorias no Escritório, melhoria para a Sala do Telégrafo e para o Pregão, e um save da 1.1.0 com a Bolsa construída.

## Novas questões
- **Fase compartilhada entre jogadores rivais:** existe algum escopo de flag global à partida (`Locked/Scope` = `MetaGame`)? Não verificado.
- **Aviso de rival comprando fatias** ([[Era 4 - Pregão]]): existe o contador `ShareTraded`, sem exemplo de uso.
- **Falas de personagens vanilla** comentando o mercado: não investigado.
- **Rival derrotado:** `ConditionIsParticipantInGame` continua verdadeiro depois da derrota. Como parar de noticiar um rival que saiu da partida?
