---
tipo: referência
status: validado-por-pesquisa
data_pesquisa: 2026-12-17
tags: [referência, técnico, mods, open-source]
---

# 🧰 Mods Open Source de Referência

← [[00 - Home]] · [[Questões Técnicas em Aberto]] · [[Ferramentas de Modding]]

Como mods reais já fizeram cada peça de que precisamos. Leitura de código de 27 repositórios públicos no GitHub em 17/12/2026.

> ⚠️ **Leitura de código, sem teste em jogo.** Muitos exemplos do Serp estão em pastas `WorkInProgress-Mods`: provam que o padrão foi escrito, não que esteja polido. A pasta `Documentation/` do repositório de mods compartilhados dele é, segundo o próprio repositório, um resumo feito por IA: tratar como fonte secundária.

## Os 5 repositórios para ler primeiro

| Repositório | Por que importa |
|---|---|
| `taubenangriff/New-Horizons` | O mais próximo do nosso projeto: ciclo global por timer + buffs + notificação (monção/seca), jornal, expedições inteiras, variáveis de save. |
| `Serpens66/Anno-1800-Mods` | Dinheiro por XML e Lua, compra por "navio fantasma", artigos com efeito, API de ações, tooltips com contador. Comentários cheios de armadilhas reais. |
| `anno-mods/new-world-cities` | Monumento em fases enxuto (`sub/shared-capitolio`) e eventos de monumento com custo em moedas (`sub/nw-tier4`). |
| `Hier0nimus/anno-mods-hier0nimus` | Exemplos curtos e comentados: edição especial de jornal, expedição + slot, ajuste das ações de ilhas. |
| `Serpens66/Anno-1800-SharedMods-for-Modders-` + `anno-mods/modding-guide` | Referência: guia de triggers, Lua, infotips, enums. Nomes de propriedades em `lion053/Anno1800ModDoku` (`data/properties-toolone.xml`). |

---

## Ciclo global por timer

**Feito por mod real.** New Horizons, `[Component] Triggers/data/config/export/main/asset/assets.xml` (triggers "Start Monsoon Season", "Start Harvest Season", "Wait for Switch to Monsoon") e `[Component] Seasons/`.

- Dois triggers com `ConditionTimer` (`TimeLimit` 3600000) se registram um ao outro com `ActionRegisterTrigger`.
- A cada troca: `ActionBuff` (liga um, desliga outro), `ActionUnlockAsset` de um asset-bandeira ("It's Monsoon Season: Unlocked while Monsoon Season is active"), `ActionNotification` com faixa grande (`MainNotification`).
- Os buffs são `GuildhouseBuff` com ícone de cenário.

O ciclo do New Horizons é **fixo** (alterna duas estações com duração constante). Sorteio de fase e duração irregular não existem prontos em nenhum mod: é composição nossa. → [[Ciclo de Mercado]]

### Tick repetitivo
`Serpens66/Anno-1800-SharedMods-for-Modders-`, `shared_TickActions`: triggers prontos de 10 s, 30 s, 60 s, 5, 10, 30 e 60 min. Dá para depender dele (`ModDependencies` + `LoadAfterIds`) ou copiar o padrão.

- As ações ficam no `ResetTrigger`, porque um trigger já registrado num save **não muda de código** quando o mod é atualizado.

### Sorteio com chance fixa
`Serpens66/Anno-1800-Mods`, `InfluenceBuffs by Honor (Serp)/data/config/export/main/asset/BuffsAI.include.xml` (conferido):
```xml
<ActionExecuteActionByChance>
  <ChanceValue>
    <IsBaseAutoCreateAsset>1</IsBaseAutoCreateAsset>
    <Values><VariableValue><FloatValue>50</FloatValue></VariableValue></Values>
  </ChanceValue>
  <ActionListChanceSuccess> ... </ActionListChanceSuccess>
  <ActionListChanceFailure> ... </ActionListChanceFailure>
</ActionExecuteActionByChance>
```
- Não existe `ConditionRandom` nem `ActionRandom`.
- Escolher 1 entre N: chances em cascata (na lista de falha) ou aninhadas.
- Chance que muda com o tempo: várias flags mutuamente exclusivas ("90%", "80%"…), um sub-trigger por flag. Exemplo: `Disasters (Serp)/.../Volcano_TriggerQuests.include.xml`.
- Pesos de verdade só em `RewardPool` (sorteia prêmios) e `QuestPool` (sorteia quests).

---

## Persistência no save

- **Variáveis Lua não vão para o savegame.** Somem ao reiniciar e vazam para outro save carregado sem fechar o jogo.
- **Flag:** um asset com `Locked`, destravado e travado por trigger ou por `ts.Unlock.SetUnlockNet` / `SetRelockNet`. Fica no save, por jogador.
- **Contador:** produto global oculto. Padrão do `shared_CoopCount`:
  ```xml
  <Template>Product</Template>
  <Values>
    <Standard><GUID>...</GUID><Name>Contador</Name></Standard>
    <Locked><DefaultLockedState>0</DefaultLockedState></Locked>
    <Product>
      <StorageLevel>Meta</StorageLevel>
      <CanBeNegative>0</CanBeNegative>
      <HideInUI>1</HideInUI>
    </Product>
  </Values>
  ```
  - Escreve com `ActionAddResource` (XML) ou `ts.Economy.MetaStorage.AddAmount(guid, n)` (Lua).
  - Lê com `ConditionPlayerCounter` `GoodsInStock` (XML), `GetStorageAmount(guid)` (Lua) ou `[Economy MetaStorage StorageAmount(guid)]` (texto).
  - ⚠️ Comentário do Serp: teto aparente de **100.000** por produto (moedas são exceção). Guardar valores grandes em unidades de 1.000.
  - New Horizons usa o mesmo truque em `[Component] Data/data/scripts/payout.lua` (conferido).
- **Testado na sonda B (17/12/2026):** o tempo decorrido de um `ConditionTimer` continua de onde parou depois de carregar o save. O teto de 100.000 por produto também foi confirmado.

---

## Jornal

**Feito por mods reais, de três formas.**

1. **Edição especial forçada** (a mais usada). `Hier0nimus/anno-mods-hier0nimus`, `mods/[Airship] Almost 100 hot air balloons/data/hier0nimus/newspaper.include.xml`: asset `NewspaperSpecialEditionArticle` (manchete, subtítulo, imagem) + `ActionForceNewspaper` num trigger.
2. **Artigo normal com efeito, enfileirado por Lua.** `Serpens66/Anno-1800-Mods`, `Diplomacy Sabotage (Serp)/.../Newspaper.include.xml` + `ts.Newspaper.AddNewsArticle(guid)`.
   ```xml
   <NewspaperArticle>
     <Headline>...</Headline><Subline>...</Subline><Image>...</Image>
     <Category>Diplomacy</Category>
     <NewsPriority><StartValue>600</StartValue><LossOnPublish>-500</LossOnPublish><Maximum>700</Maximum></NewsPriority>
     <Rating>Bad</Rating>
     <ArticleEffects><Item><ArticleEffect>Income</ArticleEffect><ArticleValue>-20</ArticleValue></Item></ArticleEffects>
   </NewspaperArticle>
   ```
3. **Artigo pendurado nos trackers do jogo.** New Horizons, `[Component] Newspaper/`.

Efeitos de artigo vistos em uso: `Income`, `NeedConsumption`, `Productivity`, `HappinessGlobal`, `Workforce`, `RiotChanceGlobal`.

Armadilhas (comentários do Serp):
- Mais de 3 artigos enfileirados: só 3 entram, o resto se perde.
- O jornal mostra só 2 ícones de efeito.
- Para testar: `ts.Newspaper.CreateNewspaper()`.

→ [[Manchetes de Jornal]] · [[Fluxo da Informação]]

---

## Monumento em fases e eventos de monumento

**Feito por mods reais.**

- **Monumento em 4 fases:** `anno-mods/new-world-cities`, `sub/shared-capitolio/.../capitolio.include.xml`. Cada fase é um asset `Monument` com `UpgradeTarget`. A fase final troca para `<GUIType>MonumentEvent</GUIType>` e ganha `MonumentEventsCategories`. Único por partida via `BuildingUnique`.
- **Eventos próprios com custo em moedas:** mesmo repositório, `sub/nw-tier4/.../politicsevent.include.xml` e `finearts.include.xml`. Custos vistos: 10 mil, 30 mil, 50 mil; 100 mil no *Colossus* do Taludas.
- **Não encontramos** evento de monumento pagando moedas como prêmio (os prêmios são itens e buffs), nem evento em fase que não seja a final.
- Armadilha: o Serp desistiu de usar `Monument` num prédio final e contornou pela interface (`MonumentScene/DataForNonMonumentTargets`).

→ [[Ofertas da Bolsa]] · [[Bolsa do Império (Prédio Central)]]

---

## "Comprar" algo num prédio (alternativa aos eventos)

**Feito por mod real (trabalho em andamento).** `Serpens66/Anno-1800-Mods`, `shared_Honor/.../BuyBuffsBuildings.include.xml` e `InfluenceBuffs by Honor (Serp)/`.

- Um prédio com template de estaleiro lista opções; cada opção é um "navio" fictício com `Cost` e tempo de fabricação.
- Ao terminar, `ConditionEvent` `ObjectBuilt` dispara um trigger que apaga o objeto e executa as ações.
- O jogo cobra o custo sozinho e desabilita a opção se não houver saldo.
- Desvantagens anotadas pelo autor: aparece a notificação de "navio concluído" e os fictícios entram nas estatísticas de navios.
- No mod o custo é uma moeda própria ("Honor"); com moedas comuns não vimos.

---

## Expedições

**Feito por mods reais.**

- Expedição completa com árvore de eventos: New Horizons, `[Component] Expeditions/.../assets.xml` (1376 linhas). Cadeia `Expedition` → `ExpeditionEventPool` → `ExpeditionEvent` → `ExpeditionDecision` → `ExpeditionOption`.
- Ponto de partida curto (91 linhas, reusa eventos vanilla): `Hier0nimus/anno-mods-hier0nimus`, `mods/[DLC] White and Cold/data/hier0nimus/expeditions/assets.include.xml`.
- Exigir mercadoria ou item a bordo: sim (`Requirements/Item/ItemOrProduct`).
- **Custo em moedas: não existe campo.** Prêmio em moedas: sem exemplo direto em expedição.
- Armadilhas: expedição nova precisa de um `ExpeditionSlot` **e** de um marcador no arquivo do mapa-múndi (`world_map_01.fc.xml`).

→ [[Empreendimentos]]

---

## Tooltips (infotips)

**Feito por mods reais.**

- Formato: XML em `data/infotips/export.bin.xml`, com ModOps que o modloader aplica sobre o binário. Guia: `anno-mods/modding-guide`, `documentation/infotips.md`.
- Bloco novo só para o nosso prédio: `jakobharder/anno1800-biogas`, `mods/building-biogas-production/data/infotips/export.bin.xml`.
- Visibilidade condicional: `<Condition>[Unlock IsUnlocked(GUID)]</Condition>`.
- Valor dinâmico: `[Economy MetaStorage StorageAmount(GUID)]`.
- Número → texto: `[AssetForValue(mapGUID, [Economy MetaStorage StorageAmount(X)]) Guid]` com um `ValueAssetMap`.
- Armadilhas: `merge`/`replace` em infotip vanilla quebra compatibilidade (preferir `add*Sibling`); `ExpectedValueInt` só aceita literal.

→ [[Bolsa do Império (Prédio Central)]]

---

## Ações de ilhas

- Ajuste dos parâmetros: `Hier0nimus/anno-mods-hier0nimus`, `mods/[Gameplay] Military Attention - Legendary AI/.../shares.include.imya.xml` faz `merge` no asset 140986 (cooldown, descontos, `ShareIncomeTaxFactor`).
- Lua (Serp): `SetBuyShare`, `GetOwnerProfile`, `SetHostileTakeover` na área selecionada.
- O guia lista `IncomePerShare`, `TotalShareIncome`, `PercentOwnedShares` e o contador `ShareTraded`, sem exemplo de uso em mod.

→ [[Ações de Ilhas]]

---

## Notificações com personagem

**Feito por mods reais.** `anno-mods/Spice-it-Up`, `[Gameplay] Passage Charts/.../assets.xml`:
```xml
<ActionNotification><Notification>
  <Template>CharacterNotification</Template><Values>
    <CharacterNotification><Profile>237</Profile></CharacterNotification>
    <BaseNotification><NotificationText>GUID_DO_TEXTO</NotificationText><IsUnique>1</IsUnique></BaseNotification>
    <NotificationSubtitle><Subtitle>GUID</Subtitle></NotificationSubtitle>
  </Values></Notification></ActionNotification>
```
- `Profile` = GUID do perfil do personagem (define o retrato).
- Notificação com botões que executam comando: templates do Serp (`DiploActions_Serp`). É um "sim/não" sem tela nova.

→ [[Personagens]]

---

## Lua: o que dá e o que não dá

Não há documentação oficial. `ts` = atalho para as fontes de texto do jogo.

| Para quê | Como |
|---|---|
| Ler moedas | `ts.Economy.MetaStorage.GetStorageAmount(1010017)` |
| Creditar ou debitar | `ts.Economy.MetaStorage.AddAmount(1010017, valor)` (negativo debita) |
| Tempo de jogo | `ts.GameClock.CorporationTime` (ms) |
| Flags | `ts.Unlock.GetIsUnlocked`, `SetUnlockNet`, `SetRelockNet` |
| Disparar trigger XML | `ts.Conditions.RegisterTriggerForCurrentParticipant(GUID)` |
| Enfileirar artigo | `ts.Newspaper.AddNewsArticle(GUID)` |
| Esperar | `system.start(func)`, `system.waitForGameTimeDelta(ms)` |

Limites:
- **"Só com a câmera sobre uma ilha"** vale para `ts.Area.Current...` (estoque da ilha). O dinheiro (`MetaStorage`) **não depende da câmera**. Isso corrige o que estava anotado em [[Sistemas Vanilla Reaproveitados]].
- A IA não executa Lua.
- O script roda uma vez por cliente humano, e uma vez por parceiro de co-op: crédito de 100 com 2 parceiros vira 200. Correção: dividir pelo número de parceiros (`shared_CoopCount`).
- Notificação disparada por Lua dessincroniza: usar `ActionNotification` em XML.
- Erro de Lua dentro de um callback de evento fecha o jogo sem mensagem: envolver em `pcall`.
- O bloco `Scripts` do `modinfo.json` é do Anno 117, não do 1800. No 1800 o Lua entra por `ActionExecuteScript`, atalho de teclado ou botão.

---

## Multiplayer

- **Triggers e flags são por jogador.** Cada empresa humana tem sua instância, então cada uma sortearia sua própria fase de mercado.
- Co-op (mesma empresa) é tratável com os helpers do Serp (`shared_WhichPlayer_Condition`, `shared_CheckSingleHuman`, `shared_CoopCount`).
- Fase única compartilhada entre empresas rivais: **nenhum mecanismo comprovado**.
- **Incerto:** se `ActionExecuteActionByChance` é determinístico entre clientes.
- Quest de decisão: a escolha vale para todos com a mesma quest ativa; usar `CanBeActiveForMultipleParticipants` = 0.

---

## Rivais de IA

- **Gatilhos rodam para a IA por padrão.** O guia de gatilhos da comunidade confirma: o modelo `Trigger` traz `UsedBySecondParties` = 1, e os exemplos do Serp quase sempre põem 0 de propósito. Para o nosso mod: declarar 0 em tudo que não for feito para a IA.
- **Efeito na IA por gatilho:** o Serp dá bônus aos rivais com gatilhos que rodam "na perspectiva da IA" (`BuffsAI.include.xml`, em *Attainments by Honor*, e *AI Buffed AI Ships*). Seria o padrão para dar efeitos à IA; a ideia de dar dinheiro a ela foi descartada na decisão D21 ([[Rivais na Bolsa]]).
- **Dono do gatilho e participante checado:** o gatilho avalia para o seu dono. `CheckSpecificParticipant` = 1 com `CheckedParticipant` faz um contador olhar para outra empresa.
- **Saber quem é quem:** os helpers do Serp (`WhichPlayer`, `IsAI`) criam marcadores por participante depois da inicialização.
- **Ler dados de outro participante por Lua:** `ts.Participants.GetParticipant(id).ProfileCounter.Stats.GetCounter(0,6,1010017,3)` devolve o dinheiro (contador de estoque do produto 1010017, escopo de conta). O Serp usa isso para sincronizar jogadores.
- **Mods que mexem no perfil da IA:** *AI Everyone Hard AI* (Serp), *Military Attention – Legendary AI* (Hier0nimus), componente de IA do New Horizons, *AI Itemtrade* (Spice it Up). Servem de modelo para editar orçamento e prioridades de ações.
- **Não achamos:** mod em que a IA abra eventos de monumento, nem mod que dê ou tire moedas da IA por `ActionAddResource`.
- **A IA e o dinheiro:** o Serp anota no código (`sellable.lua`) que "a IA não liga para dinheiro" e, no texto do mod *Sabotage*, que ela "trapaceia de qualquer jeito e não pode falir". A documentação de propriedades diz que o dinheiro da IA é repartido em orçamentos com teto, e o excedente de um vai para os outros. Foi o que pesou na decisão D21 ([[Rivais na Bolsa]]).

---

## Dependências e mods embutidos

Campos do `modinfo.json` nos 924 mods lidos: `ModDependencies` (exige outro mod), `LoadAfterIds` (ordem de carga), `IncompatibleIds`, `DeprecateIds`, `DLCDependencies`.

- **Submod:** copia-se a pasta de um mod compartilhado para dentro do nosso e põe-se a identificação dele em `LoadAfterIds`. O carregador sempre usa a versão mais nova, uma vez só. É o padrão de `anno-mods/shared-resources`.
- **Precedente com o jje1000:** o *new-world-cities* embute o mod dele *New World Cathedral* em `sub/new_world_cathedral`, mantendo `CreatorName` = jje1000.
- Serve de base para a pendência P16. → [[Sugestões para as Pendências#P16. Modelo da Bourse: incluir ou exigir]]

---

## GUIDs e estrutura do mod

- Faixa segura para mods: 1.337.471.142 a 2.147.483.647.
- Faixa de testes pessoais: 2.001.000.000 a 2.001.009.999.
- Reserva: PR em `anno-mods/GuidRanges` (tabela `1800/guids.md`) ou pedido no Discord. O mod.io modera pelas faixas registradas.
- `modinfo.json`: obrigatórios `ModID`, `Version`, `Category`, `ModName`. `ModDependencies` não define ordem de carga; usar também `LoadAfterIds`.
- ModOps: `add`, `addNextSibling`, `addPrevSibling`, `replace`, `merge`, `remove`; `<Include File="..."/>`; `Condition` com `#ModID` para testar se outro mod está presente.

→ [[Ferramentas de Modding]]

---

## O que procuramos e não achamos
- Banco, empréstimo ou juros com mecânica (o "nwtier4-bank" do jje1000 é só um prédio de serviço).
- Prédio com manutenção negativa em moedas.
- O código da "Bourse – Stock Exchange" do jje1000: ele não tem repositórios no GitHub (o mod está no Nexus, id 346). Há gráficos dele dentro de `anno-mods/new-world-cities`.
- "Coins Auto Exchange Goods": nada no GitHub.
- Qualquer mod que ligue no modo livre as estações do *Seasons of Silver* ou o mercado do *Pride & Peddlers*.
