---
tipo: referência
status: validado-por-pesquisa
data_pesquisa: 2026-12-17
build_do_jogo: 16367353
tags: [referência, técnico, assets, vanilla]
---

# 🔬 Achados nos Arquivos do Jogo

← [[00 - Home]] · [[Questões Técnicas em Aberto]] · [[Sistemas Vanilla Reaproveitados]]

O que os arquivos do jogo mostram, lido direto do `assets.xml` extraído dos `.rda` em 17/12/2026.

> ⚠️ **Nada aqui foi testado dentro do jogo.** "Existe no jogo base" significa que o asset ou a propriedade está no arquivo e é usado pela Ubisoft. Se funciona num mod, no modo livre, é assunto de [[Questões Técnicas em Aberto#Testes no jogo]].

## Como reproduzir a extração
- Jogo: `~/.local/share/Steam/steamapps/common/Anno 1800/maindata/` (arquivos `dataN.rda`).
- Extrator: `~/dev/anno1800-ptbr/tools/rda.py` (leitor RDA V2.2, comandos `ls` e `x`).
- Um mesmo arquivo aparece em vários `.rda`; vale o de número mais alto.

| Arquivo | Onde está a versão final | Tamanho |
|---|---|---|
| `data/config/export/main/asset/assets.xml` | `data33.rda` | 289 MB, ~96 mil assets |
| `.../asset/templates.xml` | `data27.rda` | 1,4 MB |
| `.../asset/properties.xml` | `data31.rda` | 0,6 MB |
| `data/config/gui/texts_english.xml` | `data33.rda` | 8,5 MB |
| `data/infotips/export.bin` | `data30.rda` | binário |
| `data/config/http/textsourcelist.json` | `data19.rda` | lista da API de texto dinâmico (282 classes, 2280 métodos) |
| `data/dlc12/scenario04/.../assets.xml` | `data27.rda` | sobrescritas do cenário *Pride & Peddlers* |

---

## 1. Mercado do Pride & Peddlers

**É o sistema de "estações" (`Season`).**

O mercado do cenário **não é feito de triggers**. É o mesmo sistema das estações do *Seasons of Silver*, e está todo no `assets.xml` principal.

| Peça | GUID | O que faz |
|---|---|---|
| `SeasonFeature` | 5917 (`ID` = `SeasonConfigExportMaster`) | Configuração do cenário 04. Aponta o pool inicial. |
| `SeasonFeature` | 24831 (`ID` = `SeasonConfigElNino`) | Configuração do cenário 02 (*Seasons of Silver*). |
| `SeasonPool` | 5918, 6337, 6849, 6850, 6851, 6852 | Pools por estágio do jogo (início → fim de jogo). `SeasonOrder` = `Random`, `LoopAfterLastSeason` = 1. |
| `Season` | 6152, 6194… (`MarketSeason_P1_S1`…) | Uma fase do mercado. |
| `Season` | 7151 (`MarketSeason_Overwrite_Inflation`) e outras `Overwrite_*` | Eventos especiais (`IsSpecialSeason` = 1): greve, bloqueio, inflação… |

Campos de uma `Season`:
- `SeasonDuration` em ms (exemplos: 1.500.000, 2.700.000, 3.300.000 → 25, 45 e 55 minutos).
- `TradeEffects`: `PercentageModifier` (75, 250, −65…) sobre um produto (`TargetAssetOrPool`) ou sobre todos (`ChangeEveryProduct`).
- `SeasonEffects/Effects/SeasonEffect`: um buff. Exemplo: 7154 `SeasonBuff_Inflation` = `GuildhouseBuff` com `MaintenanceUpgrade` +45% percentual.
- `SeasonNameText`, `SeasonTypeText`, `SeasonFluffText`, ícone, cores do temporizador.

Ações e condições de trigger ligadas: `ActionSetNewSeasonPool` (5 usos, troca o pool conforme o progresso), `ActionOverwriteSeason` (38 usos, força um evento especial), `ConditionSeason` (65 usos).

Textos dinâmicos que o cenário usa: `[Season RemainingSeasonTime >> time]`, `[Season NextSeasonName]`, `[Season NextSeasonType]`, `[Season NextSeasonFluffText]`, `[Season CurrentSeasonFluffText]`. A `SeasonFeature` tem ainda `UnknownNextSeasonNameText`: a "previsão desconhecida" já existe como conceito.

### Por que provavelmente não liga no modo livre
- O cenário é escolhido por `ScenarioInformation` 5858 com `<ScenarioType>ExportMaster</ScenarioType>`, e a `SeasonFeature` é achada pelo `ID` fixo `SeasonConfigExportMaster`. Nada no asset da sessão (5864) aponta para ela: a ligação é do motor.
- O arquivo de sobrescritas do cenário (`scenario04/.../assets.xml`) **não toca** em `SeasonFeature`. Ou seja, não existe um interruptor em XML para copiar.
- A documentação do Serp lista entre as observações de teste dele: "scenario features not loaded merely by a UI flag" (recursos de cenário não carregam só por ligar a interface). É fonte secundária, ver [[Mods Open Source de Referência]].
- Não encontramos nenhum mod que ligue esse sistema no modo livre.

**Conclusão:** serve como modelo de dados (fases com duração, efeito e texto; pools por progresso; eventos especiais que interrompem), não como sistema reaproveitável. O caminho é recriar com timer + flags + buffs. → [[Ciclo de Mercado]]

---

## 2. Jornal

- 355 `NewspaperArticle`, 84 `NewspaperSpecialEditionArticle`, 326 `NewspaperImage`.
- Cada artigo é um asset com gatilho próprio (`Trigger/TriggerCondition`), prioridade (`NewsPriority/StartValue`, `Maximum`), categoria e efeito (`ArticleEffect` + `EffectValue`, por exemplo `HappinessGlobal` 5).
- `ActionForceNewspaper` (35 usos): força uma edição com artigos escolhidos.
  ```xml
  <ActionForceNewspaper>
    <Articles><Item><Article>141419</Article></Item></Articles>
    <OpenNewspaperUI>1</OpenNewspaperUI>
    <OpenNewspaperType>SpecialEdition</OpenNewspaperType>
  </ActionForceNewspaper>
  ```
- `ActionQueueNewspaperArticle` (campos `Article`, `ArticleEditorMessage`) está definido nos templates, mas **o jogo base não usa**.
- `NewspaperBalancing` (140066): 3 artigos por edição; intervalo entre edições normais:

| Estágio | Mínimo | Máximo |
|---|---|---|
| Início | 30 min | 90 min |
| Meio | 45 min | 105 min |
| Meio-fim | 60 min | 120 min |
| Fim | 90 min | 120 min |

> ⚠️ Consequência de design: no fim de jogo, um artigo normal pode esperar até 2 horas pela próxima edição. O Boletim não pode depender da edição normal. → [[Fluxo da Informação]]

- Já existe `HostileTakeoverNewsTracker`: o jornal do jogo base já noticia compra e venda de ações.

**Testado no jogo (sonda C, 17/12/2026):**
- O jornal normal é configurado no asset 140066 (`NewspaperBalancing`): intervalo de 30 a 90 minutos no começo do jogo, três artigos por edição, publicação automática depois de 5 minutos.
- Ele não abre a tela: o Editor aparece num cartão no canto. As edições publicadas ficam na aba "Arquivos".
- `ActionQueueNewspaperArticle` (sem uso no jogo base) põe um `NewspaperArticle` comum na edição seguinte. Com artigo de edição especial, não faz nada.
- Quem publica os artigos normais são os rastreadores de notícia (`NewsTracker`, 16 moldes). Testados com itens nossos: `UnlockNewsTracker` (140093, marca destravada → artigo) e `ObjectBuildNewsTracker` (140099, prédio construído → artigo). Os artigos de preenchimento têm prioridade 0.
- `ActionForceNewspaper` sem nenhuma opção é a forma usada nas missões de fotografia (`OnPhotographySuccessNewspaperAction`, 39 usos) e não publica nada fora delas.
→ [[Questões Técnicas em Aberto#Resultado das sondas B e C]]

---

## 3. Triggers: o que existe para montar o ciclo

Contagem de uso no jogo base entre parênteses.

**Condições úteis:** `ConditionTimer` (210, campo `TimeLimit` em ms), `ConditionUnlocked` (604, negável com `NegateCondition`), `ConditionPlayerCounter` (2553), `ConditionEvent` (187), `ConditionIsDLCActive` (458), `ConditionIsMultiplayer` (194), `ConditionMonumentEventActive` (5), `ConditionMonumentProgress` (11), `ConditionNewspaperPublished` (2), `ConditionInStorage` (6).

**Ações úteis:** `ActionRegisterTrigger` (2611), `ActionNotification` (1855), `ActionDelayedActions` (1642, `ExecutionDelay`), `ActionUnlockAsset` (858), `ActionLockAsset` (107), `ActionBuff` (267, com `BuffTimeout`), `ActionAddResource` (50), `ActionForceNewspaper` (35), `ActionExecuteActionByChance` (27), `ActionTriggerTextPopup` (107), `ActionResetTrigger` (4), `ActionExecuteScript` (1).

### Dinheiro
`ActionAddResource` com o produto 1010017 (moedas) aceita valor negativo. O jogo base debita assim: −10.000 (3 vezes), −30.000, −500.000, −1.000.000 e −10.000.000.
```xml
<ActionAddResource>
  <Resource>1010017</Resource>
  <ResourceAmount>-10000</ResourceAmount>
</ActionAddResource>
```
- O produto `Money` (1010017) tem `CanBeNegative` = 1.
- Em `RewardAssets`, moedas como prêmio aparecem 6 vezes (50 mil a 200 mil).
- **Não existe** manutenção negativa em moedas em nenhum prédio do jogo base. "Prédio que rende dinheiro por manutenção" é território não testado.

### Sorteio
- `ActionExecuteActionByChance`: no jogo base usa sempre uma variável (`UseVariable` = 1).
- As variáveis são um enum fixo do motor com 5 nomes (`Mercier_PropagandaQuestChance`, `Mercier_DeserterReactionNotiChance`, `Mercier_DeserterDelayTimer`, `Mercier_ARQDelayTimer`, `AnarchyFestivalWeight`). **Mod não cria variável nova.**
- O esquema de `VariableValue` tem também `FloatValue`: chance fixa, sem variável. O jogo base não usa, mas mods usam (conferido em [[Mods Open Source de Referência]]).

### Limite importante
`ResourceAmount` é um inteiro fixo. **XML não faz conta**: não dá para multiplicar "capital aplicado × taxa da fase". Em XML puro, o investimento precisa ter tamanhos fixos.

---

## 4. Ações de ilhas

Asset 140986, `HostileTakeoverFeature` (`ID` = `HostileTakeoverFeature`):

| Campo | Valor |
|---|---|
| `ShareIncomeTaxFactor` | 0.3 (as 5 fatias somam 30%) |
| `BuyShareCoolDown` | 600000 (10 min) |
| `TakeoverMoneyCostFactor` | 1.5 |
| `QueenSellShareDiscount` / `QueenBuyShareDiscount` | 0.5 / 0.6 |
| `IslandSizeFactor`, `IslandSlotFactor`, `IslandFertilityFactor`, `IslandTaxFactor`, `IslandBuildingsFactor` | 2 / 5000 / 7500 / 10 / 1 |

- O valor é **editável por mod, mas estático**: vale para a partida inteira. Não existe ação de trigger que o mude em tempo de jogo, então o [[Ciclo de Mercado]] não consegue mexer no rendimento das ações.
- A API de texto tem `IncomePerShare`, `AmountOfShares`, `PercentOwnedShares`, `BuyShareCooldownRemaining` (classe da área/ilha): dá para **mostrar** informação de ações em tooltip. → [[Ações de Ilhas]]

---

## 5. Eventos de monumento

**O achado mais útil.**

As exposições da Feira Mundial são, em estrutura, "pague, escolha o tamanho, espere, receba prêmio".

- Cadeia: `Monument` (propriedade `MonumentEventsCategories`) → `MonumentEventCategory` → `MonumentEvent` → `MonumentEventReward`.
- **Três monumentos do jogo base hospedam eventos:** Feira Mundial (1010492), Instituto de Pesquisa fase 3 (118940) e Estádio (6121, com categoria própria 6494 "Football Championship", eventos 6495–6497). A própria Ubisoft reusou o sistema em outro monumento.
- Exemplo, 17006 *Modest Architectural Exhibition*:
  ```xml
  <MonumentEvent>
    <PreparationTime>1200000</PreparationTime>   <!-- 20 min -->
    <EventDuration>600000</EventDuration>         <!-- 10 min -->
    <PreparationGoods>
      <Item><MinAmount>25</MinAmount><MaxAmount>50</MaxAmount><GoodsOrPool>17030</GoodsOrPool></Item>
    </PreparationGoods>
    <RewardThresholds>
      <Item><Reward>17015</Reward></Item>
      <Item><Reward>17700</Reward><NeededAttractiveness>100</NeededAttractiveness></Item>
      <!-- ... até 400 -->
    </RewardThresholds>
  </MonumentEvent>
  <Cost><Costs><Item><Ingredient>1010017</Ingredient><Amount>25000</Amount></Item></Costs></Cost>
  ```
- Cada categoria tem 3 eventos (modesto, grande, suntuoso).
- Mercadorias entregues na preparação sobem a "atratividade", que define a faixa de prêmio.
- O evento tem `<Locked />`, mas nenhum gatilho do jogo destrava eventos ou categorias, e eles funcionam. **Testado na sonda A:** o painel ignora a trava; uma oferta marcada como travada aparece e roda.
- `ConditionMonumentEventActive` recebe uma lista de GUIDs de evento: um trigger sabe se há evento ativo. **Testado:** vale só com o evento em andamento, não na preparação.
- A API de texto do monumento tem `IsEventPreparing`, `IsEventRunning`, `IsEventFinished`, `RemainingEventTime`.
- No jogo base, só a **fase final** de cada monumento tem `MonumentEventsCategories`. **Testado:** quem decide é o `GUIType` da fase. Com `MonumentEvent` e sem obra pendente, uma fase que tem `UpgradeTarget` dá acesso às ofertas e elas rodam; com `Monument`, mostra só a obra.
- Os prêmios vanilla são itens, ornamentos e influência. Moedas como prêmio de evento: não há exemplo no jogo. **Testado:** funciona (`Reward` 1010017 com `Amount`).
- **`MonumentVariations` é obrigatório** (testado): sem ele o evento fica parado em "Tempo de preparação". Todo evento do jogo tem esse campo.
- O painel mostra **três eventos por categoria**; um quarto declarado não aparece (testado). Categoria com um ou dois eventos funciona.
- Cada prédio mostra só as categorias da sua própria lista `MonumentEventsCategories` (testado).
- Uma fase sem materiais declarados leva **5 minutos**, e o atalho de melhoria (U) inicia e finaliza a fase mesmo sem a tela de obra (testado). O evento em andamento passa para o prédio da fase seguinte.
- Resultado completo dos testes: [[Questões Técnicas em Aberto#Resultado da sonda A]].

→ Proposta em [[Ofertas da Bolsa]].

---

## 6. Monumentos em fases

- Cada fase é um asset `Monument` separado, encadeado por `UpgradeTarget`. Exemplos: Feira Mundial 1010489 → 1010490 → 101336 → 1010491 → 1010492; Instituto de Pesquisa 118938 → 118939 → 118940.
- Custos de referência: Instituto 120 mil moedas por fase; Feira Mundial 300 mil na primeira; arranha-céu-monumento do *High Life* 1,5 milhão por fase.
- Manutenção das fases é em força de trabalho (500 a 2000), não em moedas.

→ [[Bolsa do Império (Prédio Central)]]

---

## 7. Expedições

- 200 `Expedition`, 120 `ExpeditionEvent`, 2242 `ExpeditionDecision`, 1358 `ExpeditionOption`, 32 `ExpeditionBribe`, 11 `ExpeditionTrade`.
- `ExpeditionCategory` é um enum com **5 valores**: `Archeological`, `Botanical`, `Discovery`, `PirateHunt`, `RescueMission`. Um "empreendimento" teria de se disfarçar de uma delas.
- `ExpeditionRegion` também é enum (9 valores em uso).
- A `Expedition` **não tem campo de custo em moedas**.
- `ExpeditionBribe`: o jogador oferece carga até atingir `SuccessTradeValue`. É o mais perto de "pagar" dentro de uma expedição.

→ [[Empreendimentos]]

---

## 8. Popup de decisão

`A7_QuestDecision` (182 no jogo base): tela nativa com fundo (`DecisionBG`), retrato (`DecisionPortrait`), texto e lista de opções. Cada opção (`ConditionDecisionOption`) tem sua própria `ActionList`, que aceita qualquer ação de trigger.

Serve para "uma ação opcional por fase" da [[Era 4 - Pregão]] sem tela nova.

---

## 9. Tooltips e texto dinâmico

- Os 995 assets `InfoTip` do `assets.xml` são só referências; o conteúdo fica em `data/infotips/export.bin` (binário). Mods escrevem em XML e o modloader converte. Ver [[Mods Open Source de Referência]].
- Qualquer texto do jogo aceita expressões entre colchetes. As úteis para nós:
  - `[Economy MetaStorage StorageAmount(GUID) >> moneyValue]`: quantidade de um recurso global.
  - `[Money TotalIncome >> balance]`
  - `[Newspaper FindArticle(...) ...]`
- A API (`textsourcelist.json`) tem `Unlock IsUnlocked(guid)`, `Newspaper AddNewsArticle(guid)`, `Newspaper CreateNewspaper()`, `Economy MetaStorage AddAmount(guid, n)`.
- 🧪 **Testado na sonda C (17/12/2026):** `StorageAmount` e `IsUnlocked` funcionam em tooltip, no nome do prédio mostrado no painel e no jornal; um `ValueAssetMap` com `AssetForValue` troca número por texto. Na tela de ofertas e no rótulo do botão de acesso, a expressão aparece crua. De outro participante só vem o nome (`Participants ParticipantName(n)`). → [[Questões Técnicas em Aberto#Resultado das sondas B e C]]

---

## 10. Recursos globais

- Moedas (1010017), influência (1010190) e pontos de pesquisa (119392) são `Product` sem estoque de ilha.
- Licenças de construção (*build permits*) também contam como recurso: o jogo as concede por `ActionAddResource`.
- Um produto próprio, global e oculto, serve de contador que persiste no save. Padrão usado por mods: [[Mods Open Source de Referência#Persistência no save]].

---

## 11. Rivais de IA e dificuldade

Investigado em 17/12/2026 para a pergunta "os rivais também investem?". Proposta em [[Rivais na Bolsa]].

### Perfis dos rivais
- Modelo-mestre: asset 167 (`Profile_2ndParty`). Três modelos herdam dele: 168 (fácil), 169 (médio), 170 (difícil).
- Fácil: Bente Jorgensen (47), Princesa Qing (79), Willie Wibblesock (80).
- Médio: George Smith (81), Beryl O'Mara (82), Artur Gasparov (83), Carl von Malching (11), Hugo Mercier (220).
- Difícil: Alonso Graves (48), Vicente Silva (84), Lady Margaret Hunt (85).

### Como a IA lida com dinheiro e ações
| Campo | Fácil | Médio | Difícil |
|---|---|---|---|
| Intervalo entre decisões de compra de ações | 45–60 min | 35–50 min | 25–40 min |
| `MoneyBonusFactor` (compra de ações) | 5 | 7 | herda do mestre |
| Bônus de construção de navios | — | — | 0,6 (tempo e material) |

- Orçamentos no modelo-mestre: construção até 750.000, comércio ativo até 100.000, **ações até 200.000**.
- A compra de ações de outros só destrava com o asset 140504 (`UnlockForBuyingOtherShares`).
- A IA só constrói dois monumentos (`MonumentConfiguration`): Instituto de Pesquisa (118940) e hangar de dirigíveis (635). **Não constrói a Feira Mundial.** Não achamos nada que faça a IA abrir eventos de monumento.

### Gatilhos e participantes
- O modelo `Trigger` vem com `AutoRegisterTrigger` = 1 e **`UsedBySecondParties` = 1**: por padrão o gatilho também roda para cada rival de IA. O jogo base desliga isso em 697 gatilhos com `UsedBySecondParties` = 0.
- `ActionAddResource` não tem campo de destinatário (50 usos, só `Resource` e `ResourceAmount`): vale para o dono do gatilho. Não há exemplo vanilla confirmando o uso com a IA como dona.
- `ConditionIsParticipantInGame` (16 usos): diz se um personagem foi escolhido para a partida. Não serve para saber se ele já foi derrotado.
- `ConditionReputation`, `ConditionDiplomaticState` e `ActionAddReputation` aceitam um participante-alvo.
- `ConditionPlayerCounter` tem os contadores `MoneyBalance` e `CorporationLevel`.
- `ConditionEvent` só escuta 11 tipos de evento; nenhum é sobre compra de ações.

### Dificuldade da partida
- `ConditionCorporationDifficulty` (10 usos) lê as opções da partida: `Difficulty` (Easy, Normal, Hard, Classic), `DifficultyRevenue`, `DifficultyStartCredits`, `DifficultyConstructionCostRefund`, `DifficultyRelocateBuildings`, entre outras.
- Asset 2002450 (`DifficultyBalancing`) guarda os valores: receita farta dá +25% de impostos; há também a opção de ligar ou desligar a aquisição hostil.
- Predefinições: 141148 (Easy), 141149 (Normal), 141150 (Hard), 141151 (Classic). Numa partida personalizada a predefinição pode não bater; por isso é mais seguro ler uma opção específica, como a de receita.

### API de texto e Lua
- `ts.Participants.GetParticipant(id)` dá acesso a `Profile`, `ProfileCounter`, `Highscore`, `Diplomacy` e `BuyShares` de qualquer participante.
- `Highscore.HighscoreData` tem pontuação por categoria (econômica, população, frota…).
- Não há método de dinheiro por participante na API; o caminho é o contador de estoque (ver nota de mods).

---

## 12. Eventos de monumento em detalhe e prédios candidatos

Levantado em 17/12/2026 para as sugestões de [[Sugestões para as Pendências]].

### Os 18 eventos do jogo base
Exposições da Feira Mundial (arquitetura, ciência, arqueologia, botânica, aniversário) e campeonatos do Estádio, sempre em três tamanhos.

| Tamanho | `PreparationTime` | `EventDuration` | Custo em moedas | Mão de obra (mín. / máx.) | Mercadorias |
|---|---|---|---|---|---|
| Modesto | 1.200.000 (20 min) | 600.000 (10 min) | 25.000 | 5.000 / 10.000 | 3 |
| Grande | 1.800.000 (30 min) | 600.000 | 50.000 | 7.500 / 15.000 | 4 |
| Suntuoso | 2.400.000 (40 min) | 600.000 | 100.000 | 10.000 / 20.000 | 5 (4 no Estádio) |

Outros campos de um evento (exemplo: 17006, exposição modesta de arquitetura):
- `PreparationGoods`: cada item tem `GoodsOrPool` (uma mercadoria ou um conjunto), `MinAmount` e `MaxAmount`.
- `RewardThresholds`: cinco faixas de prêmio, em 0, 100, 200, 300 e 400 de atratividade.
- `MinPreparationAttractiveness` 100, `MaxPreparationAttractiveness` 400, `ReduceAttractivenessPerMinute` 30.
- `NeededWorkforceAmount` e `MaxUsableWorkforceAmount`: **todos os 18 eventos exigem mão de obra**. Não há exemplo com zero.
- `MonumentVariations`: o evento escolhe uma variação visual do monumento enquanto dura.
- Textos próprios para seleção, andamento e prêmio; imagens de fundo para preparação e andamento.

### Área dos prédios candidatos a visual provisório
Medida no `BuildBlocker` dos arquivos `.ifo`.

| Prédio | Arquivo | Área | Origem |
|---|---|---|---|
| Tribunal da campanha (etapa final) | `data/graphics/campaign/buildings/courthouse/courthouse_04` | 11 × 9 | jogo base |
| Banco | `data/graphics/buildings/public/service_03` | 12 × 10 | jogo base |
| Universidade | `.../public/service_07` | 9 × 6 | jogo base |
| Igreja | `.../public/service_04` | 8 × 6 | jogo base |
| Pub | `.../public/service_01` | 6 × 4 | jogo base |
| Capitania do porto | `.../special/harbor_office` | 4 × 4 | jogo base |
| Prefeitura | `.../special/town_hall` | 4 × 4 | jogo base |
| Casa de guilda | `.../special/guild_house` | 4 × 4 | jogo base |
| Correio | `data/dlc11/.../postoffice_01` | 6 × 4 | Empire of the Skies |
| Estação de rádio | `data/dlc06/.../service_colony02_04` | 5 × 5 | Land of Lions |

O Tribunal tem quatro modelos de etapa (`courthouse_01` a `courthouse_04`) e o jogo já o declara como monumento em fases (assets 101951, 101953, 102035, 101952).

### Códigos de mercadorias úteis
Madeira 1010196 · tijolos 1010205 · vigas de aço 1010218 · aço 1010219 · carvão 1010226 · velas 1010210 · roupas de trabalho 1010237 · dinamite 1010222 · motores a vapor 1010224 · concreto armado 1010202 · rum 1010257 · borracha 1010255 · café 120032 · minério de ouro 1010233 · petróleo 1010566.
