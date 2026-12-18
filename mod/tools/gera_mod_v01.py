#!/usr/bin/env python3
"""Gera o mod Imperial Exchange (Bolsa do Império) a partir do desenho no vault.

Uso:
  python3 mod/tools/gera_mod.py            versão normal (tempos de jogo de verdade)
  python3 mod/tools/gera_mod.py --rapido   versão de teste: tempos curtos, prédio liberado desde o início

Saída: mod/build/<pasta do mod>/ (com o pacote de textos em português numa subpasta).

v0.1 (protótipo, Roadmap fase 2):
  - Fase 1 da Bolsa: Escritório de Corretagem, monumento com a tela de ofertas (D7, D27, D28).
  - Ciclo de mercado com Calmaria, Euforia das Ferrovias e Pânico: marcas de fase, contador de
    minutos, tique e fim de fase armado com atraso (D12, sonda B).
  - Boletim: notificação lateral a cada virada, artigo no jornal normal pelo rastreador de marca
    e edição especial só na entrada no Pânico (D29, sonda C).
  - Uma oferta de ponta a ponta: Linha Férrea Costeira, com bônus na Euforia e perda no Pânico.
Números marcados com ⚠️ no vault são rascunho e estão todos no bloco NUMEROS abaixo.
"""
import argparse
import json
import os
import sys
import xml.dom.minidom

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from textos_v01 import TEXTOS  # noqa: E402

VERSAO = "0.1.0"
MOD_ID = "imperial-exchange"
MOD_ID_PT = "imperial-exchange-ptbr"
MOD_TRADUCAO = "traducao-ptbr-completa"     # tradução PT-BR do jogo (D17)
PASTA = "[Gameplay] Imperial Exchange (Bolsa do Imperio)"
PASTA_PT = "[PT-BR] Imperial Exchange - textos em portugues"

# ---------------------------------------------------------------- faixa de GUIDs
# Faixa 2.001.300.000–2.001.309.999: livre na lista anno-mods/GuidRanges em 17/12/2026.
# ⚠️ Ainda não reservada: falta o pull request na lista (Roadmap, fase 1). A v0.1 usa os mil primeiros.
BASE = 2001300000
FAIXA = (BASE, BASE + 9999)


def G(n):
    assert 0 <= n < 1000
    return BASE + n


BOLSA1 = G(1)                                  # Fase 1: Escritório de Corretagem
CAT_FERROVIAS = G(10)                          # setor Ferrovias, categoria da Era 2
OF_LINHA = G(20)                               # Linha Férrea Costeira (pequena)
PREMIOS = [G(30), G(31), G(32), G(33)]         # faixas de retorno da oferta
F_CAL, F_EUF, F_PAN = G(40), G(41), G(42)      # marcas de fase (uma ligada por vez)
FECHOU = G(45)                                 # marca de passagem: a oferta acabou de fechar
C_MIN = G(50)                                  # contador: minutos que faltam na fase
T_LIBERA, T_INICIO, T_TIQUE = G(60), G(61), G(62)
ARM_CAL, ARM_EUF_P, ARM_EUF_C, ARM_PAN = G(63), G(64), G(65), G(66)
FIM_CAL, FIM_EUF_P, FIM_EUF_C, FIM_PAN = G(67), G(68), G(69), G(70)
T_FECHA_E, T_FECHA_P, T_FECHA_C = G(72), G(73), G(74)
T_OFERTA = G(76)                               # G(71) foi a versão com rearme por tempo: não reusar
T_REARMA = G(75)                               # volta a armar T_OFERTA depois de cada fechamento
ART_CAL, ART_EUF, ART_PAN = G(80), G(81), G(82)
ESP_PAN, ESP_FAIR = G(85), G(86)
TXT0 = 200                                     # textos soltos: G(200) em diante

# ---------------------------------------------------------------- jogo base
MOEDAS = 1010017
MADEIRA, TIJOLOS, VIGAS = 1010196, 1010205, 1010218
POP_ARTESAOS = 15000002                        # "Moderate Population 3"
MENU_FAZENDEIROS, MENU_ARTESAOS = 25000189, 25000191
FEIRA_MUNDIAL_FINAL = 1010492                  # pontos de encaixe dos assets novos
CATEGORIA_FEIRA = 17003
GATILHO_VANILLA = 130248
RASTREADOR_MARCA = 140093                      # UnlockNewsTracker
TIPO_EVENTO = 227868                           # MonumentEventTypeSwitch "Architectural"
ICONE_AVISO = 114295
ICONE_MOEDAS = "data/ui/2kimages/main/icons/icon_resource_money_4.png"
IMAGEM_ARTIGO = 142710
IMAGEM_ESPECIAL = 140723
ICONE_PREDIO = "data/ui/2kimages/main/3dicons/campaign/icon_court_of_justice.png"
CFG_TRIBUNAL = "data/graphics/campaign/buildings/courthouse/courthouse_0%d.cfg"   # D22: protótipo

# ---------------------------------------------------------------- números ⚠️ (vault: Precisão da Previsão)
NUMEROS = {
    "aporte": 50000,                   # custo da oferta pequena
    "retornos": [54000, 55000, 56500, 58000],   # faixas pela atratividade da preparação (+8% na base)
    "bonus_euforia": 10000,            # fecha na Euforia das Ferrovias: 64.000 na faixa base (+28%)
    "perda_panico": -19000,            # fecha no Pânico: 35.000 na faixa base (−30%)
    "preparo_s": 300,
    "duracao_s": 1500,                 # preparo + duração ≈ 30 min
    "tique_s": 60,                     # um tique = um minuto de fase
    "dur_cal": (30, 40, 50),           # minutos, sorteados com chances iguais
    "dur_euf": (20, 25, 30),
    "dur_pan": (10, 15, 20),
    "chance_panico": 40,               # Euforia → Pânico; o resto volta à Calmaria
    "precisao": 65,                    # Era 2: a previsão acerta 65% (D9, D10)
    "custo_predio": [(MOEDAS, 30000), (MADEIRA, 30), (TIJOLOS, 40)],
    "artesaos_para_liberar": 1,
}
RAPIDO = {"preparo_s": 30, "duracao_s": 60, "tique_s": 5, "custo_predio": [(MOEDAS, 30000)],
          "dur_euf": (40, 45, 50), "dur_pan": (30, 35, 40)}   # Euforia e Pânico mais longos que a oferta
JORNAL_CONFIG = 140066                         # NewspaperBalancing: só a versão rápida mexe


# ---------------------------------------------------------------- textos
CHAVES_ASSET = {                 # textos que vão no GUID do próprio asset
    "predio.nome": [BOLSA1],
    "setor.ferrovias.nome": [CAT_FERROVIAS],
    "oferta.linha_costeira.nome": [OF_LINHA],
    "premio.base.nome": PREMIOS,
}
SOLTOS = [k for k in TEXTOS if k not in CHAVES_ASSET and k != "mod.descricao"]
TX = {k: G(TXT0 + i) for i, k in enumerate(SOLTOS)}


def textos_por_guid(idioma):
    out = {}
    for k, guids in CHAVES_ASSET.items():
        for g in guids:
            out[g] = TEXTOS[k][idioma]
    for k, g in TX.items():
        out[g] = TEXTOS[k][idioma]
    return out


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ---------------------------------------------------------------- peças de XML
def asset(molde, guid, nome, corpo, descricao=None, icone=None):
    """descricao: texto do tooltip do menu de construção (o molde Monument traz o da Feira Mundial)."""
    info = f"\n          <InfoDescription>{descricao}</InfoDescription>" if descricao else ""
    info += f"\n          <IconFilename>{icone}</IconFilename>" if icone else ""
    return f"""
    <Asset>
      <Template>{molde}</Template>
      <Values>
        <Standard>
          <GUID>{guid}</GUID>
          <Name>{nome}</Name>{info}
        </Standard>{corpo}
      </Values>
    </Asset>"""


def texto_asset(guid, nome):
    return asset("Text", guid, nome, "\n        <Text />")


def marca(guid, nome):
    return asset("UnlockableAsset", guid, nome, "\n        <Locked />")


def contador(guid, nome):
    return asset("Product", guid, nome, """
        <Locked><DefaultLockedState>0</DefaultLockedState></Locked>
        <Product>
          <StorageLevel>Meta</StorageLevel>
          <CanBeNegative>0</CanBeNegative>
          <HideInUI>1</HideInUI>
        </Product>""")


def acao(molde, corpo):
    return f"<Template>{molde}</Template><Values><Action />{corpo}</Values>"


def a_soma(recurso, valor):
    return acao("ActionAddResource", f"<ActionAddResource><Resource>{recurso}</Resource>"
                f"<ResourceAmount>{valor}</ResourceAmount></ActionAddResource>")


def a_destrava(*guids):
    itens = "".join(f"<Item><Asset>{g}</Asset></Item>" for g in guids)
    return acao("ActionUnlockAsset", f"<ActionUnlockAsset><UnlockAssets>{itens}</UnlockAssets></ActionUnlockAsset>")


def a_trava(*guids):
    itens = "".join(f"<Item><Asset>{g}</Asset></Item>" for g in guids)
    return acao("ActionLockAsset", f"<ActionLockAsset><LockAssets>{itens}</LockAssets></ActionLockAsset>")


def a_registra(gatilho_guid):
    return acao("ActionRegisterTrigger", f"<ActionRegisterTrigger><TriggerAsset>{gatilho_guid}</TriggerAsset>"
                "</ActionRegisterTrigger>")


def a_aviso(texto_guid):
    """Notificação lateral do Boletim (testada na sonda C: não abre tela)."""
    return acao(
        "ActionNotification",
        "<ActionNotification><Notification><IsBaseAutoCreateAsset>1</IsBaseAutoCreateAsset><Values>"
        f"<SideNotification><IconAsset>{ICONE_AVISO}</IconAsset><NotificationSideTitle>{TX['aviso.titulo']}"
        "</NotificationSideTitle><FilterType>Items</FilterType><HasJumpLocation>0</HasJumpLocation></SideNotification>"
        f"<BaseNotification><NotificationText>{texto_guid}</NotificationText></BaseNotification>"
        "<NotificationSubtitle /></Values></Notification></ActionNotification>",
    )


def a_aviso_fechamento(texto_guid):
    return a_aviso(texto_guid).replace(f"<NotificationSideTitle>{TX['aviso.titulo']}<",
                                       f"<NotificationSideTitle>{TX['fechamento.titulo']}<")


def a_edicao_especial(*artigos):
    itens = "".join(f"<Item><Article>{a}</Article></Item>" for a in artigos)
    return acao("ActionForceNewspaper", f"<ActionForceNewspaper><Articles>{itens}</Articles>"
                "<OpenNewspaperUI>1</OpenNewspaperUI><OpenNewspaperType>SpecialEdition</OpenNewspaperType>"
                "</ActionForceNewspaper>")


def lista(*acoes_):
    return "<Actions>" + "".join(f"<Item><Action>{a}</Action></Item>" for a in acoes_) + "</Actions>"


def a_sorteio(chance, se_sim, se_nao):
    def ramo(nome, acoes_):
        return (f"<{nome}><IsBaseAutoCreateAsset>1</IsBaseAutoCreateAsset><Values><ActionList>{lista(*acoes_)}"
                f"</ActionList></Values></{nome}>")
    return acao(
        "ActionExecuteActionByChance",
        "<ActionExecuteActionByChance><ChanceValue><IsBaseAutoCreateAsset>1</IsBaseAutoCreateAsset><Values>"
        f"<VariableValue><FloatValue>{chance}</FloatValue></VariableValue></Values></ChanceValue>"
        + ramo("ActionListChanceSuccess", se_sim) + ramo("ActionListChanceFailure", se_nao)
        + "</ActionExecuteActionByChance>",
    )


def a_duracao(minutos):
    """Sorteia uma de três durações, com chances iguais, e soma no contador de minutos."""
    a, b, c = minutos
    return a_sorteio(33, [a_soma(C_MIN, a)], [a_sorteio(50, [a_soma(C_MIN, b)], [a_soma(C_MIN, c)])])


def acoes(*acoes_):
    return "<TriggerActions>" + "".join(f"<Item><TriggerAction>{a}</TriggerAction></Item>" for a in acoes_) + "</TriggerActions>"


COND_SEMPRE = ("<TriggerCondition><IsBaseAutoCreateAsset>1</IsBaseAutoCreateAsset><Values><Condition />"
               "<ConditionAlwaysTrue /></Values></TriggerCondition>")


def cond_tempo(segundos):
    return ("<TriggerCondition><Template>ConditionTimer</Template><Values><Condition />"
            f"<ConditionTimer><TimeLimit>{int(segundos * 1000)}</TimeLimit></ConditionTimer></Values></TriggerCondition>")


def cond_contador(guid, op, valor, contador_="GoodsInStock"):
    return ("<TriggerCondition><Template>ConditionPlayerCounter</Template><Values><Condition />"
            f"<ConditionPlayerCounter><PlayerCounter>{contador_}</PlayerCounter><Context>{guid}</Context>"
            f"<ComparisonOp>{op}</ComparisonOp><CounterAmount>{valor}</CounterAmount></ConditionPlayerCounter>"
            "</Values></TriggerCondition>")


def cond_marcas(*guids):
    """Todas as marcas ligadas ao mesmo tempo (ConditionUnlockedList)."""
    itens = "".join(f"<Item><UnlockNeeded>{g}</UnlockNeeded></Item>" for g in guids)
    return ("<TriggerCondition><Template>ConditionUnlockedList</Template><Values><Condition />"
            f"<ConditionUnlockList><UnlockNeededList>{itens}</UnlockNeededList></ConditionUnlockList>"
            "</Values></TriggerCondition>")


def cond_oferta(*eventos):
    itens = "".join(f"<Item><MonumentEventGUID>{e}</MonumentEventGUID></Item>" for e in eventos)
    return ("<TriggerCondition><Template>ConditionMonumentEventActive</Template><Values><Condition />"
            f"<ConditionMonumentEventsActive><MonumentEventsActive>{itens}</MonumentEventsActive>"
            "</ConditionMonumentEventsActive></Values></TriggerCondition>")


def gatilho(guid, nome, condicao, acoes_xml="", auto=True, repete=False, depois=None, rearme_s=None):
    """auto: registra sozinho no início da partida. repete: volta a valer logo depois de disparar.
    depois = (condição, ações): subgatilho avaliado só depois que a condição principal valeu.
    rearme_s: volta a valer esse tempo depois de disparar."""
    sub = ""
    if depois:
        sub = ("<SubTriggers><Item><SubTrigger><Template>AutoCreateTrigger</Template><Values><Trigger>"
               f"{depois[0]}{depois[1]}</Trigger></Values></SubTrigger></Item></SubTriggers>")
    if repete:
        sub += f"<ResetTrigger><Template>AutoCreateTrigger</Template><Values><Trigger>{COND_SEMPRE}</Trigger></Values></ResetTrigger>"
    elif rearme_s:
        sub += ("<ResetTrigger><Template>AutoCreateTrigger</Template><Values><Trigger>"
                f"{cond_tempo(rearme_s)}</Trigger></Values></ResetTrigger>")
    return asset("Trigger", guid, nome, f"""
        <Trigger>{condicao}{acoes_xml}{sub}</Trigger>
        <TriggerSetup>
          <AutoRegisterTrigger>{1 if auto else 0}</AutoRegisterTrigger>
          <UsedBySecondParties>0</UsedBySecondParties>
        </TriggerSetup>""")


# ---------------------------------------------------------------- prédio, setor e oferta
def predio(n):
    rapido = n["rapido"]
    custo = "".join(f"<Item><Ingredient>{g}</Ingredient><Amount>{q}</Amount></Item>" for g, q in n["custo_predio"])
    trava = "<Locked><DefaultLockedState>0</DefaultLockedState></Locked>" if rapido else "<Locked />"
    cfg = CFG_TRIBUNAL % 1
    return asset("Monument", BOLSA1, "Imperial Exchange - Phase 1 - Brokerage Office", f"""
        <Building>
          <BuildingCategoryName>100003</BuildingCategoryName>
          <AssociatedRegions>Moderate</AssociatedRegions>
          <SecondPartyRelevant>0</SecondPartyRelevant>
        </Building>
        <Blocking />
        <Cost><Costs>{custo}</Costs></Cost>
        <Object>
          <Variations><Item><Filename>{cfg}</Filename></Item><Item><Filename>{cfg}</Filename></Item></Variations>
        </Object>
        <Mesh />
        <Selection>
          <GUIType>MonumentEvent</GUIType>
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
        <FeedbackController />
        <Infolayer />
        <FactoryBase />
        <LogisticNode><TransporterCountMax>2</TransporterCountMax></LogisticNode>
        <Monument>
          <UnfinishedIcon>500422</UnfinishedIcon>
          <FinishedIcon>500421</FinishedIcon>
          <MonumentEventsCategories><Item><EventCategory>{CAT_FERROVIAS}</EventCategory></Item></MonumentEventsCategories>
          <AccessEventText>{TX['predio.abrir_ofertas']}</AccessEventText>
          <ShutdownText>6783</ShutdownText>
          <MonumentFluff>{TX['predio.descricao']}</MonumentFluff>
          <MonumentHeadline>{BOLSA1}</MonumentHeadline>
          <BackgroundImage>
            <Blueprint>data/ui/2kimages/main/assets16/monument_construction/monument_courtofjustice_00.png</Blueprint>
            <PhasePlanned>data/ui/2kimages/main/assets16/monument_construction/monument_courtofjustice_01.png</PhasePlanned>
            <PhaseFinished>data/ui/2kimages/main/assets16/monument_construction/monument_courtofjustice_02.png</PhaseFinished>
            <EventSelection>data/ui/2kimages/main/assets/monument_event/bg_monument_worldfair.png</EventSelection>
          </BackgroundImage>
          <ProgressbarHeight>150</ProgressbarHeight>
        </Monument>
        <Culture />
        <AmbientMoodProvider />
        <Maintenance><ConsumerPriorityAlarmed>2</ConsumerPriorityAlarmed></Maintenance>
        <Attackable>
          <AttackableType>IslandBuilding</AttackableType>
          <MaximumHitPoints>1000</MaximumHitPoints>
        </Attackable>
        <Pausable />
        <BuildingUnique />
        <UpgradeList />
        <Industrializable />
        <QuestObject />
        <Electrifiable />
        <BusActivation />""", descricao=TX["predio.descricao"])


def setor():
    return asset("MonumentEventCategory", CAT_FERROVIAS, "Imperial Exchange - Railways - Era 2", f"""
        <Text />
        <Locked />
        <MonumentEventCategory>
          <Events><Item><Event>{OF_LINHA}</Event></Item></Events>
          <PotentialCategoryReward>{TX['setor.ferrovias.retorno']}</PotentialCategoryReward>
          <CategoryDescriptionFluff>{TX['setor.ferrovias.descricao']}</CategoryDescriptionFluff>
          <CategoryBackground>data/ui/2kimages/main/assets/monument_event/bg_monument_event_architecture.png</CategoryBackground>
          <SizeSelectionBackground>data/ui/2kimages/main/assets/monument_event/monument_event_architecture.png</SizeSelectionBackground>
        </MonumentEventCategory>""")


def oferta(n):
    bens = "".join(
        f"<Item><MinAmount>10</MinAmount><MaxAmount>{q}</MaxAmount><GoodsOrPool>{g}</GoodsOrPool></Item>"
        for g, q in ((MADEIRA, 40), (TIJOLOS, 40), (VIGAS, 30))
    )
    faixas = "".join(
        # a preparação começa com 100 de atratividade: a primeira faixa extra pede 200 (teste da v0.1)
        f"<Item><Reward>{p}</Reward>" + (f"<NeededAttractiveness>{(i + 1) * 100}</NeededAttractiveness>" if i else "") + "</Item>"
        for i, p in enumerate(PREMIOS)
    )
    k = "oferta.linha_costeira."
    return asset("MonumentEvent", OF_LINHA, "Imperial Exchange - Coastal Branch Line (small)", f"""
        <Text />
        <Locked />
        <MonumentEvent>
          <PreparationTime>{n['preparo_s'] * 1000}</PreparationTime>
          <EventDuration>{n['duracao_s'] * 1000}</EventDuration>
          <NeededWorkforceAmount>0</NeededWorkforceAmount>
          <MaxUsableWorkforceAmount>0</MaxUsableWorkforceAmount>
          <DescriptionFluff>{TX[k + 'descricao']}</DescriptionFluff>
          <BackgroundPreparation>data/ui/2kimages/main/assets/monument_event/monument_event_preparation.png</BackgroundPreparation>
          <BackgroundRunning>data/ui/2kimages/main/assets/monument_event/monument_event_architecture.png</BackgroundRunning>
          <SelectionText>{TX[k + 'escolha']}</SelectionText>
          <RunningText>{TX[k + 'andamento']}</RunningText>
          <RewardText>{TX[k + 'resultado']}</RewardText>
          <PotentialEventReward>{TX[k + 'retorno']}</PotentialEventReward>
          <MaxPreparationAttractiveness>400</MaxPreparationAttractiveness>
          <MinPreparationAttractiveness>100</MinPreparationAttractiveness>
          <PreparationGoods>{bens}</PreparationGoods>
          <ShortSizeName>{TX[k + 'tamanho']}</ShortSizeName>
          <RewardThresholds>{faixas}</RewardThresholds>
          <ReduceAttractivenessPerMinute>30</ReduceAttractivenessPerMinute>
          <CooldownAfterEvent>0</CooldownAfterEvent>
          <MonumentEventTypeSwitch>{TIPO_EVENTO}</MonumentEventTypeSwitch>
          <MonumentVariations><Item><VariationIndex>1</VariationIndex></Item></MonumentVariations>
        </MonumentEvent>
        <Cost>
          <Costs><Item><Ingredient>{MOEDAS}</Ingredient><Amount>{n['aporte']}</Amount></Item></Costs>
        </Cost>""")


def premio(guid, valor):
    return asset("MonumentEventReward", guid, f"Imperial Exchange - return {valor}", f"""
        <Text />
        <Reward>
          <RewardAssets><Item><Reward>{MOEDAS}</Reward><Amount>{valor}</Amount></Item></RewardAssets>
        </Reward>""", icone=ICONE_MOEDAS)


# ---------------------------------------------------------------- jornal
PRIORIDADE = ("<StartValue>600</StartValue><LossOnPublish>0</LossOnPublish><RecoveryByInterval>0</RecoveryByInterval>"
              "<GainByNotPublished>0</GainByNotPublished><Minimum>0</Minimum><Maximum>700</Maximum>")


def artigo(guid, nome, chave):
    """Artigo do jornal normal. Quem publica é o rastreador de marca do jogo (sonda C 0.5.0)."""
    return asset("NewspaperArticle", guid, nome, f"""
        <NewspaperArticle>
          <Headline>{TX[chave + '.manchete']}</Headline>
          <Subline>{TX[chave + '.texto']}</Subline>
          <Image>{IMAGEM_ARTIGO}</Image>
          <Category>Progress</Category>
          <NewsPriority>{PRIORIDADE}</NewsPriority>
          <ArticleEffect>HappinessGlobal</ArticleEffect>
          <EffectValue>0</EffectValue>
        </NewspaperArticle>
        <Locked />
        <Trigger>{COND_SEMPRE}<ResetTrigger><IsBaseAutoCreateAsset>1</IsBaseAutoCreateAsset><Values><EmptyAutoCreateValue /></Values></ResetTrigger></Trigger>
        <TriggerSetup />""")


def especial(guid, nome, chave):
    return asset("NewspaperSpecialEditionArticle", guid, nome, f"""
        <NewspaperSpecialEditionArticle>
          <SpecialEditionHeadline>{TX[chave + '.manchete']}</SpecialEditionHeadline>
          <SpecialEditionSubline>{TX[chave + '.texto']}</SpecialEditionSubline>
          <SpecialEditionImage>{IMAGEM_ESPECIAL}</SpecialEditionImage>
        </NewspaperSpecialEditionArticle>""")


# ---------------------------------------------------------------- ciclo de mercado
def ciclo(n):
    """Calmaria → Euforia; Euforia → Pânico (40%) ou Calmaria; Pânico → Calmaria.

    Cada fase guarda a sua duração no contador de minutos ao entrar. O gatilho de fim só é
    armado 12 s depois (sonda B: armado no mesmo instante, lê o contador antigo e dispara na hora).
    Na entrada da Euforia já se sorteia a fase seguinte, e o fim de fase armado é o dessa fase.
    A previsão do Boletim acerta com a precisão da era (65%).
    """
    p = n["precisao"]

    def entra_calmaria():
        return [a_duracao(n["dur_cal"]), a_destrava(F_CAL), a_aviso(TX["aviso.calmaria"]), a_registra(ARM_CAL)]

    def entra_euforia():
        vai_panico = [a_registra(ARM_EUF_P),
                      a_sorteio(p, [a_aviso(TX["aviso.euforia.prev_panico"])], [a_aviso(TX["aviso.euforia.prev_calmaria"])])]
        vai_calmaria = [a_registra(ARM_EUF_C),
                        a_sorteio(p, [a_aviso(TX["aviso.euforia.prev_calmaria"])], [a_aviso(TX["aviso.euforia.prev_panico"])])]
        return [a_duracao(n["dur_euf"]), a_destrava(F_EUF), a_sorteio(n["chance_panico"], vai_panico, vai_calmaria)]

    def entra_panico():
        return [a_duracao(n["dur_pan"]), a_destrava(F_PAN), a_aviso(TX["aviso.panico"]),
                a_edicao_especial(ESP_PAN, ESP_FAIR), a_registra(ARM_PAN)]

    fim = cond_contador(C_MIN, "AtMost", 0)
    arma = lambda g, nome, alvo: gatilho(g, nome, cond_tempo(12), acoes(a_registra(alvo)), auto=False)
    liberar = (
        "" if n["rapido"] else
        gatilho(T_LIBERA, "Imperial Exchange - unlock the Brokerage Office with Artisans",
                cond_contador(POP_ARTESAOS, "AtLeast", n["artesaos_para_liberar"], "PopulationByLevel"),
                acoes(a_destrava(BOLSA1)))
    )
    return liberar + (
        gatilho(T_INICIO, "Imperial Exchange - cycle starts when the Brokerage Office is built",
                cond_contador(BOLSA1, "AtLeast", 1, "ObjectBuilt"),
                acoes(*entra_calmaria(), a_registra(T_TIQUE)))
        + gatilho(T_TIQUE, "Imperial Exchange - one minute of market phase", cond_tempo(n["tique_s"]),
                  acoes(a_soma(C_MIN, -1)), auto=False, repete=True)
        + arma(ARM_CAL, "Imperial Exchange - arm end of Calm", FIM_CAL)
        + arma(ARM_EUF_P, "Imperial Exchange - arm end of Boom (to Panic)", FIM_EUF_P)
        + arma(ARM_EUF_C, "Imperial Exchange - arm end of Boom (to Calm)", FIM_EUF_C)
        + arma(ARM_PAN, "Imperial Exchange - arm end of Panic", FIM_PAN)
        + gatilho(FIM_CAL, "Imperial Exchange - Calm ends: Boom", fim,
                  acoes(a_trava(F_CAL), *entra_euforia()), auto=False)
        + gatilho(FIM_EUF_P, "Imperial Exchange - Boom ends: Panic", fim,
                  acoes(a_trava(F_EUF), *entra_panico()), auto=False)
        + gatilho(FIM_EUF_C, "Imperial Exchange - Boom ends: Calm", fim,
                  acoes(a_trava(F_EUF), *entra_calmaria()), auto=False)
        + gatilho(FIM_PAN, "Imperial Exchange - Panic ends: Calm", fim,
                  acoes(a_trava(F_PAN), *entra_calmaria()), auto=False)
    )


def fechamento(n):
    """No fechamento da oferta, a fase do mercado decide o ajuste sobre o retorno base.

    O gatilho só vê a oferta em andamento (sonda A); o fechamento chega com uma espera igual à
    duração. Liga a marca FECHOU; três gatilhos permanentes leem FECHOU junto com a fase, pagam o
    ajuste e desligam FECHOU. Como só uma fase está ligada por vez, só um deles dispara.

    Rearme: no teste da v0.1, o rearme por tempo (ResetTrigger) contou a partir do fim do gatilho e
    deixou sem detecção uma oferta aberta logo depois da anterior. Agora T_OFERTA não tem rearme
    próprio: ao fechar, registra T_REARMA, que 5 s depois registra T_OFERTA de novo (padrão da
    sonda B: gatilhos que se registram um ao outro). A condição "em andamento" não pode ser negada.
    """
    return (
        gatilho(T_OFERTA, "Imperial Exchange - Coastal Branch Line closes", cond_oferta(OF_LINHA),
                depois=(cond_tempo(n["duracao_s"]), acoes(a_destrava(FECHOU), a_registra(T_REARMA))))
        + gatilho(T_REARMA, "Imperial Exchange - re-arm the offer closing", cond_tempo(5),
                  acoes(a_registra(T_OFERTA)), auto=False)
        + gatilho(T_FECHA_E, "Imperial Exchange - offer closed in the Boom", cond_marcas(FECHOU, F_EUF),
                  acoes(a_trava(FECHOU), a_soma(MOEDAS, n["bonus_euforia"]), a_aviso_fechamento(TX["fechamento.euforia"])),
                  repete=True)
        + gatilho(T_FECHA_P, "Imperial Exchange - offer closed in the Panic", cond_marcas(FECHOU, F_PAN),
                  acoes(a_trava(FECHOU), a_soma(MOEDAS, n["perda_panico"]), a_aviso_fechamento(TX["fechamento.panico"])),
                  repete=True)
        + gatilho(T_FECHA_C, "Imperial Exchange - offer closed in the Calm", cond_marcas(FECHOU, F_CAL),
                  acoes(a_trava(FECHOU), a_aviso_fechamento(TX["fechamento.calmaria"])),
                  repete=True)
    )


# ---------------------------------------------------------------- montagem
def monta(n):
    textos = "".join(texto_asset(g, f"Imperial Exchange - text {k}") for k, g in TX.items())
    marcas = (marca(F_CAL, "Imperial Exchange - phase Calm") + marca(F_EUF, "Imperial Exchange - phase Railway Boom")
              + marca(F_PAN, "Imperial Exchange - phase Panic") + marca(FECHOU, "Imperial Exchange - an offer just closed"))
    ofertas = setor() + oferta(n) + "".join(premio(g, v) for g, v in zip(PREMIOS, n["retornos"]))
    jornal = (artigo(ART_CAL, "Imperial Exchange - article: Calm", "artigo.calmaria")
              + artigo(ART_EUF, "Imperial Exchange - article: Railway Boom", "artigo.euforia")
              + artigo(ART_PAN, "Imperial Exchange - article: Panic", "artigo.panico")
              + especial(ESP_PAN, "Imperial Exchange - special edition: Panic", "especial.panico")
              + especial(ESP_FAIR, "Imperial Exchange - special edition: Fairweather", "especial.fairweather"))
    menus = [MENU_FAZENDEIROS] if n["rapido"] else [MENU_ARTESAOS]
    menu_ops = "".join(
        f'\n  <ModOp Type="add" GUID="{m}" Path="/Values/ConstructionCategory/BuildingList">'
        f"\n    <Item><Building>{BOLSA1}</Building></Item>\n  </ModOp>" for m in menus
    )
    rastreador = "".join(
        f"\n    <Item><UnlockAsset>{f}</UnlockAsset><Article>{a}</Article></Item>"
        for f, a in ((F_CAL, ART_CAL), (F_EUF, ART_EUF), (F_PAN, ART_PAN))
    )
    return f"""<ModOps>
  <!-- Imperial Exchange (Bolsa do Império) {VERSAO}{' RAPIDO (teste)' if n['rapido'] else ''}: gerado por mod/tools/gera_mod.py. Não editar à mão. -->
  <ModOp Type="addNextSibling" GUID="{MOEDAS}">{contador(C_MIN, "Imperial Exchange - minutes left in the market phase")}
  </ModOp>
  <ModOp Type="addNextSibling" GUID="{FEIRA_MUNDIAL_FINAL}">{predio(n)}
  </ModOp>
  <ModOp Type="addNextSibling" GUID="{CATEGORIA_FEIRA}">{ofertas}{marcas}{textos}{jornal}
  </ModOp>
  <ModOp Type="addNextSibling" GUID="{GATILHO_VANILLA}">{ciclo(n)}{fechamento(n)}
  </ModOp>{menu_ops}
  <ModOp Type="add" GUID="{RASTREADOR_MARCA}" Path="/Values/UnlockNewsTracker/UnlockNews">{rastreador}
  </ModOp>{jornal_rapido(n)}
</ModOps>
"""


def jornal_rapido(n):
    """Só no teste: jornal a cada 2 a 2,5 minutos, como na sonda C."""
    if not n["rapido"]:
        return ""
    return "".join(
        f'\n  <ModOp Type="replace" GUID="{JORNAL_CONFIG}" Path="/Values/NewspaperBalancing/NewspaperIntervalConfig/{f}/{c}">'
        f"\n    <{c}>{v}</{c}>\n  </ModOp>"
        for f in ("EarlyGame", "EarlyMidGame", "MidGame", "LateMidGame", "LateGame", "EndGame")
        for c, v in (("MinNewspaperInterval", 120000), ("MaxNewspaperInterval", 150000))
    )


def xml_textos_add(textos):
    linhas = "".join(f"    <Text>\n      <GUID>{g}</GUID>\n      <Text>{esc(s)}</Text>\n    </Text>\n"
                     for g, s in sorted(textos.items()))
    return f'<ModOps>\n  <ModOp Type="add" Path="/TextExport/Texts">\n{linhas}  </ModOp>\n</ModOps>\n'


def xml_textos_troca(textos):
    """Troca os textos em inglês pelos em português só se a tradução PT-BR do jogo estiver ativa.
    O submod sempre carrega com o mod pai; a condição por ModID é a forma oficial do mod loader."""
    ops = "".join(
        f'    <ModOp Type="replace" Path="/TextExport/Texts/Text[GUID=\'{g}\']/Text">\n'
        f"      <Text>{esc(s)}</Text>\n    </ModOp>\n" for g, s in sorted(textos.items())
    )
    return f'<ModOps>\n  <Group Condition="#{MOD_TRADUCAO}">\n{ops}  </Group>\n</ModOps>\n'


def grava(caminho, conteudo):
    if caminho.endswith(".xml"):
        xml.dom.minidom.parseString(conteudo.encode("utf-8"))      # falha aqui se o XML estiver malformado
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rapido", action="store_true", help="tempos curtos e prédio liberado (só para teste)")
    ap.add_argument("--saida", default=os.path.normpath(os.path.join(AQUI, "..", "build")))
    args = ap.parse_args()
    n = dict(NUMEROS, rapido=args.rapido)
    if args.rapido:
        n.update(RAPIDO)
    raiz = os.path.join(args.saida, PASTA)
    versao = VERSAO + ("-rapido" if args.rapido else "")

    assets = monta(n)
    grava(os.path.join(raiz, "data/config/export/main/asset/assets.xml"), assets)
    grava(os.path.join(raiz, "data/config/gui/texts_english.xml"), xml_textos_add(textos_por_guid("en")))
    modinfo = {
        "Version": versao,
        "ModID": MOD_ID,
        "Category": {"English": "Gameplay"},
        "ModName": {"English": "Imperial Exchange (Bolsa do Império)"},
        "Description": {"English": TEXTOS["mod.descricao"]["en"]},
        "CreatorName": "leandrodaf",
        "DLCDependencies": [],
        "ModDependencies": [],
        "IncompatibleIds": [],
        "LoadAfterIds": [],
    }
    grava(os.path.join(raiz, "modinfo.json"), json.dumps(modinfo, ensure_ascii=False, indent=2) + "\n")

    raiz_pt = os.path.join(raiz, PASTA_PT)
    grava(os.path.join(raiz_pt, "data/config/gui/texts_english.xml"), xml_textos_troca(textos_por_guid("pt")))
    modinfo_pt = {
        "Version": versao,
        "ModID": MOD_ID_PT,
        "Category": {"English": "Translation"},
        "ModName": {"English": "Imperial Exchange - textos em português"},
        "Description": {"English": TEXTOS["mod.descricao"]["pt"]},
        "CreatorName": "leandrodaf",
        "DLCDependencies": [],
        "ModDependencies": [],
        "IncompatibleIds": [],
        "LoadAfterIds": [MOD_ID, MOD_TRADUCAO],
    }
    grava(os.path.join(raiz_pt, "modinfo.json"), json.dumps(modinfo_pt, ensure_ascii=False, indent=2) + "\n")
    print(f"gerado {versao} em {raiz} | {assets.count('<Asset>')} assets; {len(textos_por_guid('en'))} textos")


if __name__ == "__main__":
    main()
