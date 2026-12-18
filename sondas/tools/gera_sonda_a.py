#!/usr/bin/env python3
"""Gera o mod de teste "Sonda A" (monumento em fases + ofertas como eventos de monumento).

Uso: python3 sondas/tools/gera_sonda_a.py
Saída: sondas/[Teste] Bolsa - Sonda A/

É código de teste descartável (decisão D26). GUIDs na faixa de testes pessoais
2.001.000.000 a 2.001.009.999: nunca publicar um mod com estes números.
"""
import json
import os
import xml.dom.minidom

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "[Teste] Bolsa - Sonda A")
RAIZ = os.path.normpath(RAIZ)

# ---------------------------------------------------------------- GUIDs
B = 2001000000
X1, X2, X3 = B + 1, B + 2, B + 3   # cadeia X: obra -> fase com eventos (não final) -> final
Y1, Y2 = B + 5, B + 6              # cadeia Y: obra com eventos declarados -> final travado até a marca
S4 = B + 8                         # prédio final direto do menu
S5, S6, S7 = B + 60, B + 61, B + 62  # variantes do final direto: outro molde, ajustes, eletricidade obrigatória
U1 = B + 65                        # usina de teste (sem insumo), para o teste de eletricidade
CAT2 = B + 15                      # categoria de controle
E5, E6, E7 = B + 16, B + 17, B + 18
E8, E9, E10 = B + 19, B + 23, B + 24
CAT3 = B + 25                      # categoria das travas
POOL = B + 22
CAT = B + 10
E1, E2, E3, E4 = B + 11, B + 12, B + 13, B + 14
R1, R2 = B + 20, B + 21
MARCA = B + 30
G0, G1, G2, G3, G4 = B + 40, B + 41, B + 42, B + 43, B + 44
G5, G6, G7, G8, G9 = B + 45, B + 46, B + 47, B + 48, B + 49
P1A, P1B, P1C, P1D = B + 70, B + 71, B + 72, B + 73   # fase pronta com ofertas que tem uma fase seguinte
P2, P2T = B + 75, B + 76                              # fase seguinte: livre e travada até os 10 minutos
CATA, CATB = B + 26, B + 27                           # categorias por era: uma oferta e duas ofertas
EA1, EB1, EB2 = B + 28, B + 29, B + 31
T = lambda n: B + 100 + n          # textos soltos
# Textos usados dentro dos moldes. Outro gerador pode trocar os códigos antes de chamar predio/evento/categoria.
TX = {n: T(n) for n in (1, 2, 3, 4, 5, 6, 11, 12)}

# ---------------------------------------------------------------- códigos do jogo base
MOEDAS = 1010017
MADEIRA = 1010196
MAO_DE_OBRA_FAZENDEIROS = 1010052
MENU_FAZENDEIROS = 25000189        # "moderate construction menu 1 (tier)"
FEIRA_MUNDIAL_FINAL = 1010492
CATEGORIA_FEIRA = 17003
GATILHO_VANILLA = 130248
PREMIOS_FEIRA = [17015, 17700, 17703, 17704, 17705]   # prêmios em itens da exposição modesta
ICONE = "data/ui/2kimages/main/3dicons/campaign/icon_court_of_justice.png"
CFG = "data/graphics/campaign/buildings/courthouse/courthouse_0%d.cfg"

TEXTOS = {}


def texto(guid, s):
    TEXTOS[guid] = s
    return guid


# ---------------------------------------------------------------- prédios
def predio(guid, nome, etapa_visual, gui, alvo=None, eventos=False, obra=None, custo=True, travado=False,
           molde="Monument", industrial=None, ajustes=False, madeira=0, categorias=None):
    """obra = (microfases, segundos_por_ciclo) quando a fase consome madeira para ficar pronta."""
    texto(guid, nome)
    custo_xml = (
        f"<Costs><Item><Ingredient>{MOEDAS}</Ingredient><Amount>1000</Amount></Item>"
        + (f"<Item><Ingredient>{MADEIRA}</Ingredient><Amount>{madeira}</Amount></Item>" if madeira else "")
        + "</Costs>"
        if custo else "<Costs />"
    )
    ind_xml = {
        None: "<Industrializable />",
        "zero": "<Industrializable><MandatoryIndustrialization>0</MandatoryIndustrialization>"
                "<BoostedByIndustrialization>0</BoostedByIndustrialization></Industrializable>",
        "obrigatoria": "<Industrializable><MandatoryIndustrialization>1</MandatoryIndustrialization></Industrializable>",
    }[industrial]
    cultura = "<Culture><CultureSpawnGroup>1</CultureSpawnGroup></Culture>" if ajustes else "<Culture />"
    feedback = (
        "<FeedbackController><DefaultFeedbackSequence>Work</DefaultFeedbackSequence></FeedbackController>"
        if ajustes else "<FeedbackController />"
    )
    bus = "" if molde == "MonumentColony" else "<BusActivation />"
    if obra:
        micro, ciclo = obra
        fabrica = (
            f"<FactoryBase><FactoryInputs><Item><Product>{MADEIRA}</Product><Amount>1</Amount>"
            f"<StorageAmount>10</StorageAmount></Item></FactoryInputs><CycleTime>{ciclo}</CycleTime></FactoryBase>"
        )
        manut = (
            f"<Maintenance><Maintenances><Item><Product>{MAO_DE_OBRA_FAZENDEIROS}</Product><Amount>5</Amount>"
            f"<ShutdownThreshold>0.4</ShutdownThreshold></Item></Maintenances>"
            f"<ConsumerPriorityAlarmed>2</ConsumerPriorityAlarmed></Maintenance>"
        )
        micro_xml = f"<MicrophaseCount>{micro}</MicrophaseCount>"
    else:
        fabrica = "<FactoryBase />"
        manut = "<Maintenance><ConsumerPriorityAlarmed>2</ConsumerPriorityAlarmed></Maintenance>"
        micro_xml = ""
    alvo_xml = f"<UpgradeTarget>{alvo}</UpgradeTarget>" if alvo else ""
    eventos_xml = (
        "<MonumentEventsCategories>"
        + "".join(f"<Item><EventCategory>{c}</EventCategory></Item>" for c in (categorias or [CAT, CAT2, CAT3]))
        + "</MonumentEventsCategories>"
        f"<AccessEventText>{TX[11]}</AccessEventText>"
        if eventos else ""
    )
    fundo_eventos = (
        "<EventSelection>data/ui/2kimages/main/assets/monument_event/bg_monument_worldfair.png</EventSelection>"
        if eventos else ""
    )
    trava = "<Locked />" if travado else "<Locked><DefaultLockedState>0</DefaultLockedState></Locked>"
    return f"""
    <Asset>
      <Template>{molde}</Template>
      <Values>
        <Standard>
          <GUID>{guid}</GUID>
          <Name>{nome}</Name>
          <IconFilename>{ICONE}</IconFilename>
        </Standard>
        <Building>
          <BuildingCategoryName>100003</BuildingCategoryName>
          <AssociatedRegions>Moderate</AssociatedRegions>
          <SecondPartyRelevant>0</SecondPartyRelevant>
        </Building>
        <Blocking />
        <Cost>{custo_xml}</Cost>
        <Object>
          <Variations><Item><Filename>{CFG % etapa_visual}</Filename></Item><Item><Filename>{CFG % etapa_visual}</Filename></Item></Variations>
        </Object>
        <Mesh />
        <Selection>
          <GUIType>{gui}</GUIType>
          <OnSelection>
            <IsBaseAutoCreateAsset>1</IsBaseAutoCreateAsset>
            <Values><ActionList /></Values>
          </OnSelection>
          <ParticipantMessageArcheType>Resident_tier02_atWork</ParticipantMessageArcheType>
        </Selection>
        <Text />
        <Constructable />
        {trava}
        <SoundEmitter />
        {feedback}
        <Infolayer />
        {fabrica}
        <LogisticNode><TransporterCountMax>2</TransporterCountMax></LogisticNode>
        <Monument>
          {alvo_xml}{micro_xml}
          <UnfinishedIcon>500422</UnfinishedIcon>
          <FinishedIcon>500421</FinishedIcon>
          {eventos_xml}
          <ShutdownText>6783</ShutdownText>
          <MonumentFluff>{TX[12]}</MonumentFluff>
          <MonumentHeadline>{guid}</MonumentHeadline>
          <BackgroundImage>
            <Blueprint>data/ui/2kimages/main/assets16/monument_construction/monument_courtofjustice_00.png</Blueprint>
            <PhasePlanned>data/ui/2kimages/main/assets16/monument_construction/monument_courtofjustice_01.png</PhasePlanned>
            <PhaseFinished>data/ui/2kimages/main/assets16/monument_construction/monument_courtofjustice_02.png</PhaseFinished>
            {fundo_eventos}
          </BackgroundImage>
          <ProgressbarHeight>150</ProgressbarHeight>
        </Monument>
        {cultura}
        <AmbientMoodProvider />
        {manut}
        <Attackable>
          <AttackableType>IslandBuilding</AttackableType>
          <MaximumHitPoints>1000</MaximumHitPoints>
        </Attackable>
        <Pausable />
        <BuildingUnique />
        <UpgradeList />
        {ind_xml}
        <QuestObject />
        <Electrifiable />
        {bus}
      </Values>
    </Asset>"""


# ---------------------------------------------------------------- eventos
def evento(guid, nome, curto, custo, preparo_s, duracao_s, mao_de_obra, mercadoria, premios, travado=False,
           extra="", pool=None):
    texto(guid, nome)
    if mao_de_obra is None:
        mo = "<NeededWorkforceAmount>0</NeededWorkforceAmount><MaxUsableWorkforceAmount>0</MaxUsableWorkforceAmount>"
    else:
        mo = (
            f"<NeededWorkforce>{MAO_DE_OBRA_FAZENDEIROS}</NeededWorkforce>"
            f"<NeededWorkforceAmount>{mao_de_obra[0]}</NeededWorkforceAmount>"
            f"<MaxUsableWorkforceAmount>{mao_de_obra[1]}</MaxUsableWorkforceAmount>"
        )
    bens = (
        f"<PreparationGoods><Item><MinAmount>{mercadoria[0]}</MinAmount><MaxAmount>{mercadoria[1]}</MaxAmount>"
        f"<GoodsOrPool>{pool or MADEIRA}</GoodsOrPool></Item></PreparationGoods>"
        if mercadoria else ""
    )
    faixas = "".join(
        f"<Item><Reward>{p}</Reward>" + (f"<NeededAttractiveness>{i * 100}</NeededAttractiveness>" if i else "") + "</Item>"
        for i, p in enumerate(premios)
    )
    trava = "<Locked><DefaultLockedState>1</DefaultLockedState></Locked>" if travado else "<Locked />"
    return f"""
    <Asset>
      <Template>MonumentEvent</Template>
      <Values>
        <Standard>
          <GUID>{guid}</GUID>
          <Name>{nome}</Name>
          <IconFilename>data/ui/2kimages/main/3dicons/icon_architecture.png</IconFilename>
        </Standard>
        <Text />
        {trava}
        <MonumentEvent>
          <PreparationTime>{preparo_s * 1000}</PreparationTime>
          <EventDuration>{duracao_s * 1000}</EventDuration>
          {mo}
          <DescriptionFluff>{TX[3]}</DescriptionFluff>
          <BackgroundPreparation>data/ui/2kimages/main/assets/monument_event/monument_event_preparation.png</BackgroundPreparation>
          <BackgroundRunning>data/ui/2kimages/main/assets/monument_event/monument_event_architecture.png</BackgroundRunning>
          <SelectionText>{TX[4]}</SelectionText>
          <RunningText>{TX[5]}</RunningText>
          <RewardText>{TX[6]}</RewardText>
          <PotentialEventReward>{TX[2]}</PotentialEventReward>
          <MaxPreparationAttractiveness>400</MaxPreparationAttractiveness>
          <MinPreparationAttractiveness>100</MinPreparationAttractiveness>
          {bens}
          <ShortSizeName>{texto(curto[0], curto[1])}</ShortSizeName>
          <RewardThresholds>{faixas}</RewardThresholds>
          <ReduceAttractivenessPerMinute>30</ReduceAttractivenessPerMinute>
          <CooldownAfterEvent>0</CooldownAfterEvent>
          {extra}
        </MonumentEvent>
        <Cost>
          <Costs><Item><Ingredient>{MOEDAS}</Ingredient><Amount>{custo}</Amount></Item></Costs>
        </Cost>
      </Values>
    </Asset>"""


def evento_herdado(guid, nome, base, custo, preparo_s, duracao_s, mao_de_obra):
    """Cópia fiel de um evento do jogo (herança por BaseAssetGUID); só mudam tempo, mão de obra e preço."""
    texto(guid, nome)
    return f"""
    <Asset>
      <BaseAssetGUID>{base}</BaseAssetGUID>
      <Values>
        <Standard>
          <GUID>{guid}</GUID>
          <Name>{nome}</Name>
        </Standard>
        <MonumentEvent>
          <PreparationTime>{preparo_s * 1000}</PreparationTime>
          <EventDuration>{duracao_s * 1000}</EventDuration>
          <NeededWorkforce>{MAO_DE_OBRA_FAZENDEIROS}</NeededWorkforce>
          <NeededWorkforceAmount>{mao_de_obra[0]}</NeededWorkforceAmount>
          <MaxUsableWorkforceAmount>{mao_de_obra[1]}</MaxUsableWorkforceAmount>
        </MonumentEvent>
        <Cost>
          <Costs><Item><Ingredient>{MOEDAS}</Ingredient><Amount>{custo}</Amount></Item></Costs>
        </Cost>
      </Values>
    </Asset>"""


def categoria(guid, nome, eventos):
    texto(guid, nome)
    itens = "".join(f"<Item><Event>{e}</Event></Item>" for e in eventos)
    return f"""
    <Asset>
      <Template>MonumentEventCategory</Template>
      <Values>
        <Standard>
          <GUID>{guid}</GUID>
          <Name>{nome}</Name>
          <IconFilename>data/ui/2kimages/main/3dicons/icon_architecture.png</IconFilename>
        </Standard>
        <Text />
        <Locked />
        <MonumentEventCategory>
          <Events>{itens}</Events>
          <PotentialCategoryReward>{TX[2]}</PotentialCategoryReward>
          <CategoryDescriptionFluff>{TX[1]}</CategoryDescriptionFluff>
          <CategoryBackground>data/ui/2kimages/main/assets/monument_event/bg_monument_event_architecture.png</CategoryBackground>
          <SizeSelectionBackground>data/ui/2kimages/main/assets/monument_event/monument_event_architecture.png</SizeSelectionBackground>
        </MonumentEventCategory>
      </Values>
    </Asset>"""


def usina(guid, nome):
    texto(guid, nome)
    base = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "usina_base.xml"), encoding="utf-8").read()
    return "\n    " + base.replace("@GUID@", str(guid)).replace("@NOME@", nome)


def premio_moedas(guid, nome, valor):
    texto(guid, nome)
    return f"""
    <Asset>
      <Template>MonumentEventReward</Template>
      <Values>
        <Standard>
          <GUID>{guid}</GUID>
          <Name>{nome}</Name>
          <IconFilename>data/ui/2kimages/main/3dicons/monument_event_rewards/icon_reward_1.png</IconFilename>
        </Standard>
        <Text />
        <Reward>
          <RewardAssets><Item><Reward>{MOEDAS}</Reward><Amount>{valor}</Amount></Item></RewardAssets>
        </Reward>
      </Values>
    </Asset>"""


# ---------------------------------------------------------------- gatilhos
def cond_evento(*eventos):
    itens = "".join(f"<Item><MonumentEventGUID>{e}</MonumentEventGUID></Item>" for e in eventos)
    return (
        "<TriggerCondition><Template>ConditionMonumentEventActive</Template><Values><Condition />"
        f"<ConditionMonumentEventsActive><MonumentEventsActive>{itens}</MonumentEventsActive>"
        "</ConditionMonumentEventsActive></Values></TriggerCondition>"
    )


def cond_tempo(segundos):
    return (
        "<TriggerCondition><Template>ConditionTimer</Template><Values><Condition />"
        f"<ConditionTimer><TimeLimit>{segundos * 1000}</TimeLimit></ConditionTimer></Values></TriggerCondition>"
    )


def cond_marca(guid):
    return (
        "<TriggerCondition><Template>ConditionUnlocked</Template><Values><Condition />"
        f"<ConditionUnlocked><UnlockNeeded>{guid}</UnlockNeeded></ConditionUnlocked>"
        "<ConditionPropsNegatable /></Values></TriggerCondition>"
    )


def item_moedas(valor):
    return (
        "<Item><TriggerAction><Template>ActionAddResource</Template><Values><Action />"
        f"<ActionAddResource><Resource>{MOEDAS}</Resource><ResourceAmount>{valor}</ResourceAmount>"
        "</ActionAddResource></Values></TriggerAction></Item>"
    )


def item_destravar(*guids):
    itens = "".join(f"<Item><Asset>{g}</Asset></Item>" for g in guids)
    return (
        "<Item><TriggerAction><Template>ActionUnlockAsset</Template><Values><Action />"
        f"<ActionUnlockAsset><UnlockAssets>{itens}</UnlockAssets></ActionUnlockAsset>"
        "</Values></TriggerAction></Item>"
    )


def acoes(*itens):
    return "<TriggerActions>" + "".join(itens) + "</TriggerActions>"


def acao_moedas(valor):
    return acoes(item_moedas(valor))


def acao_destravar(*guids):
    itens = "".join(f"<Item><Asset>{g}</Asset></Item>" for g in guids)
    return (
        "<TriggerActions><Item><TriggerAction><Template>ActionUnlockAsset</Template><Values><Action />"
        f"<ActionUnlockAsset><UnlockAssets>{itens}</UnlockAssets></ActionUnlockAsset>"
        "</Values></TriggerAction></Item></TriggerActions>"
    )


def gatilho(guid, nome, condicao, acoes="", depois=None, rearme=None):
    """depois = (condicao, acoes): só é avaliado depois que a condição principal ficou verdadeira.
    rearme = segundos: o gatilho volta a valer depois desse tempo (sem isso ele dispara uma vez só por partida)."""
    sub = ""
    if depois:
        sub = (
            "<SubTriggers><Item><SubTrigger><Template>AutoCreateTrigger</Template><Values><Trigger>"
            f"{depois[0]}{depois[1]}</Trigger></Values></SubTrigger></Item></SubTriggers>"
        )
    if rearme:
        sub += (
            "<ResetTrigger><Template>AutoCreateTrigger</Template><Values><Trigger>"
            f"{cond_tempo(rearme)}</Trigger></Values></ResetTrigger>"
        )
    return f"""
    <Asset>
      <Template>Trigger</Template>
      <Values>
        <Standard>
          <GUID>{guid}</GUID>
          <Name>{nome}</Name>
        </Standard>
        <Trigger>{condicao}{acoes}{sub}</Trigger>
        <TriggerSetup>
          <AutoRegisterTrigger>1</AutoRegisterTrigger>
          <UsedBySecondParties>0</UsedBySecondParties>
        </TriggerSetup>
      </Values>
    </Asset>"""


# ---------------------------------------------------------------- montagem
def monta():
    texto(T(1), "Categoria de teste: no mod de verdade, cada categoria é um setor da Bolsa.")
    texto(T(2), "Retorno da oferta")
    texto(T(3), "Oferta de teste da Sonda A.")
    texto(T(4), "Escolha o tamanho da oferta")
    texto(T(5), "A oferta está em andamento")
    texto(T(6), "A oferta fechou")
    texto(T(11), "Abrir ofertas")
    texto(T(12), "Prédio de teste da Bolsa do Império. Pode demolir quando terminar.")

    predios = (
        predio(X1, "Sonda X1 - obra", 1, "Monument", alvo=X2, obra=(2, 10), madeira=2)
        + predio(X2, "Sonda X2 - segunda fase de obra", 2, "Monument", alvo=X3, obra=(2, 10), custo=False)
        + predio(X3, "Sonda X3 - final que chega por fases", 4, "MonumentEvent", eventos=True, custo=False)
        + predio(Y1, "Sonda Y1 - obra com ofertas declaradas", 1, "Monument", alvo=Y2, eventos=True, obra=(2, 10), madeira=2)
        + predio(Y2, "Sonda Y2 - final (travado ate a marca)", 4, "MonumentEvent", eventos=True, custo=False, travado=True)
        + predio(S4, "Sonda S4 - final direto do menu", 4, "MonumentEvent", eventos=True)
        + predio(S5, "Sonda S5 - final direto, molde MonumentColony", 4, "MonumentEvent", eventos=True, molde="MonumentColony")
        + predio(S6, "Sonda S6 - final direto com ajustes", 4, "MonumentEvent", eventos=True, industrial="zero", ajustes=True)
        + predio(S7, "Sonda S7 - final direto, eletricidade obrigatoria", 4, "MonumentEvent", eventos=True, industrial="obrigatoria")
        + usina(U1, "Sonda U1 - usina de teste")
        # P20 e P21: uma fase pronta, com as ofertas da sua era, que tem uma fase seguinte
        + predio(P1A, "Sonda P1a - pronta com ofertas, alvo livre", 2, "MonumentEvent", alvo=P2, eventos=True, categorias=[CATA])
        + predio(P1B, "Sonda P1b - igual, com a tela de obra", 2, "Monument", alvo=P2, eventos=True, categorias=[CATA])
        + predio(P1C, "Sonda P1c - pronta com ofertas, alvo travado", 2, "MonumentEvent", alvo=P2T, eventos=True, categorias=[CATA])
        + predio(P1D, "Sonda P1d - com obra, tela de ofertas", 2, "MonumentEvent", alvo=P2, eventos=True, obra=(2, 10), categorias=[CATA])
        + predio(P2, "Sonda P2 - fase seguinte", 4, "MonumentEvent", eventos=True, custo=False, categorias=[CATB])
        + predio(P2T, "Sonda P2T - fase seguinte (travada ate 10 min)", 4, "MonumentEvent", eventos=True, custo=False, travado=True, categorias=[CATB])
    )

    # Campos que todo evento do jogo tem. Sem eles a oferta fica presa em "Tempo de preparação" (achado da rodada 1).
    som = "<MonumentEventTypeSwitch>227868</MonumentEventTypeSwitch>"
    variacao = "<MonumentVariations><Item><VariationIndex>1</VariationIndex></Item></MonumentVariations>"
    requisito = (
        "<RequirementText><Item><Requirement>14711</Requirement></Item></RequirementText>"
        "<BackgroundReward>data/ui/2kimages/main/assets/monument_event/monument_event_architecture.png</BackgroundReward>"
    )
    completo = som + variacao + requisito
    eventos = (
        categoria(CAT, "Sonda: Ferrovias", [E1, E2, E3, E4])
        + categoria(CAT2, "Sonda: campo a campo", [E5, E6, E7])
        + categoria(CAT3, "Sonda: travas", [E8, E9, E10])
        + categoria(CATA, "Sonda: era 1 (uma oferta)", [EA1])
        + categoria(CATB, "Sonda: era 2 (duas ofertas)", [EA1, EB2])
    )
    eventos += f"""
    <Asset>
      <Template>RewardPool</Template>
      <Values>
        <Standard>
          <GUID>{POOL}</GUID>
          <Name>Sonda - pool de madeira</Name>
          <IconFilename>data/ui/2kimages/main/3dicons/monument_products/monument_ordinary_food.png</IconFilename>
        </Standard>
        <RewardPool><ItemsPool><Item><ItemLink>{MADEIRA}</ItemLink></Item></ItemsPool></RewardPool>
        <Locked />
        <Text />
      </Values>
    </Asset>"""
    eventos += premio_moedas(R1, "Retorno de 6.000 moedas", 6000)
    eventos += premio_moedas(R2, "Retorno de 9.000 moedas", 9000)
    faixas = [R1, R1, R2, R2, R2]
    # A: mão de obra, 10 de madeira pedida como produto direto, prêmio em itens do jogo
    eventos += evento(E1, "Oferta A - madeira direta", (T(7), "A"), 2000, 60, 60, (10, 20), (10, 10), PREMIOS_FEIRA, extra=completo)
    # B: sem mão de obra, sem mercadoria, prêmio em moedas; é a que os gatilhos G1 a G3 observam
    eventos += evento(E2, "Oferta B - sem mao de obra", (T(8), "B"), 5000, 60, 120, None, None, faixas, extra=completo)
    # C: 10 de madeira pedida por meio de um pool
    eventos += evento(E3, "Oferta C - madeira por pool", (T(9), "C"), 1000, 60, 60, (10, 20), (10, 10), faixas, extra=completo, pool=POOL)
    # D: quarta oferta da categoria (o painel mostra quatro?)
    eventos += evento(E4, "Oferta D - quarta da lista", (T(10), "D"), 1000, 60, 60, (10, 20), None, faixas, extra=completo)
    # campo a campo: qual dos campos destrava o relógio
    eventos += evento(E5, "Oferta S - so o som", (T(13), "S"), 1000, 60, 60, (10, 20), None, faixas, extra=som)
    eventos += evento(E6, "Oferta V - so a variacao", (T(14), "V"), 1000, 60, 60, (10, 20), None, faixas, extra=variacao)
    eventos += evento(E7, "Oferta R - so requisito e fundo", (T(15), "R"), 1000, 60, 60, (10, 20), None, faixas, extra=requisito)
    # travas: sempre travada, travada até o gatilho G0, normal
    eventos += evento(E8, "Oferta T1 - sempre travada", (T(16), "T1"), 1000, 60, 60, (10, 20), None, faixas, extra=completo, travado=True)
    eventos += evento(E9, "Oferta T2 - destrava com 1 minuto", (T(17), "T2"), 1000, 60, 60, (10, 20), None, faixas, extra=completo, travado=True)
    eventos += evento(E10, "Oferta T3 - normal", (T(18), "T3"), 1000, 60, 60, (10, 20), None, faixas, extra=completo)

    # ofertas por era: sem mão de obra e sem mercadoria, para rodarem na hora
    eventos += evento(EA1, "Oferta P - pequena", (T(19), "P"), 1000, 60, 120, None, None, faixas, extra=completo)
    eventos += evento(EB1, "Oferta P2 - pequena", (T(20), "P"), 1000, 60, 60, None, None, faixas, extra=completo)
    eventos += evento(EB2, "Oferta M2 - media", (T(21), "M"), 2000, 60, 60, None, None, faixas, extra=completo)

    marca = f"""
    <Asset>
      <Template>UnlockableAsset</Template>
      <Values>
        <Standard>
          <GUID>{MARCA}</GUID>
          <Name>Sonda A - marca de fase</Name>
        </Standard>
        <Locked />
      </Values>
    </Asset>"""

    gatilhos = (
        gatilho(G0, "Sonda A G0 - com 1 min: +7.000 e liga a marca", cond_tempo(60), acoes(item_moedas(7000), item_destravar(MARCA, E9)))
        + gatilho(G8, "Sonda A G8 - com 10 min: +1.500 e destrava as fases seguintes", cond_tempo(600), acoes(item_moedas(1500), item_destravar(P2T, Y2)))
        + gatilho(G1, "Sonda A G1 - oferta B ativa: +1.100", cond_evento(E2), acao_moedas(1100))
        + gatilho(G2, "Sonda A G2 - 30 s depois da oferta B: +2.200", cond_evento(E2), depois=(cond_tempo(30), acao_moedas(2200)))
        + gatilho(G3, "Sonda A G3 - oferta B ativa e marca ligada: +4.400", cond_evento(E2), depois=(cond_marca(MARCA), acao_moedas(4400)))
        + gatilho(G4, "Sonda A G4 - oferta A ativa e marca ligada: -550", cond_evento(E1), depois=(cond_marca(MARCA), acao_moedas(-550)))
        + gatilho(G6, "Sonda A G6 - oferta C ativa: +2.000 (uma vez só)", cond_evento(E3), acao_moedas(2000))
        + gatilho(G7, "Sonda A G7 - oferta T3 ativa: +3.300, rearma em 70 s", cond_evento(E10), acao_moedas(3300), rearme=70)
        + gatilho(G9, "Sonda A G9 - oferta P ativa: +1.300, rearma em 130 s", cond_evento(EA1), acao_moedas(1300), rearme=130)
    )

    return f"""<ModOps>
  <!-- Sonda A: gerado por sondas/tools/gera_sonda_a.py. Não editar à mão. -->

  <!-- Prédios de teste (molde: Tribunal da campanha, jogo base) -->
  <ModOp Type="addNextSibling" GUID="{FEIRA_MUNDIAL_FINAL}">{predios}
  </ModOp>

  <!-- Categoria, ofertas e prêmios -->
  <ModOp Type="addNextSibling" GUID="{CATEGORIA_FEIRA}">{eventos}{marca}
  </ModOp>

  <!-- Gatilhos: todos com UsedBySecondParties = 0, para não rodarem para os rivais de IA -->
  <ModOp Type="addNextSibling" GUID="{GATILHO_VANILLA}">{gatilhos}
  </ModOp>

  <!-- Os prédios que o jogador coloca entram no menu de construção dos Fazendeiros -->
  <ModOp Type="add" GUID="{MENU_FAZENDEIROS}" Path="/Values/ConstructionCategory/BuildingList">
    <Item><Building>{S4}</Building></Item>
    <Item><Building>{P1A}</Building></Item>
    <Item><Building>{P1B}</Building></Item>
    <Item><Building>{P1C}</Building></Item>
    <Item><Building>{P1D}</Building></Item>
  </ModOp>

  <!-- Atalho para quem tem um save com a Feira Mundial pronta: a categoria de teste aparece lá também -->
  <ModOp Type="add" GUID="{FEIRA_MUNDIAL_FINAL}" Path="/Values/Monument/MonumentEventsCategories">
    <Item><EventCategory>{CAT}</EventCategory></Item>
  </ModOp>
</ModOps>
"""


def grava(caminho, conteudo):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)


def main():
    assets = monta()
    xml.dom.minidom.parseString(assets.encode("utf-8"))  # falha aqui se o XML estiver malformado
    grava(os.path.join(RAIZ, "data/config/export/main/asset/assets.xml"), assets)

    linhas = "".join(
        f"    <Text>\n      <GUID>{g}</GUID>\n      <Text>{s}</Text>\n    </Text>\n" for g, s in sorted(TEXTOS.items())
    )
    textos = f'<ModOps>\n  <ModOp Type="add" Path="/TextExport/Texts">\n{linhas}  </ModOp>\n</ModOps>\n'
    xml.dom.minidom.parseString(textos.encode("utf-8"))
    grava(os.path.join(RAIZ, "data/config/gui/texts_english.xml"), textos)

    modinfo = {
        "Version": "0.6.0",
        "ModID": "bolsa-imperio-sonda-a",
        "Category": {"English": "Test"},
        "ModName": {"English": "Bolsa do Império - Sonda A (monumento e ofertas)"},
        "Description": {
            "English": "Mod de teste descartável do projeto Imperial Exchange (Bolsa do Império). "
            "Não use numa partida que você queira manter."
        },
        "CreatorName": "leandrodaf",
        "DLCDependencies": [],
        "ModDependencies": [],
        "IncompatibleIds": [],
        "LoadAfterIds": [],
    }
    grava(os.path.join(RAIZ, "modinfo.json"), json.dumps(modinfo, ensure_ascii=False, indent=2) + "\n")
    print("gerado em", RAIZ)
    print(len(TEXTOS), "textos;", assets.count("<Asset>"), "assets")


if __name__ == "__main__":
    main()
