#!/usr/bin/env python3
"""Gera o mod Imperial Exchange (Bolsa do Império) a partir do desenho no vault.

Uso:
  python3 mod/tools/gera_mod.py            versão normal (tempos de jogo de verdade)
  python3 mod/tools/gera_mod.py --rapido   versão de teste: tempos curtos, fases liberadas cedo

Saída: mod/build/<pasta do mod>/ (com o pacote de textos em português numa subpasta).

v0.1 (protótipo, Roadmap fase 2), testada no jogo em 17/12/2026:
  - Fase 1 da Bolsa: Escritório de Corretagem, monumento com a tela de ofertas (D7, D27, D28).
  - Ciclo de mercado com Calmaria, Euforia das Ferrovias e Pânico (D12, sonda B).
  - Boletim: notificação lateral, artigo no jornal pelo rastreador de marca, edição especial no Pânico (D29).
  - Uma oferta de ponta a ponta, com bônus e perda no fechamento (D30).
v0.2 (informação completa, Roadmap fase 3):
  - Fases 2 e 3 da Bolsa (Sala do Telégrafo, Pregão) pela melhoria do próprio prédio; marcas de era.
  - Ofertas média e grande de Ferrovias; bônus da Euforia por tamanho e era.
  - Previsão com a precisão da era (65, 85, 95%).
  - Painel: fase do mercado no título do painel e no tooltip do menu de construção.
  - Efeito leve das fases (D11) por buff de tempo limitado.
  - Textos próprios na tela de ofertas; ícone e imagens do jornal novos.
  - Rivais de IA no texto (D8): módulo rivais.py.
Números marcados com ⚠️ no vault são rascunho e estão todos no bloco NUMEROS abaixo.
Saves da v0.1 não migram: os gatilhos do ciclo mudaram de código (o save guarda o código antigo).
"""
import argparse
import json
import os
import sys
import xml.dom.minidom

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from textos_v02 import TEXTOS  # noqa: E402

VERSAO = "0.2.0"
MOD_ID = "imperial-exchange"
MOD_ID_PT = "imperial-exchange-ptbr"
MOD_TRADUCAO = "traducao-ptbr-completa"     # tradução PT-BR do jogo (D17)
PASTA = "[Gameplay] Imperial Exchange (Bolsa do Imperio)"
PASTA_PT = "[PT-BR] Imperial Exchange - textos em portugues"

# ---------------------------------------------------------------- faixa de GUIDs
# Faixa 2.001.300.000–2.001.309.999, pedida em anno-mods/GuidRanges#179 (17/12/2026).
BASE = 2001300000
FAIXA = (BASE, BASE + 9999)


def G(n):
    assert 0 <= n < 1000
    return BASE + n


# Mapa da faixa (mil primeiros):
#   1–3 prédios · 10–12 setores · 20–22 ofertas · 30–33 e 100–107 prêmios · 40–59 marcas e contadores
#   60–79 e 120–147 gatilhos do núcleo (71 proibido) · 80–86 jornal · 90–93 mapas e buffs
#   200–499 textos soltos · 500–699 rivais (assets) · 700–799 rivais (textos)
BOLSA1, BOLSA2, BOLSA3 = G(1), G(2), G(3)      # Escritório de Corretagem, Sala do Telégrafo, Pregão
CAT_F1, CAT_F2, CAT_F3 = G(10), G(11), G(12)   # setor Ferrovias como cada fase o mostra
OF_P, OF_M, OF_G = G(20), G(21), G(22)         # Linha Férrea Costeira, Transcontinental, Grande Tronco
PREMIOS = {"P": [G(30), G(31), G(32), G(33)],
           "M": [G(100), G(101), G(102), G(103)],
           "G": [G(104), G(105), G(106), G(107)]}
F_CAL, F_EUF, F_PAN = G(40), G(41), G(42)      # marcas de fase (uma ligada por vez)
PREV_CAL, PREV_PAN = G(43), G(44)              # previsão anunciada na Euforia (para o painel)
FECHOU = {"P": G(45), "M": G(46), "G": G(47)}  # marca de passagem: a oferta acabou de fechar
C_MIN, C_FASE = G(50), G(51)                   # minutos na fase; fase 1/2/3 (G(48), G(49), G(52), G(53): aposentados no teste da v0.2)
ERA2, ERA3, ERA4 = G(55), G(56), G(57)         # marcas de era (fase do prédio), uma por vez
PEDE_PAN, PEDE_CAL = G(58), G(59)              # pedido de previsão: a era responde com a sua precisão
T_LIBERA, T_INICIO, T_TIQUE = G(60), G(61), G(62)
ARM_CAL, ARM_EUF_P, ARM_EUF_C, ARM_PAN = G(63), G(64), G(65), G(66)
FIM_CAL, FIM_EUF_P, FIM_EUF_C, FIM_PAN = G(67), G(68), G(69), G(70)
# G(71) foi o fechamento com rearme por tempo (v0.1); G(72)–G(74) os pagamentos da v0.1: não reusar
DETECTA = {"P": (G(76), G(75)), "M": (G(122), G(123)), "G": (G(124), G(125))}   # (detecção, rearme)
T_LIBERA2, T_LIBERA3, T_ERA2, T_ERA3, T_ERA4 = G(77), G(78), G(79), G(120), G(121)
ART_CAL, ART_EUF, ART_PAN = G(80), G(81), G(82)
ESP_PAN, ESP_FAIR = G(85), G(86)
MAP_FASE, MAP_DUR = G(90), G(91)
BUFF_EUF, BUFF_PAN = G(92), G(93)
G_PAGA0, G_PREV0 = 130, 142                    # pagamentos G(130)–G(141); previsão G(142)–G(147)
TXT0 = 200                                     # textos soltos: G(200) em diante

# ---------------------------------------------------------------- jogo base
MOEDAS = 1010017
MADEIRA, TIJOLOS, VIGAS = 1010196, 1010205, 1010218
CARVAO, MOTORES, JANELAS, CONCRETO = 1010226, 1010224, 1010207, 1010202
MO_ARTESAOS, MO_ENGENHEIROS = 1010116, 1010117           # mão de obra
POP_ARTESAOS, POP_ENGENHEIROS, POP_INVESTIDORES = 15000002, 15000003, 15000004
USINA_PETROLEO = 100780                        # liberada junto com o primeiro Engenheiro
MENU_FAZENDEIROS, MENU_ARTESAOS = 25000189, 25000191
FEIRA_MUNDIAL_FINAL = 1010492                  # pontos de encaixe dos assets novos
CATEGORIA_FEIRA = 17003
GATILHO_VANILLA = 130248
RASTREADOR_MARCA = 140093                      # UnlockNewsTracker
TIPO_EVENTO = 227868                           # MonumentEventTypeSwitch "Architectural" (áudio)
ICONE_AVISO = 500894                           # Newspaper Icon (a v0.1 usava um campo de flores)
ICONE_MOEDAS = "data/ui/2kimages/main/icons/icon_resource_money_4.png"
IMAGEM = {"cal": 142235, "euf": 141280, "pan": 142240}   # NewspaperImage: economia, vigas de aço, crise
IMAGEM_ESPECIAL = 140723
CFG_TRIBUNAL = "data/graphics/campaign/buildings/courthouse/courthouse_0%d.cfg"   # D22: protótipo
IMG_TRIBUNAL = "data/ui/2kimages/main/assets16/monument_construction/monument_courtofjustice_%s.png"
INFOTIP_MENU = 25000020                        # tooltip do menu de construção
ALVOS_FERROVIA = (1010296, 1010297, 1010298, 1010304, 1010305)   # vigas, aço, carvão, minas
RESIDENCIAS_INVESTIDORES = 194026              # pool "all investor residences" (inclui arranha-céus)

# ---------------------------------------------------------------- números ⚠️ (vault: Precisão da Previsão, Catálogo)
NUMEROS = {
    "aporte": {"P": 50000, "M": 200000, "G": 1000000},
    "retornos": {"P": [54000, 55000, 56500, 58000],            # faixas pela atratividade (+8% na base)
                 "M": [216000, 220000, 226000, 232000],
                 "G": [1080000, 1100000, 1130000, 1160000]},
    "bonus": {("P", 2): 10000, ("P", 3): 3500, ("P", 4): 1000,   # o bônus encolhe quando a informação melhora
              ("M", 3): 14000, ("M", 4): 4000, ("G", 4): 20000},
    "perda": {"P": -19000, "M": -76000, "G": -380000},
    "preparo_s": 300,
    "duracao_s": 1500,                 # preparo + duração ≈ 30 min
    "tique_s": 60,                     # um tique = um minuto de fase
    "dur_cal": (30, 40, 50),           # minutos, sorteados com chances iguais
    "dur_euf": (20, 25, 30),
    "dur_pan": (10, 15, 20),
    "chance_panico": 40,               # Euforia → Pânico; o resto volta à Calmaria
    "precisao_era": {2: 65, 3: 85, 4: 95},   # D9, D10
    "custo_predio": [(MOEDAS, 30000), (MADEIRA, 30), (TIJOLOS, 40)],
    "artesaos_para_liberar": 1,
    "engenheiros_para_liberar": 1,
    "investidores_para_liberar": 1,
    # obra da melhoria: (insumos por ciclo, CycleTime s, MicrophaseCount, (mão de obra, qtd)); None = 5 min sem material
    "obra_1_2": ([(VIGAS, 3), (JANELAS, 2)], 60, 10, (MO_ARTESAOS, 200)),
    "obra_2_3": ([(CONCRETO, 3), (JANELAS, 3)], 60, 10, (MO_ENGENHEIROS, 200)),
    "efeito_ms": 600000,               # efeito leve: até 10 minutos (D11)
    "efeito_produtividade": 5,         # % na indústria do setor durante a Euforia
    "efeito_satisfacao": -5,           # satisfação dos Investidores durante o Pânico
    "rival_acerto": {"facil": 55, "medio": 65, "dificil": 85},
    "dur_faixas": (10, 20),            # minutos: abaixo de 10 curta, de 10 a 19 média, 20 ou mais longa
}
RAPIDO = {
    "preparo_s": 30, "duracao_s": 60, "tique_s": 5, "custo_predio": [(MOEDAS, 30000)],
    "dur_euf": (40, 45, 50), "dur_pan": (30, 35, 40),   # Euforia e Pânico mais longos que a oferta
    "aporte": {"P": 50000, "M": 20000, "G": 30000},     # a partida de teste não tem milhões
    "retornos": {"P": [54000, 55000, 56500, 58000], "M": [21600, 22000, 22600, 23200],
                 "G": [32400, 33000, 33900, 34800]},
    "bonus": {("P", 2): 10000, ("P", 3): 3500, ("P", 4): 1000, ("M", 3): 1400, ("M", 4): 400, ("G", 4): 600},
    "perda": {"P": -19000, "M": -7600, "G": -11400},
    "obra_1_2": None, "obra_2_3": None,
    "libera2_s": 120, "libera3_s": 240,                 # fases 2 e 3 destravadas por tempo
    "efeito_ms": 120000,
    "dur_faixas": (35, 45),
    # só para ver o buff na partida de teste, que só tem Camponeses: madeireira e pesqueiro (Euforia), casa de camponês (Pânico)
    "alvos_teste": {"euf": (1010266, 1010278), "pan": (1010343,)},
}
JORNAL_CONFIG = 140066                         # NewspaperBalancing: só a versão rápida mexe

TAM = {  # tamanho: (oferta, chave de texto, nome no XML)
    "P": (OF_P, "linha_costeira", "Coastal Branch Line (small)"),
    "M": (OF_M, "transcontinental", "Transcontinental Railway (medium)"),
    "G": (OF_G, "grande_tronco", "Imperial Grand Trunk (large)"),
}
ERAS_DO_TAM = {"P": (2, 3, 4), "M": (3, 4), "G": (4,)}
MARCA_ERA = {2: ERA2, 3: ERA3, 4: ERA4}
BENS = {"P": ((MADEIRA, 40), (TIJOLOS, 40), (VIGAS, 30)),
        "M": ((MADEIRA, 80), (TIJOLOS, 80), (VIGAS, 60), (CARVAO, 60)),
        "G": ((MADEIRA, 160), (TIJOLOS, 160), (VIGAS, 120), (CARVAO, 120), (MOTORES, 40))}


def texto_fechamento(t, fase, era=None):
    """Chave do aviso de fechamento. A pequena na Era 2 usa as chaves da v0.1."""
    if t == "P" and (fase != "euforia" or era == 2):
        return f"fechamento.{fase}"
    chave = f"fechamento.{TAM[t][1]}.{fase}"
    return chave + (f".e{era}" if fase == "euforia" else "")


# ---------------------------------------------------------------- textos
CHAVES_ASSET = {                 # textos que vão no GUID do próprio asset
    "predio.nome": [BOLSA1],
    "predio2.nome": [BOLSA2],
    "predio3.nome": [BOLSA3],
    "setor.ferrovias.nome": [CAT_F1, CAT_F2, CAT_F3],
    "oferta.linha_costeira.nome": [OF_P],
    "oferta.transcontinental.nome": [OF_M],
    "oferta.grande_tronco.nome": [OF_G],
    "premio.base.nome": PREMIOS["P"] + PREMIOS["M"] + PREMIOS["G"],
    "buff.euforia.nome": [BUFF_EUF],
    "buff.panico.nome": [BUFF_PAN],
}
SOLTOS = [k for k in TEXTOS if k not in CHAVES_ASSET and k != "mod.descricao"]
TX = {k: G(TXT0 + i) for i, k in enumerate(SOLTOS)}
assert TXT0 + len(SOLTOS) <= 500, "textos soltos passaram de G(499)"

EST = lambda g: f"[Economy MetaStorage StorageAmount({g})]"   # noqa: E731  contador (sonda C)
LIG = lambda g: f"[Unlock IsUnlocked({g})]"                    # noqa: E731  marca (sonda C)
EXPR = {"{FASE}": f"[AssetForValue({MAP_FASE}, {EST(C_FASE)}) Text]",
        "{FAIXA}": f"[AssetForValue({MAP_DUR}, {EST(C_MIN)}) Text]",
        "{MIN}": EST(C_MIN)}


def dinamico(s):
    for k, v in EXPR.items():
        s = s.replace(k, v)
    return s


def textos_por_guid(idioma, extras=None):
    out = {}
    for k, guids in CHAVES_ASSET.items():
        for g in guids:
            out[g] = TEXTOS[k][idioma]
    for k, g in TX.items():
        out[g] = dinamico(TEXTOS[k][idioma])
    for g, t in (extras or {}).items():
        out[g] = t[idioma]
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


def a_aviso(texto_guid, titulo=None, icone=ICONE_AVISO):
    """Notificação lateral do Boletim (testada na sonda C: não abre tela)."""
    titulo = titulo or TX["aviso.titulo"]
    return acao(
        "ActionNotification",
        "<ActionNotification><Notification><IsBaseAutoCreateAsset>1</IsBaseAutoCreateAsset><Values>"
        f"<SideNotification><IconAsset>{icone}</IconAsset><NotificationSideTitle>{titulo}"
        "</NotificationSideTitle><FilterType>Items</FilterType><HasJumpLocation>0</HasJumpLocation></SideNotification>"
        f"<BaseNotification><NotificationText>{texto_guid}</NotificationText></BaseNotification>"
        "<NotificationSubtitle /></Values></Notification></ActionNotification>",
    )


def a_aviso_fechamento(texto_guid):
    return a_aviso(texto_guid, titulo=TX["fechamento.titulo"])


def a_edicao_especial(*artigos):
    itens = "".join(f"<Item><Article>{a}</Article></Item>" for a in artigos)
    return acao("ActionForceNewspaper", f"<ActionForceNewspaper><Articles>{itens}</Articles>"
                "<OpenNewspaperUI>1</OpenNewspaperUI><OpenNewspaperType>SpecialEdition</OpenNewspaperType>"
                "</ActionForceNewspaper>")


def a_buff(guid, ms, liga=True):
    """Liga um buff com prazo (o tempo tira sozinho) ou desliga (sem AddBuff: 143800, 139898)."""
    corpo = f"<BuffAsset>{guid}</BuffAsset>"
    corpo += (f"<AddBuff>1</AddBuff><BuffProcessingParticipant>1</BuffProcessingParticipant><BuffTimeout>{ms}</BuffTimeout>"
              if liga else "<BuffProcessingParticipant>1</BuffProcessingParticipant>")
    return acao("ActionBuff", f"<ActionBuff>{corpo}</ActionBuff>")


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
    rearme_s: volta a valer esse tempo depois de disparar (conta do fim do gatilho; ver D30)."""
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


# ---------------------------------------------------------------- prédio (três fases), setor e ofertas
def fase(n, guid, nome, etapa, categoria, titulo, fluff, alvo=None, fundo=None, obra=None,
         trava="<Locked />", custo="<Cost><Costs /></Cost>", descricao=None):
    """Uma fase da Bolsa (D28). A fase seguinte é o UpgradeTarget (como o Tribunal do jogo, sonda A);
    a obra da passagem (materiais e mão de obra) fica na fase de origem.
    titulo: texto dinâmico com a fase do mercado. Vai na linha de baixo do nome do painel
    (BuildingCategoryName): no teste da v0.2, o painel e a tela de ofertas mostram o nome do prédio,
    não o MonumentHeadline, e o nome dinâmico apareceria cru na tela de ofertas (sonda C)."""
    cfg = CFG_TRIBUNAL % etapa
    if obra:
        insumos, ciclo_s, micro, (mo, qtd) = obra
        fabrica = ("<FactoryBase><FactoryInputs>" + "".join(
            f"<Item><Product>{g}</Product><Amount>{q}</Amount><StorageAmount>{q * micro}</StorageAmount></Item>"
            for g, q in insumos) + f"</FactoryInputs><CycleTime>{ciclo_s}</CycleTime></FactoryBase>")
        manut = (f"<Maintenance><Maintenances><Item><Product>{mo}</Product><Amount>{qtd}</Amount>"
                 "<ShutdownThreshold>0.4</ShutdownThreshold></Item></Maintenances>"
                 "<ConsumerPriorityAlarmed>2</ConsumerPriorityAlarmed></Maintenance>")
        micro_xml = f"<MicrophaseCount>{micro}</MicrophaseCount>"
    else:
        fabrica, micro_xml = "<FactoryBase />", ""
        manut = "<Maintenance><ConsumerPriorityAlarmed>2</ConsumerPriorityAlarmed></Maintenance>"
    alvo_xml = f"<UpgradeTarget>{alvo}</UpgradeTarget>" if alvo else ""
    if fundo:                                    # fase com seguinte: (planejada, pronta)
        img = (f"<Blueprint>{IMG_TRIBUNAL % '00'}</Blueprint><PhasePlanned>{IMG_TRIBUNAL % fundo[0]}</PhasePlanned>"
               f"<PhaseFinished>{IMG_TRIBUNAL % fundo[1]}</PhaseFinished>")
    else:                                        # fase final, como o Tribunal pronto (101952)
        img = f"<Blueprint>{IMG_TRIBUNAL % '06'}</Blueprint>"
    return asset("Monument", guid, nome, f"""
        <Building>
          <BuildingCategoryName>{titulo}</BuildingCategoryName>
          <AssociatedRegions>Moderate</AssociatedRegions>
          <SecondPartyRelevant>0</SecondPartyRelevant>
        </Building>
        <Blocking />
        {custo}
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
        {fabrica}
        <LogisticNode><TransporterCountMax>2</TransporterCountMax></LogisticNode>
        <Monument>
          {alvo_xml}{micro_xml}
          <UnfinishedIcon>500422</UnfinishedIcon>
          <FinishedIcon>500421</FinishedIcon>
          <MonumentEventsCategories><Item><EventCategory>{categoria}</EventCategory></Item></MonumentEventsCategories>
          <AccessEventText>{TX['predio.abrir_ofertas']}</AccessEventText>
          <ShutdownText>6783</ShutdownText>
          <MonumentFluff>{fluff}</MonumentFluff>
          <MonumentHeadline>{guid}</MonumentHeadline>
          <BackgroundImage>{img}
            <EventSelection>data/ui/2kimages/main/assets/monument_event/bg_monument_worldfair.png</EventSelection>
          </BackgroundImage>
          <EventUITexts>
            <MissingElectricityDescription>14582</MissingElectricityDescription>
            <SelectEventTheme>{TX['ui.escolha_setor']}</SelectEventTheme>
            <SelectEventSize>{TX['ui.escolha_tamanho']}</SelectEventSize>
            <PreparationAttractivenessHeader>{TX['ui.atratividade']}</PreparationAttractivenessHeader>
            <RewardHeader>{TX['ui.maior_retorno']}</RewardHeader>
            <EventConclusionText>{TX['ui.conclusao']}</EventConclusionText>
            <InvestmentContribution>22046</InvestmentContribution>
          </EventUITexts>
          <ProgressbarHeight>150</ProgressbarHeight>
        </Monument>
        <Culture />
        <AmbientMoodProvider />
        {manut}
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
        <BusActivation />""", descricao=descricao)


def predios(n):
    custo1 = "<Cost><Costs>" + "".join(f"<Item><Ingredient>{g}</Ingredient><Amount>{q}</Amount></Item>"
                                       for g, q in n["custo_predio"]) + "</Costs></Cost>"
    livre = "<Locked><DefaultLockedState>0</DefaultLockedState></Locked>"
    return (
        fase(n, BOLSA1, "Imperial Exchange - Phase 1 - Brokerage Office", 1, CAT_F1,
             TX["painel.titulo.f1"], TX["predio.descricao"], alvo=BOLSA2, fundo=("01", "02"),
             obra=n["obra_1_2"], custo=custo1, trava=livre if n["rapido"] else "<Locked />",
             descricao=TX["predio.descricao"])
        + fase(n, BOLSA2, "Imperial Exchange - Phase 2 - Telegraph Room", 3, CAT_F2,
               TX["painel.titulo.f2"], TX["predio2.descricao"], alvo=BOLSA3, fundo=("03", "04"),
               obra=n["obra_2_3"], descricao=TX["predio2.descricao"])
        + fase(n, BOLSA3, "Imperial Exchange - Phase 3 - Trading Floor", 4, CAT_F3,
               TX["painel.titulo.f3"], TX["predio3.descricao"], descricao=TX["predio3.descricao"])
    )


def setor(guid, nome, ofertas):
    itens = "".join(f"<Item><Event>{o}</Event></Item>" for o in ofertas)
    return asset("MonumentEventCategory", guid, nome, f"""
        <Text />
        <Locked />
        <MonumentEventCategory>
          <Events>{itens}</Events>
          <PotentialCategoryReward>{TX['setor.ferrovias.retorno']}</PotentialCategoryReward>
          <CategoryDescriptionFluff>{TX['setor.ferrovias.descricao']}</CategoryDescriptionFluff>
          <CategoryBackground>data/ui/2kimages/main/assets/monument_event/bg_monument_event_architecture.png</CategoryBackground>
          <SizeSelectionBackground>data/ui/2kimages/main/assets/monument_event/monument_event_architecture.png</SizeSelectionBackground>
        </MonumentEventCategory>""")


def setores():
    # Cada fase mostra a mesma categoria com mais tamanhos (D27); a mesma oferta em duas categorias
    # passou na sonda A.
    return (setor(CAT_F1, "Imperial Exchange - Railways - Era 2", [OF_P])
            + setor(CAT_F2, "Imperial Exchange - Railways - Era 3", [OF_P, OF_M])
            + setor(CAT_F3, "Imperial Exchange - Railways - Era 4", [OF_P, OF_M, OF_G]))


def oferta(n, t):
    guid, chave, nome = TAM[t]
    bens = "".join(
        f"<Item><MinAmount>10</MinAmount><MaxAmount>{q}</MaxAmount><GoodsOrPool>{g}</GoodsOrPool></Item>"
        for g, q in BENS[t]
    )
    faixas = "".join(
        # a preparação começa com 100 de atratividade: a primeira faixa extra pede 200 (teste da v0.1)
        f"<Item><Reward>{p}</Reward>" + (f"<NeededAttractiveness>{(i + 1) * 100}</NeededAttractiveness>" if i else "") + "</Item>"
        for i, p in enumerate(PREMIOS[t])
    )
    k = f"oferta.{chave}."
    return asset("MonumentEvent", guid, f"Imperial Exchange - {nome}", f"""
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
          <Costs><Item><Ingredient>{MOEDAS}</Ingredient><Amount>{n['aporte'][t]}</Amount></Item></Costs>
        </Cost>""")


def premio(guid, valor):
    return asset("MonumentEventReward", guid, f"Imperial Exchange - return {valor}", f"""
        <Text />
        <Reward>
          <RewardAssets><Item><Reward>{MOEDAS}</Reward><Amount>{valor}</Amount></Item></RewardAssets>
        </Reward>""", icone=ICONE_MOEDAS)


# ---------------------------------------------------------------- efeito leve (D11)
def buffs(n):
    extra = n.get("alvos_teste", {"euf": (), "pan": ()})
    alvos = "".join(f"<Item><GUID>{g}</GUID></Item>" for g in ALVOS_FERROVIA + extra["euf"])
    alvos_pan = "".join(f"<Item><GUID>{g}</GUID></Item>" for g in (RESIDENCIAS_INVESTIDORES,) + extra["pan"])
    return (
        asset("GuildhouseBuff", BUFF_EUF, "Imperial Exchange - Railway Boom buff", f"""
        <ItemEffect><EffectTargets>{alvos}</EffectTargets></ItemEffect>
        <Text />
        <FactoryUpgrade><ProductivityUpgrade><Value>{n['efeito_produtividade']}</Value><Percental>1</Percental></ProductivityUpgrade></FactoryUpgrade>
        <BuildingUpgrade />
        <Buff />""", descricao=TX["buff.euforia.descricao"],
              icone="data/ui/2kimages/main/3dicons/newspaper/icon_productivity_green.png")
        + asset("TownhallBuff", BUFF_PAN, "Imperial Exchange - Panic buff", f"""
        <ItemEffect><EffectTargets>{alvos_pan}</EffectTargets></ItemEffect>
        <Text />
        <BuildingUpgrade />
        <Buff />
        <PopulationUpgrade />
        <ResidenceUpgrade><AdditionalHappiness>{n['efeito_satisfacao']}</AdditionalHappiness></ResidenceUpgrade>""",
                descricao=TX["buff.panico.descricao"],
                icone="data/ui/2kimages/main/3dicons/effects_highlife/icon_buff_dlc09_02.png")
    )


# ---------------------------------------------------------------- jornal
PRIORIDADE = ("<StartValue>600</StartValue><LossOnPublish>0</LossOnPublish><RecoveryByInterval>0</RecoveryByInterval>"
              "<GainByNotPublished>0</GainByNotPublished><Minimum>0</Minimum><Maximum>700</Maximum>")


def artigo(guid, nome, chave, imagem):
    """Artigo do jornal normal. Quem publica é o rastreador de marca do jogo (sonda C 0.5.0).
    O efeito do mercado vem do buff (D11), não do artigo: o efeito de artigo dura a edição inteira."""
    return asset("NewspaperArticle", guid, nome, f"""
        <NewspaperArticle>
          <Headline>{TX[chave + '.manchete']}</Headline>
          <Subline>{TX[chave + '.texto']}</Subline>
          <Image>{imagem}</Image>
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
def ciclo(n, rv):
    """Calmaria → Euforia; Euforia → Pânico (40%) ou Calmaria; Pânico → Calmaria.

    Cada fase guarda a sua duração no contador de minutos ao entrar. O gatilho de fim só é
    armado 12 s depois (sonda B: armado no mesmo instante, lê o contador antigo e dispara na hora).
    Na entrada da Euforia já se sorteia a fase seguinte e liga-se um pedido de previsão; a era do
    prédio responde com a sua precisão (previsao()).
    C_FASE (1 Calmaria, 2 Euforia, 3 Pânico) anda por somas fixas: não há ação "definir valor".
    O efeito leve liga na entrada da fase, com prazo, e desliga na saída.
    rv: ações extras dos rivais na entrada da Euforia e do Pânico.
    """
    ms = n["efeito_ms"]

    def entra_calmaria():
        return [a_duracao(n["dur_cal"]), a_destrava(F_CAL), a_aviso(TX["aviso.calmaria"]), a_registra(ARM_CAL)]

    def entra_euforia():
        vai_panico = [a_registra(ARM_EUF_P), a_destrava(PEDE_PAN)]
        vai_calmaria = [a_registra(ARM_EUF_C), a_destrava(PEDE_CAL)]
        return [a_duracao(n["dur_euf"]), a_destrava(F_EUF), a_buff(BUFF_EUF, ms),
                a_sorteio(n["chance_panico"], vai_panico, vai_calmaria), *rv.get("virada_euforia", [])]

    def entra_panico():
        return [a_duracao(n["dur_pan"]), a_destrava(F_PAN), a_buff(BUFF_PAN, ms), a_aviso(TX["aviso.panico"]),
                a_edicao_especial(ESP_PAN, ESP_FAIR), a_registra(ARM_PAN), *rv.get("virada_panico", [])]

    sai_euforia = [a_trava(F_EUF, PREV_CAL, PREV_PAN, PEDE_CAL, PEDE_PAN), a_buff(BUFF_EUF, ms, liga=False)]
    fim = cond_contador(C_MIN, "AtMost", 0)
    arma = lambda g, nome, alvo: gatilho(g, nome, cond_tempo(12), acoes(a_registra(alvo)), auto=False)  # noqa: E731
    liberar = (
        "" if n["rapido"] else
        gatilho(T_LIBERA, "Imperial Exchange - unlock the Brokerage Office with Artisans",
                cond_contador(POP_ARTESAOS, "AtLeast", n["artesaos_para_liberar"], "PopulationByLevel"),
                acoes(a_destrava(BOLSA1)))
    )
    return liberar + (
        gatilho(T_INICIO, "Imperial Exchange - cycle starts when the Brokerage Office is built",
                cond_contador(BOLSA1, "AtLeast", 1, "ObjectBuilt"),
                acoes(a_soma(C_FASE, 1), *entra_calmaria(), a_registra(T_TIQUE)))
        + gatilho(T_TIQUE, "Imperial Exchange - one minute of market phase", cond_tempo(n["tique_s"]),
                  acoes(a_soma(C_MIN, -1)), auto=False, repete=True)
        + arma(ARM_CAL, "Imperial Exchange - arm end of Calm", FIM_CAL)
        + arma(ARM_EUF_P, "Imperial Exchange - arm end of Boom (to Panic)", FIM_EUF_P)
        + arma(ARM_EUF_C, "Imperial Exchange - arm end of Boom (to Calm)", FIM_EUF_C)
        + arma(ARM_PAN, "Imperial Exchange - arm end of Panic", FIM_PAN)
        + gatilho(FIM_CAL, "Imperial Exchange - Calm ends: Boom", fim,
                  acoes(a_trava(F_CAL), a_soma(C_FASE, 1), *entra_euforia()), auto=False)
        + gatilho(FIM_EUF_P, "Imperial Exchange - Boom ends: Panic", fim,
                  acoes(*sai_euforia, a_soma(C_FASE, 1), *entra_panico()), auto=False)
        + gatilho(FIM_EUF_C, "Imperial Exchange - Boom ends: Calm", fim,
                  acoes(*sai_euforia, a_soma(C_FASE, -1), *entra_calmaria()), auto=False)
        + gatilho(FIM_PAN, "Imperial Exchange - Panic ends: Calm", fim,
                  acoes(a_trava(F_PAN), a_buff(BUFF_PAN, ms, liga=False), a_soma(C_FASE, -2), *entra_calmaria()),
                  auto=False)
    )


def previsao(n):
    """A previsão do Boletim acerta com a precisão da era do prédio (65, 85, 95%).
    O sorteio de uma lista de ações não lê marcas; por isso a Euforia liga um pedido e um gatilho
    permanente por era responde (mesmo padrão do fechamento). PREV_* guarda o que foi anunciado."""
    out, k = "", G_PREV0
    for pedido, certo, errado, m_certo, m_errado in (
            (PEDE_PAN, "aviso.euforia.prev_panico", "aviso.euforia.prev_calmaria", PREV_PAN, PREV_CAL),
            (PEDE_CAL, "aviso.euforia.prev_calmaria", "aviso.euforia.prev_panico", PREV_CAL, PREV_PAN)):
        for era, p in n["precisao_era"].items():
            out += gatilho(G(k), f"Imperial Exchange - forecast (era {era}, {p}%)", cond_marcas(pedido, MARCA_ERA[era]),
                           acoes(a_trava(pedido), a_sorteio(p, [a_aviso(TX[certo]), a_destrava(m_certo)],
                                                            [a_aviso(TX[errado]), a_destrava(m_errado)])),
                           repete=True)
            k += 1
    assert k <= G_PREV0 + 6
    return out


def fases_gatilhos(n):
    """Liberação das fases 2 e 3 e marcas de era. ObjectBuilt na fase alcançada por melhoria tem
    precedente no jogo (114079, Feira Mundial)."""
    if n["rapido"]:
        lib2 = gatilho(T_LIBERA2, "Imperial Exchange - (fast) unlock Telegraph Room", cond_tempo(n["libera2_s"]),
                       acoes(a_destrava(BOLSA2), a_aviso(TX["aviso.libera.f2"])))
        lib3 = gatilho(T_LIBERA3, "Imperial Exchange - (fast) unlock Trading Floor", cond_tempo(n["libera3_s"]),
                       acoes(a_destrava(BOLSA3), a_aviso(TX["aviso.libera.f3"])))
    else:
        lib2 = gatilho(T_LIBERA2, "Imperial Exchange - unlock Telegraph Room (Engineers + power plant)",
                       cond_contador(POP_ENGENHEIROS, "AtLeast", n["engenheiros_para_liberar"], "PopulationByLevel"),
                       depois=(cond_contador(USINA_PETROLEO, "AtLeast", 1, "ObjectBuilt"),
                               acoes(a_destrava(BOLSA2), a_aviso(TX["aviso.libera.f2"]))))
        lib3 = gatilho(T_LIBERA3, "Imperial Exchange - unlock Trading Floor (Investors)",
                       cond_contador(POP_INVESTIDORES, "AtLeast", n["investidores_para_liberar"], "PopulationByLevel"),
                       acoes(a_destrava(BOLSA3), a_aviso(TX["aviso.libera.f3"])))
    return (lib2 + lib3
            + gatilho(T_ERA2, "Imperial Exchange - era 2 (Brokerage Office built)",
                      cond_contador(BOLSA1, "AtLeast", 1, "ObjectBuilt"), acoes(a_destrava(ERA2)))
            + gatilho(T_ERA3, "Imperial Exchange - era 3 (Telegraph Room built)",
                      cond_contador(BOLSA2, "AtLeast", 1, "ObjectBuilt"),
                      acoes(a_trava(ERA2), a_destrava(ERA3), a_aviso(TX["aviso.era3"])))
            + gatilho(T_ERA4, "Imperial Exchange - era 4 (Trading Floor built)",
                      cond_contador(BOLSA3, "AtLeast", 1, "ObjectBuilt"),
                      acoes(a_trava(ERA2, ERA3), a_destrava(ERA4), a_aviso(TX["aviso.era4"]))))


def fechamento(n):
    """No fechamento da oferta, a fase do mercado decide o ajuste sobre o retorno base (D30).

    Por tamanho: um par detecção/rearme (D30) e uma marca de passagem. Toda ação fica no subgatilho:
    no teste da v0.2, as ações do gatilho principal de um gatilho com SubTriggers não rodaram de forma
    confiável (o "capital aplicado" no painel saiu por isso; ver Questões Técnicas). Os gatilhos de
    pagamento leem a marca de passagem junto com a fase (e com a era, na Euforia: o bônus encolhe
    quando a informação melhora). Só uma fase e uma era estão ligadas por vez.
    """
    out, k = "", G_PAGA0
    for t, (of, chave, nome) in TAM.items():
        fechou, (t_of, t_re) = FECHOU[t], DETECTA[t]
        out += (gatilho(t_of, f"Imperial Exchange - {nome} closes", cond_oferta(of),
                        depois=(cond_tempo(n["duracao_s"]),
                                acoes(a_destrava(fechou), a_registra(t_re))))
                + gatilho(t_re, f"Imperial Exchange - re-arm {nome} closing", cond_tempo(5),
                          acoes(a_registra(t_of)), auto=False))
        for era in ERAS_DO_TAM[t]:
            out += gatilho(G(k), f"Imperial Exchange - {nome} closed in the Boom (era {era})",
                           cond_marcas(fechou, F_EUF, MARCA_ERA[era]),
                           acoes(a_trava(fechou), a_soma(MOEDAS, n["bonus"][(t, era)]),
                                 a_aviso_fechamento(TX[texto_fechamento(t, "euforia", era)])), repete=True)
            k += 1
        out += gatilho(G(k), f"Imperial Exchange - {nome} closed in the Panic", cond_marcas(fechou, F_PAN),
                       acoes(a_trava(fechou), a_soma(MOEDAS, n["perda"][t]),
                             a_aviso_fechamento(TX[texto_fechamento(t, "panico")])), repete=True)
        k += 1
        out += gatilho(G(k), f"Imperial Exchange - {nome} closed in the Calm", cond_marcas(fechou, F_CAL),
                       acoes(a_trava(fechou), a_aviso_fechamento(TX[texto_fechamento(t, "calmaria")])), repete=True)
        k += 1
    assert k <= G_PREV0
    return out


# ---------------------------------------------------------------- painel (título e tooltip)
def mapa(guid, nome, faixas):
    itens = "".join(f"<Item><ValidFrom>{v}</ValidFrom><Asset>{a}</Asset></Item>" for v, a in faixas)
    return asset("ValueAssetMap", guid, nome,
                 f"\n        <ValueAssetMap><ValueAssetMap>{itens}</ValueAssetMap></ValueAssetMap>")


def mapas(n):
    a, b = n["dur_faixas"]
    return (mapa(MAP_FASE, "Imperial Exchange - map: market phase", [
                (-1000000, TX["fase.nenhuma"]), (1, TX["fase.calmaria"]), (2, TX["fase.euforia"]),
                (3, TX["fase.panico"]), (4, TX["fase.nenhuma"])])
            + mapa(MAP_DUR, "Imperial Exchange - map: time left band", [
                (-1000000, TX["faixa.curta"]), (a, TX["faixa.media"]), (b, TX["faixa.longa"])]))


SEMPRE = "<VisibilityElement><ElementType><ElementType>2</ElementType></ElementType><OperatorType /></VisibilityElement>"


def se_marca(g):
    return ("<VisibilityElement><ElementType><ElementType>1</ElementType></ElementType><CompareOperator />"
            f"<ResultType /><Condition>{LIG(g)}</Condition></VisibilityElement>")


def linha(rotulo_tx, valor, visivel=SEMPRE):
    """Rótulo por TextGUID (traduz); valor literal com expressão (não depende de idioma)."""
    return (f"<InfoElement><ElementType>4</ElementType>{visivel}"
            f"<Text><TextGUID>{rotulo_tx}</TextGUID><Style /></Text>"
            f"<Value><Text>{valor}</Text><Style /></Value><WarningType /><BackgroundType /></InfoElement>")


def nota(texto_tx, visivel=SEMPRE):
    return f"<InfoElement><ElementType>5</ElementType>{visivel}<Text><TextGUID>{texto_tx}</TextGUID><Style /></Text></InfoElement>"


def grupo(visivel, conteudo):
    return f"<InfoElement><ElementType>8</ElementType><ChildCount>1</ChildCount>{visivel}{conteudo}</InfoElement>"


def texto_de(tx):
    return f"[AssetData({tx}) Text]"


def infotip(n):
    """Bloco do Escritório no tooltip do menu de construção (sonda C: ModOp no InfoTip 25000020)."""
    def bloco_era(era):
        conf = f"{n['precisao_era'][era]}%"
        tempo = EXPR["{FAIXA}"] if era == 3 else EXPR["{MIN}"] + " min"
        return grupo(se_marca(MARCA_ERA[era]),
                     linha(TX["tip.tempo"], tempo)
                     + linha(TX["tip.previsao"], texto_de(TX["fase.euforia"]), se_marca(F_CAL))
                     + linha(TX["tip.previsao"], texto_de(TX["fase.calmaria"]), se_marca(F_PAN))
                     + linha(TX["tip.previsao"], texto_de(TX["fase.panico"]), se_marca(PREV_PAN))
                     + linha(TX["tip.previsao"], texto_de(TX["fase.calmaria"]), se_marca(PREV_CAL))
                     + linha(TX["tip.confianca"], conf, se_marca(F_EUF))
                     + linha(TX["tip.acoes_recebe"], "[Money ShareIncome]")
                     + linha(TX["tip.acoes_paga"], "[Money ShareLoosings]"))
    linhas = (
        linha(TX["tip.mercado"], EXPR["{FASE}"])
        + nota(TX["tip.dica_f1"], se_marca(ERA2))
        + bloco_era(3) + bloco_era(4)
    )
    bloco = f"""
    <InfoElement>
      <ElementType>8</ElementType>
      <ChildCount>1</ChildCount>
      <VisibilityElement>
        <ElementType><ElementType>1</ElementType></ElementType>
        <CompareOperator />
        <ResultType><ResultType>1</ResultType></ResultType>
        <ExpectedValueInt>{BOLSA1}</ExpectedValueInt>
        <Condition>[RefGuid]</Condition>
      </VisibilityElement>
      <InfoElement>
        <ElementType>8</ElementType>
        <ChildCount>1</ChildCount>{linhas}
      </InfoElement>
    </InfoElement>"""
    caminho = (f"//InfoTipData[Guid='{INFOTIP_MENU}']//InfoElement[VisibilityElement/VisibilityElement"
               "[Condition='[FactoryAssetData([RefGuid]) HasProduction]']][1]")
    return ("<ModOps>\n  <!-- Imperial Exchange: bloco do Escritório de Corretagem no tooltip do menu. -->\n"
            f'  <ModOp Type="addPrevSibling" Path="{caminho}">{bloco}\n  </ModOp>\n</ModOps>\n')


# ---------------------------------------------------------------- montagem
def rivais_do_modulo(n):
    try:
        import rivais
    except ImportError:
        return {}
    return rivais.gera(sys.modules[__name__], n)


def monta(n, rv):
    textos = "".join(texto_asset(g, f"Imperial Exchange - text {k}") for k, g in TX.items())
    marcas = "".join(marca(g, f"Imperial Exchange - {nome}") for g, nome in (
        (F_CAL, "phase Calm"), (F_EUF, "phase Railway Boom"), (F_PAN, "phase Panic"),
        (PREV_CAL, "forecast announced: Calm"), (PREV_PAN, "forecast announced: Panic"),
        (FECHOU["P"], "a small offer just closed"), (FECHOU["M"], "a medium offer just closed"),
        (FECHOU["G"], "a large offer just closed"),
        (ERA2, "era 2 (Brokerage Office)"), (ERA3, "era 3 (Telegraph Room)"), (ERA4, "era 4 (Trading Floor)"),
        (PEDE_PAN, "forecast request: Panic is next"), (PEDE_CAL, "forecast request: Calm is next")))
    ofertas = setores() + "".join(oferta(n, t) for t in TAM) + "".join(
        premio(g, v) for t in TAM for g, v in zip(PREMIOS[t], n["retornos"][t]))
    jornal = (artigo(ART_CAL, "Imperial Exchange - article: Calm", "artigo.calmaria", IMAGEM["cal"])
              + artigo(ART_EUF, "Imperial Exchange - article: Railway Boom", "artigo.euforia", IMAGEM["euf"])
              + artigo(ART_PAN, "Imperial Exchange - article: Panic", "artigo.panico", IMAGEM["pan"])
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
    contadores = "".join(contador(g, f"Imperial Exchange - {nome}") for g, nome in (
        (C_MIN, "minutes left in the market phase"), (C_FASE, "current market phase (1-3)")))
    return f"""<ModOps>
  <!-- Imperial Exchange (Bolsa do Império) {VERSAO}{' RAPIDO (teste)' if n['rapido'] else ''}: gerado por mod/tools/gera_mod.py. Não editar à mão. -->
  <ModOp Type="addNextSibling" GUID="{MOEDAS}">{contadores}
  </ModOp>
  <ModOp Type="addNextSibling" GUID="{FEIRA_MUNDIAL_FINAL}">{predios(n)}
  </ModOp>
  <ModOp Type="addNextSibling" GUID="{CATEGORIA_FEIRA}">{ofertas}{marcas}{textos}{jornal}{mapas(n)}{buffs(n)}{rv.get('assets', '')}
  </ModOp>
  <ModOp Type="addNextSibling" GUID="{GATILHO_VANILLA}">{ciclo(n, rv)}{previsao(n)}{fases_gatilhos(n)}{fechamento(n)}{rv.get('gatilhos', '')}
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
    ap.add_argument("--rapido", action="store_true", help="tempos curtos e fases liberadas cedo (só para teste)")
    ap.add_argument("--saida", default=os.path.normpath(os.path.join(AQUI, "..", "build")))
    args = ap.parse_args()
    n = dict(NUMEROS, rapido=args.rapido)
    if args.rapido:
        n.update(RAPIDO)
    raiz = os.path.join(args.saida, PASTA)
    versao = VERSAO + ("-rapido" if args.rapido else "")

    rv = rivais_do_modulo(n)
    assets = monta(n, rv)
    extras = rv.get("textos", {})
    grava(os.path.join(raiz, "data/config/export/main/asset/assets.xml"), assets)
    grava(os.path.join(raiz, "data/config/gui/texts_english.xml"), xml_textos_add(textos_por_guid("en", extras)))
    grava(os.path.join(raiz, "data/infotips/export.bin.xml"), infotip(n))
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
    grava(os.path.join(raiz_pt, "data/config/gui/texts_english.xml"), xml_textos_troca(textos_por_guid("pt", extras)))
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
    print(f"gerado {versao} em {raiz} | {assets.count('<Asset>')} assets; "
          f"{len(textos_por_guid('en', extras))} textos; rivais: {'sim' if rv else 'não'}")


if __name__ == "__main__":
    main()
