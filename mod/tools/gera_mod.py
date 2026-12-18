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
v0.3 (catálogo completo, Roadmap fase 4; vault: Plano da v0.3):
  - Três setores (Ferrovias, Mineração, Plantações), cada um com pequena, média e grande (D15, D24, D25).
  - Euforia setorial: o setor da próxima Euforia é sorteado na Calmaria e previsto com a precisão da era;
    o Pânico seguinte atinge o mesmo setor. Só o setor da fase ganha bônus ou leva perda.
  - Títulos do Tesouro: quarta categoria, retorno fixo e baixo, sem mercadorias e sem fechamento.
  - Números das notificações e das ofertas saem do bloco NUMEROS (a versão rápida cita os dela).
  - Estado do ciclo e do fechamento com GUIDs novos; o ciclo começa por qualquer marca de era, uma vez só,
    para que um save da v0.2 (com a Bolsa já melhorada) também comece.
Números marcados com ⚠️ no vault são rascunho e estão todos no bloco NUMEROS abaixo.
Saves da v0.1 não migram: os gatilhos do ciclo mudaram de código (o save guarda o código antigo).
"""
import argparse
import json
import os
import re
import shutil
import sys
import xml.dom.minidom

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from textos_v03 import TEXTOS, TEXTOS_AJUDA, TEXTOS_BOATOS, TEXTOS_DISPUTA  # noqa: E402

VERSAO = "1.2.0"
ARTE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "arte"))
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
    assert 0 <= n < 10000
    return BASE + n


# Mapa da faixa:
#   1–3 prédios · 10–12 categorias de Ferrovias · 20–22 ofertas de Ferrovias · 30–33 e 100–107 prêmios
#   55–57 marcas de era · 60, 77–79, 120–121 gatilhos de liberação e de era · 80–86 jornal · 90–93 mapas e buffs
#   500–699 rivais (assets) · 700–799 rivais (textos)
#   1130–1134 ícones · 1140–1145 especialistas · 1150–1167 prêmios com especialista · 1177–1182 cartas
#   · 1183–1188 gatilhos de entrega · 1189–1194 avisos de chegada (v1.0; 1170–1176 ficaram vagos)
#   1000–1099 v0.3: categorias, ofertas, prêmios do Tesouro, marcas e contadores, buffs e jornal novos
#   1200–1399 v0.3: gatilhos do ciclo, da previsão e do fechamento · 2000–2999 textos soltos
#   v1.1 (Boatos da Era 1): 1009–1014 textos · 1170–1175 marcas e artigos · 1195–1198 marcas · 1359–1366 gatilhos
#   v1.2 (oferta disputada): 3000–3012 contador, marcas e artigos · 3020–3059 marcas por oferta · 3060–3167 gatilhos
#   (3070–3095 em rivais.py) · 3200–3222 textos
# Aposentados (estado de versões anteriores num save; não reusar): 40–54, 58–59, 61–76, 122–125, 130–147, 200–499,
# 1260–1358 (pagamentos da v0.3 e do primeiro teste da v1.0: o save guarda o gatilho antigo com o GUID).
SETORES = ("fer", "min", "pla")                # setores do ciclo, na ordem do código de fase
CHAVE_SETOR = {"fer": "ferrovias", "min": "mineracao", "pla": "plantacoes", "tes": "tesouro"}
NUM_SETOR = {"fer": 1, "min": 2, "pla": 3}
BOLSA1, BOLSA2, BOLSA3 = G(1), G(2), G(3)      # Escritório de Corretagem, Sala do Telégrafo, Pregão
CATEGORIA = {("fer", 2): G(10), ("fer", 3): G(11), ("fer", 4): G(12)}   # (setor, era): categoria da fase
for _i, (_s, _e) in enumerate((s, e) for s in ("min", "pla", "tes") for e in (2, 3, 4)):
    CATEGORIA[(_s, _e)] = G(1000 + _i)                                   # G(1000)–G(1008)
OF_P, OF_M, OF_G = G(20), G(21), G(22)         # Linha Férrea Costeira, Transcontinental, Grande Tronco
PREMIOS = {"P": [G(30), G(31), G(32), G(33)],
           "M": [G(100), G(101), G(102), G(103)],
           "G": [G(104), G(105), G(106), G(107)]}
PREMIO_TESOURO = {"P": G(1040), "M": G(1041), "G": G(1042)}
# v1.0: especialistas das faixas de confiança 300 (incomum) e 400 (raro), um par por setor, e o prêmio de cada
# faixa (setor × tamanho × raridade): o dinheiro da faixa mais o especialista
RARIDADES = ("inc", "rar")
ESPEC = {(s, r): G(1140 + i) for i, (s, r) in enumerate((s, r) for s in ("fer", "min", "pla") for r in RARIDADES)}
# A faixa não consegue entregar item (nem direto, nem por RewardPool, nem com um pool do jogo base: teste no
# jogo, v1.0). Ela paga moedas e uma carta (contador Meta, como as moedas); um gatilho troca a carta pelo
# especialista num entreposto do jogador e avisa pelo Boletim.
CARTA = {k: G(1177 + i) for i, k in enumerate(ESPEC)}
T_CARTA = {k: G(1183 + i) for i, k in enumerate(ESPEC)}
TXT_CHEGOU = {k: G(1189 + i) for i, k in enumerate(ESPEC)}
ENTREPOSTOS = 130117   # AssetPool "kontors (all)": a ação divide a quantidade entre os alvos, sem duplicar (Serpens66)
VELHO_MUNDO = 180023   # sem sessão, o filtro do gatilho não acha entreposto nenhum (teste no jogo, v1.0)
PREMIO_ESP = {k: G(1150 + i) for i, k in enumerate((s, t, r) for s in ("fer", "min", "pla")
                                                     for t in ("P", "M", "G") for r in RARIDADES)}
ERA2, ERA3, ERA4 = G(55), G(56), G(57)         # marcas de era (fase do prédio), uma por vez
T_LIBERA, T_LIBERA2, T_LIBERA3 = G(60), G(77), G(78)
T_ERA2, T_ERA3, T_ERA4 = G(79), G(120), G(121)
ART_CAL, ESP_FAIR = G(80), G(86)
ART_EUF = {"fer": G(81), "min": G(1050), "pla": G(1051)}
ART_PAN = {"fer": G(82), "min": G(1052), "pla": G(1053)}
ESP_PAN = {"fer": G(85), "min": G(1054), "pla": G(1055)}
MAP_FASE, MAP_DUR = G(90), G(91)
BUFF_EUF = {"fer": G(92), "min": G(1056), "pla": G(1057)}
BUFF_PAN = G(93)

# marcas (uma fase ligada por vez; um setor do ciclo por vez)
F_CAL, F_EUF, F_PAN = G(1060), G(1061), G(1062)
PREV_CAL, PREV_PAN = G(1063), G(1064)          # previsão da fase seguinte anunciada na Euforia
PEDE_PAN, PEDE_CAL = G(1065), G(1066)          # pedido de previsão da fase: a era responde com a sua precisão
SETOR = {s: G(1067 + i) for i, s in enumerate(SETORES)}     # setor do ciclo: da Calmaria até a Calmaria seguinte
EUF = {s: G(1070 + i) for i, s in enumerate(SETORES)}       # Euforia deste setor (lida pelo pagamento e pelo artigo)
PAN = {s: G(1073 + i) for i, s in enumerate(SETORES)}       # Pânico deste setor
OUTRO = {s: G(1076 + i) for i, s in enumerate(SETORES)}     # Euforia ou Pânico em outro setor que não este
PREV_SETOR = {s: G(1079 + i) for i, s in enumerate(SETORES)}  # setor anunciado para a próxima Euforia
PEDE_SORTEIO, PEDE_PREV_SETOR, PEDE_EUF_S, PEDE_PAN_S = G(1082), G(1083), G(1084), G(1085)
C_MIN, C_FASE, C_INICIO = G(1095), G(1096), G(1097)          # minutos; código da fase (1–9); ciclo iniciado
REC = {"farta": G(1101), "media": G(1102), "escassa": G(1103)}  # receita da partida (D14); a média é o padrão
# v1.1: Boatos da Era 1 (D10, D38). Antes da Bolsa, um boato no jornal aponta um setor; a primeira Euforia
# segue o último boato com a precisão da Era 1.
BOATO = {s: G(1170 + i) for i, s in enumerate(SETORES)}        # último boato publicado (lido pelo jornal)
ART_BOATO = {s: G(1173 + i) for i, s in enumerate(SETORES)}
TXT_BOATO = {(s, p): G(1009 + 2 * i + j) for i, s in enumerate(SETORES) for j, p in enumerate(("manchete", "texto"))}
BOATOS_ON, SEM_BOATO, PEDE_PRIMEIRO = G(1195), G(1196), G(1197)   # Era 1 ativa; nenhum boato ainda; pedido do 1º setor
PEDE_BOATO = G(1198)
T_BOATOS_LIGA, T_BOATO_RELOGIO, R_BOATO = G(1359), G(1360), G(1361)
R_PRIMEIRO = {s: G(1362 + i) for i, s in enumerate(SETORES)}
R_PRIMEIRO_SEM = G(1365)
T_BOATO_PRIMEIRO = G(1366)
# v1.2: oferta disputada (D39). Com rival de IA vivo, cada ciclo sorteia um setor disputado; a oferta guarda,
# ao abrir, se o seu setor estava disputado, e o fechamento acerta −2% (disputada) ou +1% (livre) do aporte.
C_RIVAIS = G(3000)                             # rivais de IA na partida e não derrotados (rivais.py conta)
HA_RIVAL, PEDE_DISP, PEDE_AVISO_DISP = G(3001), G(3002), G(3003)
DISP = {s: G(3004 + i) for i, s in enumerate(SETORES)}         # setor disputado neste ciclo (um por vez)
LIVRE = {s: G(3007 + i) for i, s in enumerate(SETORES)}        # setor livre neste ciclo
ART_DISP = {s: G(3010 + i) for i, s in enumerate(SETORES)}
_OF9 = [(s, t) for s in ("fer", "min", "pla") for t in ("P", "M", "G")]
PEDE_OF = {k: G(3020 + i) for i, k in enumerate(_OF9)}         # pedido: guardar a disputa na abertura da oferta
DISP_OF = {k: G(3030 + i) for i, k in enumerate(_OF9)}         # a oferta abriu num setor disputado
LIVRE_OF = {k: G(3040 + i) for i, k in enumerate(_OF9)}        # a oferta abriu num setor livre
FECHOU_D = {k: G(3050 + i) for i, k in enumerate(_OF9)}        # marca de passagem do acerto da disputa
T_HA_LIGA, T_HA_DESLIGA, R_DISP = G(3060), G(3061), G(3062)
R_AVISO_DISP = {s: G(3063 + i) for i, s in enumerate(SETORES)}
T_ABRE = {k: G(3100 + i) for i, k in enumerate(_OF9)}
G_GUARDA0, G_ACERTO0 = 3110, 3150             # blocos: 4 e 2 gatilhos por oferta
_TXD_CHAVES = ([f"disputa.pregao.{CHAVE_SETOR[s]}" for s in SETORES]
               + [f"disputa.telegrama.{CHAVE_SETOR[s]}" for s in SETORES]
               + [f"disputa.fechou.{f}.{t}" for f in ("disputada", "livre") for t in ("P", "M", "G")]
               + [f"disputa.artigo.{CHAVE_SETOR[s]}.{p}" for s in SETORES for p in ("manchete", "texto")]
               + ["disputa.tip.setor", "disputa.tip.rival"])
TXD = {k: G(3200 + i) for i, k in enumerate(_TXD_CHAVES)}       # textos da disputa, GUID fixo
TEXTO_TESTE_DISP = {s: G(3220 + i) for i, s in enumerate(SETORES)}   # só na versão rápida: avisa o setor sorteado
# v1.2, ajuda: aviso de boas-vindas quando o Escritório fica pronto (gatilho novo: chega também a save antigo)
T_BOAS_VINDAS, TX_BOAS_VINDAS = G(3300), G(3301)

# gatilhos
T_INICIO = {2: G(1200), 3: G(1201), 4: G(1202)}  # começa o ciclo pela marca de era, uma vez só (C_INICIO)
T_TIQUE = G(1203)
ARM_CAL, ARM_EUF_P, ARM_EUF_C, ARM_PAN = G(1204), G(1205), G(1206), G(1207)
FIM_CAL, FIM_EUF_P, FIM_EUF_C, FIM_PAN = G(1208), G(1209), G(1210), G(1211)
R_SORTEIO = {s: G(1212 + i) for i, s in enumerate(SETORES)}
R_EUF = {s: G(1215 + i) for i, s in enumerate(SETORES)}
R_PAN = {s: G(1218 + i) for i, s in enumerate(SETORES)}
G_PREV_SETOR0, G_PREV0, G_DETECTA0, G_PAGA0 = 1221, 1230, 1240, 1400   # blocos: 9, 6, 18 e 99 gatilhos
T_REC0, T_REC = G(1236), {"farta": G(1237), "escassa": G(1238)}
T_REC_TESTE = G(1239)                          # só na versão rápida: avisa a receita média
TEXTO_TESTE = {G(1110 + i): {"en": f"Test build: game revenue setting is {en}.",   # ordem de RECEITAS
                              "pt": f"Versão de teste: a receita da partida é {pt}."}
               for i, (en, pt) in enumerate((("plenty", "farta"), ("medium", "média"), ("spare", "escassa")))}
TEXTO_TESTE_BOATO = {s: G(1015 + i) for i, s in enumerate(SETORES)}   # só na versão rápida: avisa o boato sorteado
TXT0, TXT_FIM = 2000, 3000                     # textos soltos

# ---------------------------------------------------------------- jogo base
MOEDAS = 1010017
MADEIRA, TIJOLOS, VIGAS = 1010196, 1010205, 1010218
CARVAO, MOTORES, JANELAS, CONCRETO = 1010226, 1010224, 1010207, 1010202
ROUPAS, VELAS_NAVIO, DINAMITE, RUM = 1010237, 1010210, 1010222, 1010257   # roupas de trabalho; sailcloth
MO_ARTESAOS, MO_ENGENHEIROS = 1010116, 1010117           # mão de obra
POP_ARTESAOS, POP_ENGENHEIROS, POP_INVESTIDORES = 15000002, 15000003, 15000004
USINA_PETROLEO = 100780                        # liberada junto com o primeiro Engenheiro
MENU_FAZENDEIROS, MENU_ARTESAOS = 25000189, 25000191
FEIRA_MUNDIAL_FINAL = 1010492                  # pontos de encaixe dos assets novos
CATEGORIA_FEIRA = 17003
GATILHO_VANILLA = 130248
RASTREADOR_MARCA = 140093                      # UnlockNewsTracker
TIPO_EVENTO = 227868                           # MonumentEventTypeSwitch "Architectural" (áudio)
# ICONE_AVISO (o Sr. Whitcombe) é definido junto das artes, abaixo
ICONE_MOEDAS = "data/ui/2kimages/main/icons/icon_resource_money_4.png"
# Artes próprias (v1.0): geradas no Nano Banana Pro e convertidas por arte.py para mod/arte/dds/.
ART = "data/ui/2kimages/main/imperial_exchange/%s.png"
IMAGEM_CAL, IMAGEM_ESPECIAL = G(1120), G(1121)                    # NewspaperImage próprios
IMAGEM_EUF = {s: G(1122 + i) for i, s in enumerate(SETORES)}    # G(1122)–G(1124)
IMAGEM_PAN = {s: G(1125 + i) for i, s in enumerate(SETORES)}    # G(1125)–G(1127)
IMAGEM_FAIR = G(1128)                                            # edição especial: quebra do banco Fairweather
ARQ_JORNAL = {IMAGEM_CAL: "jornal_calmaria", IMAGEM_ESPECIAL: "especial_panico", IMAGEM_FAIR: "especial_fairweather",
              **{IMAGEM_EUF[s]: f"jornal_euf_{s}" for s in SETORES}, **{IMAGEM_PAN[s]: f"jornal_pan_{s}" for s in SETORES}}
FUNDO = {"fer": "ferrovias", "min": "mineracao", "pla": "plantacoes", "tes": "tesouro"}   # telas de oferta e cartões
ICONE_SETOR = {s: ART % f"icone_setor_{f}" for s, f in FUNDO.items()}
ICONE_BOLSA = ART % "icone_bolsa"
ICONE_BUFF_EUF, ICONE_BUFF_PAN = ART % "icone_buff_euforia", ART % "icone_buff_panico"
FUNDO_RETORNO = ART % "evento_retorno"           # retirada do retorno (no lugar da Feira Mundial)
# assets Icon próprios: notificações (retrato do Sr. Whitcombe e símbolos) e a linha de previsão do tooltip
ICONE_WHITCOMBE, ICONE_EUFORIA, ICONE_PANICO, ICONE_FECHAMENTO, ICONE_TELEGRAFO = (G(1130 + i) for i in range(5))
ARQ_ICONE = {ICONE_WHITCOMBE: "retrato_whitcombe", ICONE_EUFORIA: "glifo_euforia", ICONE_PANICO: "glifo_panico",
             ICONE_FECHAMENTO: "glifo_fechamento", ICONE_TELEGRAFO: "glifo_previsao"}
# D18/D23: modelo 3D da "Bourse – Stock Exchange", do jje1000 (com autorização). A variação 1 é a que o
# monumento usa durante uma oferta: na V2, a cúpula fica dourada.
# D35: Fases 1 e 2 com a Bourse em obra (andaimes e guindastes do jogo base em volta), montadas por andaime.py
CFG_OBRA = {1: ("data/imperial_exchange/graphics/bourse_fase1.cfg", "data/imperial_exchange/graphics/bourseV2_fase1.cfg"),
            3: ("data/imperial_exchange/graphics/bourse_fase2.cfg", "data/imperial_exchange/graphics/bourseV2_fase2.cfg")}
CFG_BOLSA = ("data/moddinggraphics_16/buildings/public/bourse/bourse.cfg",
             "data/moddinggraphics_16/buildings/public/bourse/bourseV2.cfg")
# ícones das linhas do tooltip (assets Icon do jogo)
ICONE_AVISO = ICONE_WHITCOMBE
ICONE_TIP = {"mercado": 500083, "tempo": 500452, "previsao": ICONE_TELEGRAFO, "confianca": 500109,
             "acoes_recebe": 501719, "acoes_paga": 501720}
INFOTIP_MENU = 25000020                        # tooltip do menu de construção
ALVOS_EUFORIA = {   # efeito leve da Euforia de cada setor (D11)
    "fer": (1010296, 1010297, 1010298, 1010304, 1010305),            # vigas, aço, carvão vegetal, minas de carvão e ferro
    "min": (1010304, 1010305, 1010307, 1010308, 1010311),            # minas de carvão, ferro, zinco, cobre e ouro
    "pla": (1010329, 1010330, 1010331, 1010332, 1010333, 101251, 101263, 101270),   # fazendas do Novo Mundo
}
RESIDENCIAS_INVESTIDORES = 194026              # pool "all investor residences" (inclui arranha-céus)

# ---------------------------------------------------------------- números ⚠️ (vault: Precisão da Previsão, Catálogo)
NUMEROS = {
    "aporte": {"P": 50000, "M": 200000, "G": 1000000},
    "retornos": {"P": [54000, 55000, 56500, 58000],            # faixas pela atratividade (+8% na base)
                 "M": [216000, 220000, 226000, 232000],
                 "G": [1080000, 1100000, 1130000, 1160000]},
    # D14: ajuste sobre o retorno base, em % do aporte, pela receita da partida. O bônus da Euforia encolhe
    # quando a informação melhora (era); a perda do Pânico não. A Calmaria paga o retorno base em todas.
    "receita": {"farta": {"euf": {2: 18, 3: 7, 4: 4}, "pan": -28},
                "media": {"euf": {2: 20, 3: 7, 4: 2}, "pan": -38},
                "escassa": {"euf": {2: 23, 3: 6, 4: 1}, "pan": -48}},   # tabela: 0% na Era 4; 1% para não pagar zero
    "tesouro": {"P": 52000, "M": 208000, "G": 1040000},   # Títulos do Tesouro: +4% fixo, sem mercadorias
    "preparo_s": 300,
    "duracao_s": 1500,                 # preparo + duração ≈ 30 min
    "tique_s": 60,                     # um tique = um minuto de fase
    "dur_cal": (30, 40, 50),           # minutos, sorteados com chances iguais
    "dur_euf": (20, 25, 30),
    "dur_pan": (10, 15, 20),
    "chance_panico": 40,               # Euforia → Pânico; o resto volta à Calmaria
    "precisao_era": {2: 65, 3: 85, 4: 95},   # D9, D10
    "boato_precisao": 55,              # D10: a primeira Euforia segue o último boato da Era 1
    # D38: o primeiro boato sai 20 min depois do começo; os seguintes, a cada 100 min. O jornal da Era 1 sai a
    # cada 30 a 90 min (NewspaperBalancing, EarlyGame): com 100 min, nunca sai mais de um boato por edição.
    "boato_primeiro_s": 1200,
    "boato_intervalo_s": 6000,
    "boato_chance": 100,
    "custo_predio": [(MOEDAS, 30000), (MADEIRA, 30), (TIJOLOS, 40)],
    "artesaos_para_liberar": 1,
    "engenheiros_para_liberar": 1,
    "investidores_para_liberar": 1,
    # obra da melhoria: (insumos por ciclo, CycleTime s, MicrophaseCount, (mão de obra, qtd)); None = 5 min sem material.
    # 1.1.1: sem obra, como na versão rápida (a testada). No jogo base, nenhuma fase de monumento tem obra e eventos
    # juntos; com a obra pausada (falta material ou mão de obra), a preparação das ofertas parava e as mercadorias
    # não saíam do armazém (relato de jogador no mod.io). A fase seguinte continua travada até a era certa.
    # A obra antiga era: 1→2 vigas 3 e janelas 2 por ciclo, 200 Artesãos; 2→3 concreto 3 e janelas 3, 200 Engenheiros.
    "obra_1_2": None,
    "obra_2_3": None,
    "efeito_ms": 600000,               # efeito leve: até 10 minutos (D11)
    "efeito_produtividade": 5,         # % na indústria do setor durante a Euforia
    "efeito_satisfacao": -5,           # satisfação dos Investidores durante o Pânico
    "rival_acerto": {"facil": 55, "medio": 65, "dificil": 85},
    # D39: acerto da oferta disputada, em % do aporte. Um setor disputado em três: −2 × 1/3 + 1 × 2/3 = 0 na média.
    "disputa": {"disputada": -2, "livre": 1},
    "dur_faixas": (10, 20),            # minutos: abaixo de 10 curta, de 10 a 19 média, 20 ou mais longa
}
RAPIDO = {
    "preparo_s": 30, "duracao_s": 60, "tique_s": 5, "custo_predio": [(MOEDAS, 30000)],
    "dur_euf": (40, 45, 50), "dur_pan": (30, 35, 40),   # Euforia e Pânico mais longos que a oferta
    # a partida de teste não tem milhões: valores pequenos, na proporção da versão normal
    "aporte": {"P": 5000, "M": 10000, "G": 15000},
    "retornos": {"P": [5400, 5500, 5650, 5800], "M": [10800, 11000, 11300, 11600],
                 "G": [16200, 16500, 16950, 17400]},
    "tesouro": {"P": 5200, "M": 10400, "G": 15600},
    "obra_1_2": None, "obra_2_3": None,
    "libera2_s": 120, "libera3_s": 240,                 # fases 2 e 3 destravadas por tempo
    "efeito_ms": 120000,
    "dur_faixas": (35, 45),
    "boato_primeiro_s": 30, "boato_intervalo_s": 300,   # jornal de teste a cada 2 a 2,5 min
    # só para ver o buff na partida de teste, que só tem Camponeses: madeireira e pesqueiro (Euforia), casa de camponês (Pânico)
    "alvos_teste": {"euf": (1010266, 1010278), "pan": (1010343,)},
}
JORNAL_CONFIG = 140066                         # NewspaperBalancing: só a versão rápida mexe

TAMANHOS = ("P", "M", "G")
OFERTAS = {  # (setor, tamanho): (oferta, id de texto, nome no XML)
    ("fer", "P"): (OF_P, "linha_costeira", "Coastal Branch Line (small)"),
    ("fer", "M"): (OF_M, "transcontinental", "Transcontinental Railway (medium)"),
    ("fer", "G"): (OF_G, "grande_tronco", "Imperial Grand Trunk (large)"),
    ("min", "P"): (G(1020), "carvoarias_norte", "Northern Collieries (small)"),
    ("min", "M"): (G(1021), "garimpo_novo_mundo", "New World Goldfields (medium)"),
    ("min", "G"): (G(1022), "consolidada_mineira", "Imperial Consolidated Mines (large)"),
    ("pla", "P"): (G(1023), "casa_cafe", "Coffee Export House (small)"),
    ("pla", "M"): (G(1024), "sindicato_borracha", "Rubber Syndicate (medium)"),
    ("pla", "G"): (G(1025), "truste_plantacoes", "Plantation Trust (large)"),
    ("tes", "P"): (G(1026), "tesouro_p", "Treasury bond (small)"),
    ("tes", "M"): (G(1027), "tesouro_m", "Treasury bond (medium)"),
    ("tes", "G"): (G(1028), "tesouro_g", "Treasury bond (large)"),
}
FECHOU = {k: G(1086 + i) for i, k in enumerate((s, t) for s in SETORES for t in TAMANHOS)}   # G(1086)–G(1094)
ERAS_DO_TAM = {"P": (2, 3, 4), "M": (3, 4), "G": (4,)}
RECEITAS = ("farta", "media", "escassa")       # opção de receita da partida (D14)
DIFICULDADE = {"farta": "Plenty", "media": "Medium", "escassa": "Spare"}   # DifficultyRevenue


def ajuste(n, t, rec, era=None):
    """Bônus da Euforia (com a era) ou perda do Pânico (era None), em moedas."""
    r = n["receita"][rec]
    return round(n["aporte"][t] * (r["euf"][era] if era else r["pan"]) / 100)
MARCA_ERA = {2: ERA2, 3: ERA3, 4: ERA4}
_BENS_P = {"fer": ((MADEIRA, 40), (TIJOLOS, 40), (VIGAS, 30)),
           "min": ((MADEIRA, 40), (ROUPAS, 40), (TIJOLOS, 40)),
           "pla": ((MADEIRA, 40), (VELAS_NAVIO, 40), (ROUPAS, 40))}
_BENS_M = {"fer": (CARVAO, 60), "min": (DINAMITE, 60), "pla": (RUM, 60)}
BENS = {}
for _s in SETORES:   # a média dobra a pequena e acrescenta uma; a grande dobra de novo e acrescenta motores
    BENS[(_s, "P")] = _BENS_P[_s]
    BENS[(_s, "M")] = tuple((g, q * 2) for g, q in _BENS_P[_s]) + (_BENS_M[_s],)
    BENS[(_s, "G")] = tuple((g, q * 2) for g, q in BENS[(_s, "M")]) + ((MOTORES, 40),)
for _t in TAMANHOS:
    BENS[("tes", _t)] = ()


# ---------------------------------------------------------------- textos
CHAVES_ASSET = {                 # textos que vão no GUID do próprio asset
    "predio.nome": [BOLSA1],
    "predio2.nome": [BOLSA2],
    "predio3.nome": [BOLSA3],
    **{f"setor.{CHAVE_SETOR[s]}.nome": [CATEGORIA[(s, e)] for e in (2, 3, 4)] for s in SETORES + ("tes",)},
    **{f"oferta.{k}.nome": [g] for g, k, _ in OFERTAS.values()},
    "premio.base.nome": PREMIOS["P"] + PREMIOS["M"] + PREMIOS["G"] + list(PREMIO_TESOURO.values()),
    "premio.especialista.nome": list(PREMIO_ESP.values()),
    **{f"esp.{CHAVE_SETOR[s]}.{r}.nome": [g, CARTA[(s, r)]] for (s, r), g in ESPEC.items()},
    **{f"buff.euforia.{CHAVE_SETOR[s]}.nome": [BUFF_EUF[s]] for s in SETORES},
    "buff.panico.nome": [BUFF_PAN],
}
# moldes: o gerador preenche os números da versão e gera uma chave por oferta (e por era)
MOLDES = {"oferta.retorno"} | {f"fechamento.{k}.{f}" for (s, _), (_, k, _) in OFERTAS.items() if s != "tes"
                               for f in ("euforia", "panico")}
NO_PREDIO = {2: {"en": "at the Brokerage Office", "pt": "no Escritório de Corretagem"},
             3: {"en": "at the Telegraph Room", "pt": "na Sala do Telégrafo"},
             4: {"en": "at the Trading Floor", "pt": "no Pregão"}}


def moedas(valor, idioma):
    v = f"{abs(valor):,}"
    return v.replace(",", ".") if idioma == "pt" else v


def preenche(molde, **valores):
    """Troca {APORTE}, {RET_MIN}, {RET_MAX}, {RETORNO}, {VALOR} e {NO_PREDIO} nos dois idiomas."""
    out = {}
    for idioma in ("en", "pt"):
        s = molde[idioma]
        for k, v in valores.items():
            s = s.replace("{" + k + "}", v[idioma] if isinstance(v, dict) else moedas(v, idioma))
        if idioma == "pt":
            s = re.sub(r"(\d{1,3}(?:\.000){2,}) moedas", r"\1 de moedas", s)   # 1.000.000 de moedas
        out[idioma] = s
    return out


def expande(n):
    """Textos finais (chave -> {en, pt}) com os números da versão (normal ou rápida)."""
    retornos = {(s, t): ([n["tesouro"][t]] * 2 if s == "tes" else n["retornos"][t]) for (s, t) in OFERTAS}
    de_oferta = {k: st for st, (_, k, _) in OFERTAS.items()}
    out = {}
    for chave, v in TEXTOS.items():
        if chave in MOLDES:
            continue
        partes = chave.split(".")
        if partes[0] == "oferta" and partes[1] in de_oferta:
            st = de_oferta[partes[1]]
            v = preenche(v, APORTE=n["aporte"][st[1]], RET_MIN=retornos[st][0], RET_MAX=retornos[st][-1])
        out[chave] = v
    for (s, t), (_, k, _) in OFERTAS.items():
        out[f"oferta.{k}.retorno"] = preenche(TEXTOS["oferta.retorno"], RETORNO=retornos[(s, t)][0])
        if s == "tes":
            continue
        for rec in RECEITAS:
            for era in ERAS_DO_TAM[t]:
                out[f"fechamento.{k}.euforia.e{era}.{rec}"] = preenche(
                    TEXTOS[f"fechamento.{k}.euforia"], VALOR=ajuste(n, t, rec, era), NO_PREDIO=NO_PREDIO[era])
            out[f"fechamento.{k}.panico.{rec}"] = preenche(TEXTOS[f"fechamento.{k}.panico"], VALOR=ajuste(n, t, rec))
    return out


SOLTOS = [k for k in expande(NUMEROS) if k not in CHAVES_ASSET and k != "mod.descricao"]
TX = {k: G(TXT0 + i) for i, k in enumerate(SOLTOS)}
assert TXT0 + len(SOLTOS) <= TXT_FIM, "textos soltos passaram do bloco"

EST = lambda g: f"[Economy MetaStorage StorageAmount({g})]"   # noqa: E731  contador (sonda C)
LIG = lambda g: f"[Unlock IsUnlocked({g})]"                    # noqa: E731  marca (sonda C)
EXPR = {"{FASE}": f"[AssetForValue({MAP_FASE}, {EST(C_FASE)}) Text]",
        "{FAIXA}": f"[AssetForValue({MAP_DUR}, {EST(C_MIN)}) Text]",
        "{MIN}": EST(C_MIN)}


def dinamico(s):
    for k, v in EXPR.items():
        s = s.replace(k, v)
    return s


def textos_por_guid(n, idioma, extras=None):
    textos = expande(n)
    assert list(k for k in textos if k not in CHAVES_ASSET and k != "mod.descricao") == SOLTOS
    out = {}
    for k, guids in CHAVES_ASSET.items():
        for g in guids:
            out[g] = textos[k][idioma]
    for k, g in TX.items():
        out[g] = dinamico(textos[k][idioma])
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


def texto_asset(guid, nome, icone=None):
    return asset("Text", guid, nome, "\n        <Text />", icone=icone)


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
    return a_aviso(texto_guid, titulo=TX["fechamento.titulo"], icone=ICONE_FECHAMENTO)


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
def fase(n, guid, nome, etapa, categorias, titulo, fluff, alvo=None, fundo=None, obra=None,
         trava="<Locked />", custo="<Cost><Costs /></Cost>", descricao=None):
    """Uma fase da Bolsa (D28), com as categorias da sua era (D27). A fase seguinte é o UpgradeTarget (como o Tribunal do jogo, sonda A);
    a obra da passagem (materiais e mão de obra) fica na fase de origem.
    titulo: texto dinâmico com a fase do mercado. Vai na linha de baixo do nome do painel
    (BuildingCategoryName): no teste da v0.2, o painel e a tela de ofertas mostram o nome do prédio,
    não o MonumentHeadline, e o nome dinâmico apareceria cru na tela de ofertas (sonda C)."""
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
        img = (f"<Blueprint>{ART % 'obra_planta'}</Blueprint><PhasePlanned>{ART % fundo[0]}</PhasePlanned>"
               f"<PhaseFinished>{ART % fundo[1]}</PhaseFinished>")
    else:                                        # fase final, como o Tribunal pronto (101952)
        img = f"<Blueprint>{ART % 'obra_pronta'}</Blueprint>"
    return asset("Monument", guid, nome, f"""
        <Building>
          <BuildingCategoryName>{titulo}</BuildingCategoryName>
          <AssociatedRegions>Moderate</AssociatedRegions>
          <SecondPartyRelevant>0</SecondPartyRelevant>
        </Building>
        <Blocking />
        {custo}
        <Object>
          <Variations>{"".join(f"<Item><Filename>{c}</Filename></Item>" for c in CFG_OBRA.get(etapa, CFG_BOLSA))}</Variations>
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
          <MonumentEventsCategories>{"".join(f"<Item><EventCategory>{c}</EventCategory></Item>" for c in categorias)}</MonumentEventsCategories>
          <AccessEventText>{TX['predio.abrir_ofertas']}</AccessEventText>
          <ShutdownText>6783</ShutdownText>
          <MonumentFluff>{fluff}</MonumentFluff>
          <MonumentHeadline>{guid}</MonumentHeadline>
          <BackgroundImage>{img}
            <EventSelection>{ART % 'evento_selecao'}</EventSelection>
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
        <BusActivation />""", descricao=descricao, icone=ICONE_BOLSA)


def predios(n):
    custo1 = "<Cost><Costs>" + "".join(f"<Item><Ingredient>{g}</Ingredient><Amount>{q}</Amount></Item>"
                                       for g, q in n["custo_predio"]) + "</Costs></Cost>"
    livre = "<Locked><DefaultLockedState>0</DefaultLockedState></Locked>"
    cats = lambda era: [CATEGORIA[(s, era)] for s in SETORES + ("tes",)]   # noqa: E731
    return (
        fase(n, BOLSA1, "Imperial Exchange - Phase 1 - Brokerage Office", 1, cats(2),
             TX["painel.titulo.f1"], TX["predio.descricao"], alvo=BOLSA2, fundo=("obra_etapa1_planejada", "obra_etapa1"),
             obra=n["obra_1_2"], custo=custo1, trava=livre if n["rapido"] else "<Locked />",
             descricao=TX["predio.descricao"])
        + fase(n, BOLSA2, "Imperial Exchange - Phase 2 - Telegraph Room", 3, cats(3),
               TX["painel.titulo.f2"], TX["predio2.descricao"], alvo=BOLSA3, fundo=("obra_etapa2_planejada", "obra_etapa2"),
               obra=n["obra_2_3"], descricao=TX["predio2.descricao"])
        + fase(n, BOLSA3, "Imperial Exchange - Phase 3 - Trading Floor", 4, cats(4),
               TX["painel.titulo.f3"], TX["predio3.descricao"], descricao=TX["predio3.descricao"])
    )


def setor(guid, nome, s, ofertas):
    itens = "".join(f"<Item><Event>{o}</Event></Item>" for o in ofertas)
    return asset("MonumentEventCategory", guid, nome, f"""
        <Text />
        <Locked />
        <MonumentEventCategory>
          <Events>{itens}</Events>
          <PotentialCategoryReward>{TX['setor.retorno']}</PotentialCategoryReward>
          <CategoryDescriptionFluff>{TX[f'setor.{CHAVE_SETOR[s]}.descricao']}</CategoryDescriptionFluff>
          <CategoryBackground>{ART % ('cartao_' + FUNDO[s])}</CategoryBackground>
          <SizeSelectionBackground>{ART % ('evento_' + FUNDO[s])}</SizeSelectionBackground>
        </MonumentEventCategory>""", icone=ICONE_SETOR[s])


def setores():
    """Cada fase mostra a categoria de cada setor com mais tamanhos (D27); a mesma oferta em duas
    categorias passou na sonda A."""
    out = ""
    for s in SETORES + ("tes",):
        for era in (2, 3, 4):
            tams = [t for t in TAMANHOS if era in ERAS_DO_TAM[t]]
            out += setor(CATEGORIA[(s, era)], f"Imperial Exchange - {CHAVE_SETOR[s]} - Era {era}", s,
                         [OFERTAS[(s, t)][0] for t in tams])
    return out


def oferta(n, s, t):
    guid, chave, nome = OFERTAS[(s, t)]
    bens = "".join(
        f"<Item><MinAmount>10</MinAmount><MaxAmount>{q}</MaxAmount><GoodsOrPool>{g}</GoodsOrPool></Item>"
        for g, q in BENS[(s, t)]
    )
    # Tesouro: retorno fixo, o mesmo prêmio nas quatro faixas. Com uma faixa só, a oferta concluiu sem
    # mostrar recompensa e travou o prédio (teste da v0.3); sem mercadorias, a atratividade já vai a 400.
    # faixas 300 e 400: o dinheiro da faixa com um especialista do setor (v1.0)
    premios = ([PREMIO_TESOURO[t]] * 4 if s == "tes"
               else PREMIOS[t][:2] + [PREMIO_ESP[(s, t, r)] for r in RARIDADES])
    faixas = "".join(
        # a preparação começa com 100 de atratividade: a primeira faixa extra pede 200 (teste da v0.1)
        f"<Item><Reward>{p}</Reward>" + (f"<NeededAttractiveness>{(i + 1) * 100}</NeededAttractiveness>" if i else "") + "</Item>"
        for i, p in enumerate(premios)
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
          <BackgroundPreparation>{ART % 'evento_preparacao'}</BackgroundPreparation>
          <BackgroundRunning>{ART % ('evento_' + FUNDO[s])}</BackgroundRunning>
          <BackgroundReward>{FUNDO_RETORNO}</BackgroundReward>
          <SelectionText>{TX[k + 'escolha']}</SelectionText>
          <RunningText>{TX[k + 'andamento']}</RunningText>
          <RewardText>{TX[k + 'resultado']}</RewardText>
          <PotentialEventReward>{TX[k + 'retorno']}</PotentialEventReward>
          <MaxPreparationAttractiveness>400</MaxPreparationAttractiveness>
          <MinPreparationAttractiveness>100</MinPreparationAttractiveness>
          {f"<PreparationGoods>{bens}</PreparationGoods>" if bens else "<PreparationGoods />"}
          <ShortSizeName>{TX[f'oferta.tamanho.{t}']}</ShortSizeName>
          <RewardThresholds>{faixas}</RewardThresholds>
          <ReduceAttractivenessPerMinute>30</ReduceAttractivenessPerMinute>
          <CooldownAfterEvent>0</CooldownAfterEvent>
          <MonumentEventTypeSwitch>{TIPO_EVENTO}</MonumentEventTypeSwitch>
          <MonumentVariations><Item><VariationIndex>1</VariationIndex></Item></MonumentVariations>
        </MonumentEvent>
        <Cost>
          <Costs><Item><Ingredient>{MOEDAS}</Ingredient><Amount>{n['aporte'][t]}</Amount></Item></Costs>
        </Cost>""", icone=ICONE_SETOR[s])


def premio(guid, valor):
    return asset("MonumentEventReward", guid, f"Imperial Exchange - return {valor}", f"""
        <Text />
        <Reward>
          <RewardAssets><Item><Reward>{MOEDAS}</Reward><Amount>{valor}</Amount></Item></RewardAssets>
        </Reward>""", icone=ICONE_MOEDAS)


# especialistas (v1.0): incomum +10% de produtividade; raro +20% e −10% de manutenção ⚠️. Alvos: os da Euforia.
ESP_EFEITO = {"inc": (10, 0, "Uncommon", 30000), "rar": (20, -10, "Rare", 75000)}
ESP_PERFIL = {("fer", "inc"): ("PerkMale", "Crafting", "Navigation"), ("fer", "rar"): ("PerkFemale", "Crafting", "Navigation"),
              ("min", "inc"): ("PerkFemale", "Might", "Crafting"), ("min", "rar"): ("PerkMale", "Might", "Crafting"),
              ("pla", "inc"): ("PerkMale", "Hunting", "Medicine"), ("pla", "rar"): ("PerkFemale", "Hunting", "Medicine")}


def icone_esp(s, r):
    return ART % f"esp_{s}_{r}"


def especialista(s, r):
    prod, manut, raridade, preco = ESP_EFEITO[r]
    perk, attr1, attr2 = ESP_PERFIL[(s, r)]
    desc = TX[f"esp.{CHAVE_SETOR[s]}.{r}.descricao"]
    alvos = "".join(f"<Item><GUID>{g}</GUID></Item>" for g in ALVOS_EUFORIA[s])
    attrs = (f"<Item><Attribute>{perk}</Attribute><Amount>1</Amount></Item>"
             f"<Item><Attribute>{attr1}</Attribute><Amount>{20 if r == 'inc' else 30}</Amount></Item>"
             + (f"<Item><Attribute>{attr2}</Attribute><Amount>10</Amount></Item>" if r == "rar" else ""))
    manutencao = (f"<BuildingUpgrade><MaintenanceUpgrade><Value>{manut}</Value><Percental>1</Percental>"
                  "</MaintenanceUpgrade></BuildingUpgrade>") if manut else "<BuildingUpgrade />"
    return asset("GuildhouseItem", ESPEC[(s, r)], f"Imperial Exchange - specialist {s} {r}", f"""
        <Text />
        <Item><MaxStackSize>1</MaxStackSize><Rarity>{raridade}</Rarity><ItemType>Specialist</ItemType><TradePrice>{preco}</TradePrice></Item>
        <FactoryUpgrade><ProductivityUpgrade><Value>{prod}</Value><Percental>1</Percental></ProductivityUpgrade></FactoryUpgrade>
        <ItemEffect><EffectTargets>{alvos}</EffectTargets></ItemEffect>
        <ExpeditionAttribute><BaseMorale>0</BaseMorale><ExpeditionAttributes>{attrs}</ExpeditionAttributes>
          <ItemDifficulties>Easy;Average</ItemDifficulties><FluffText>{desc}</FluffText></ExpeditionAttribute>
        {manutencao}
        <Locked><DefaultLockedState>0</DefaultLockedState></Locked>""", descricao=desc, icone=icone_esp(s, r))
    # Locked: o padrão do molde é travado (properties.xml); os especialistas que o jogo base dá por sistema
    # (11657, por exemplo) vêm destravados.


def premio_esp(guid, valor, carta, icone):
    """Moedas e a carta do especialista (ver CARTA)."""
    return asset("MonumentEventReward", guid, f"Imperial Exchange - return {valor} and specialist", f"""
        <Text />
        <Reward>
          <RewardAssets><Item><Reward>{MOEDAS}</Reward><Amount>{valor}</Amount></Item><Item><Reward>{carta}</Reward><Amount>1</Amount></Item></RewardAssets>
        </Reward>""", icone=icone)


def a_item(item, qtd=1):
    return acao("ActionAddGoodsToItemContainer",
                f"<ActionAddGoodsToItemContainer><Goods><Item><Good>{item}</Good><Amount>{qtd}</Amount></Item></Goods>"
                "<ItemContainerObjects><IsBaseAutoCreateAsset>1</IsBaseAutoCreateAsset><Values><ObjectFilter>"
                f"<ObjectGUID>{ENTREPOSTOS}</ObjectGUID><CheckParticipantID>1</CheckParticipantID>"
                f"<ObjectSession>{VELHO_MUNDO}</ObjectSession></ObjectFilter>"
                "</Values></ItemContainerObjects></ActionAddGoodsToItemContainer>")


def especialistas(n):
    out = "".join(especialista(s, r) for (s, r) in ESPEC)
    for (s, r), g in CARTA.items():
        k = (s, r)
        out += asset("Product", g, f"Imperial Exchange - letter {s} {r} specialist", """
        <Locked><DefaultLockedState>0</DefaultLockedState></Locked>
        <Product>
          <StorageLevel>Meta</StorageLevel>
          <CanBeNegative>0</CanBeNegative>
          <HideInUI>1</HideInUI>
        </Product>""", icone=icone_esp(s, r))
        out += gatilho(T_CARTA[k], f"Imperial Exchange - deliver {s} {r} specialist", cond_contador(g, "AtLeast", 1),
                       acoes(a_soma(g, -1), a_item(ESPEC[k]), a_aviso(TXT_CHEGOU[k], icone=ESPEC[k])),
                       repete=True)
        out += texto_asset(TXT_CHEGOU[k], f"Imperial Exchange - text specialist {s} {r} arrived")
    for (s, t, r), g in PREMIO_ESP.items():
        valor = n["retornos"][t][2 + RARIDADES.index(r)]
        out += premio_esp(g, valor, CARTA[(s, r)], icone_esp(s, r))
    return out


def textos_chegada():
    """Aviso de chegada de cada especialista (GUID -> {en, pt})."""
    out = {}
    for (s, r), g in TXT_CHEGOU.items():
        nome = TEXTOS[f"esp.{CHAVE_SETOR[s]}.{r}.nome"]
        out[g] = {"en": f"Now at one of your trading posts, courtesy of the Exchange: {nome['en']}.",
                  "pt": f"Chegou a um dos seus entrepostos, cortesia da Bolsa: {nome['pt']}."}
    return out


# ---------------------------------------------------------------- efeito leve (D11)
def buffs(n):
    extra = n.get("alvos_teste", {"euf": (), "pan": ()})
    itens = lambda gs: "".join(f"<Item><GUID>{g}</GUID></Item>" for g in gs)   # noqa: E731
    out = ""
    for s in SETORES:
        out += asset("GuildhouseBuff", BUFF_EUF[s], f"Imperial Exchange - {CHAVE_SETOR[s]} boom buff", f"""
        <ItemEffect><EffectTargets>{itens(ALVOS_EUFORIA[s] + extra["euf"])}</EffectTargets></ItemEffect>
        <Text />
        <FactoryUpgrade><ProductivityUpgrade><Value>{n['efeito_produtividade']}</Value><Percental>1</Percental></ProductivityUpgrade></FactoryUpgrade>
        <BuildingUpgrade />
        <Buff />""", descricao=TX[f"buff.euforia.{CHAVE_SETOR[s]}.descricao"],
                     icone=ICONE_BUFF_EUF)
    return out + asset("TownhallBuff", BUFF_PAN, "Imperial Exchange - Panic buff", f"""
        <ItemEffect><EffectTargets>{itens((RESIDENCIAS_INVESTIDORES,) + extra["pan"])}</EffectTargets></ItemEffect>
        <Text />
        <BuildingUpgrade />
        <Buff />
        <PopulationUpgrade />
        <ResidenceUpgrade><AdditionalHappiness>{n['efeito_satisfacao']}</AdditionalHappiness></ResidenceUpgrade>""",
                       descricao=TX["buff.panico.descricao"],
                       icone=ICONE_BUFF_PAN)


# ---------------------------------------------------------------- jornal
PRIORIDADE = ("<StartValue>600</StartValue><LossOnPublish>0</LossOnPublish><RecoveryByInterval>0</RecoveryByInterval>"
              "<GainByNotPublished>0</GainByNotPublished><Minimum>0</Minimum><Maximum>700</Maximum>")


def artigo(guid, nome, chave, imagem, textos=None):
    """Artigo do jornal normal. Quem publica é o rastreador de marca do jogo (sonda C 0.5.0).
    O efeito do mercado vem do buff (D11), não do artigo: o efeito de artigo dura a edição inteira.
    textos: (manchete, texto) com GUID fixo, no lugar dos textos soltos da chave."""
    manchete, texto = textos or (TX[chave + '.manchete'], TX[chave + '.texto'])
    return asset("NewspaperArticle", guid, nome, f"""
        <NewspaperArticle>
          <Headline>{manchete}</Headline>
          <Subline>{texto}</Subline>
          <Image>{imagem}</Image>
          <Category>Progress</Category>
          <NewsPriority>{PRIORIDADE}</NewsPriority>
          <ArticleEffect>HappinessGlobal</ArticleEffect>
          <EffectValue>0</EffectValue>
        </NewspaperArticle>
        <Locked />
        <Trigger>{COND_SEMPRE}<ResetTrigger><IsBaseAutoCreateAsset>1</IsBaseAutoCreateAsset><Values><EmptyAutoCreateValue /></Values></ResetTrigger></Trigger>
        <TriggerSetup />""")


def icones():
    return "".join(asset("Icon", g, f"Imperial Exchange - icon {arq}", "", icone=ART % arq) for g, arq in ARQ_ICONE.items())


def imagens_jornal():
    """NewspaperImage próprios: artigos usam o tamanho grande; a edição especial, os três."""
    out = ""
    for g, arq in ARQ_JORNAL.items():
        tam = ("Small", "Medium", "Big") if g in (IMAGEM_ESPECIAL, IMAGEM_FAIR) else ("Big",)
        corpo = "".join(f"<{t}><Image>{ART % arq}</Image></{t}>" for t in tam)
        out += asset("NewspaperImage", g, f"Imperial Exchange - newspaper image {arq}",
                     f"<NewspaperImage><Size>{corpo}</Size></NewspaperImage>")
    return out


def especial(guid, nome, chave, imagem=IMAGEM_ESPECIAL):
    return asset("NewspaperSpecialEditionArticle", guid, nome, f"""
        <NewspaperSpecialEditionArticle>
          <SpecialEditionHeadline>{TX[chave + '.manchete']}</SpecialEditionHeadline>
          <SpecialEditionSubline>{TX[chave + '.texto']}</SpecialEditionSubline>
          <SpecialEditionImage>{imagem}</SpecialEditionImage>
        </NewspaperSpecialEditionArticle>""")


# ---------------------------------------------------------------- ciclo de mercado
def sorteio3(ramos):
    """Uma de três listas de ações, com chances iguais (como a duração)."""
    a, b, c = ramos
    return a_sorteio(33, a, [a_sorteio(50, b, c)])


def outros(s):
    return [o for o in SETORES if o != s]


def ciclo(n, rv):
    """Calmaria → Euforia de um setor; Euforia → Pânico do mesmo setor (40%) ou Calmaria; Pânico → Calmaria.

    C_FASE guarda fase e setor: 1–3 Calmaria (com o setor da próxima Euforia), 4–6 Euforia, 7–9 Pânico,
    na ordem de SETORES. Cada virada é uma soma fixa (+3, +3, −3, −6), feita pelo gatilho geral. O setor é
    sorteado na entrada da Calmaria, por um gatilho que responde a um pedido e lê o setor anterior (a soma
    depende dele). O mesmo padrão de pedido responde na Euforia e no Pânico com o aviso, o efeito leve,
    o artigo e a edição especial do setor. Pedido e resposta: o padrão da previsão (v0.2).

    Cada fase guarda a sua duração no contador de minutos ao entrar. O gatilho de fim só é armado 12 s
    depois (sonda B: armado no mesmo instante, lê o contador antigo e dispara na hora).
    O efeito leve liga na entrada da fase, com prazo, e desliga na saída.
    rv: ações extras dos rivais na entrada da Euforia e do Pânico.
    """
    ms = n["efeito_ms"]

    def entra_calmaria(sorteia=True):
        return ([a_duracao(n["dur_cal"]), a_destrava(F_CAL), a_trava(*OUTRO.values()), a_aviso(TX["aviso.calmaria"]),
                 a_registra(ARM_CAL), a_destrava(PEDE_DISP)] + ([a_destrava(PEDE_SORTEIO)] if sorteia else []))

    def entra_euforia():
        vai_panico = [a_registra(ARM_EUF_P), a_destrava(PEDE_PAN)]
        vai_calmaria = [a_registra(ARM_EUF_C), a_destrava(PEDE_CAL)]
        return [a_trava(F_CAL, *PREV_SETOR.values()), a_soma(C_FASE, 3), a_duracao(n["dur_euf"]),
                a_destrava(F_EUF, PEDE_EUF_S), a_sorteio(n["chance_panico"], vai_panico, vai_calmaria),
                *rv.get("virada_euforia", [])]

    def entra_panico():
        return [a_soma(C_FASE, 3), a_duracao(n["dur_pan"]), a_destrava(F_PAN, PEDE_PAN_S), a_buff(BUFF_PAN, ms),
                a_registra(ARM_PAN), *rv.get("virada_panico", [])]

    sai_euforia = [a_trava(F_EUF, PREV_CAL, PREV_PAN, PEDE_CAL, PEDE_PAN, *EUF.values())] + [
        a_buff(BUFF_EUF[s], ms, liga=False) for s in SETORES]
    fim = cond_contador(C_MIN, "AtMost", 0)
    arma = lambda g, nome, alvo: gatilho(g, nome, cond_tempo(12), acoes(a_registra(alvo)), auto=False)  # noqa: E731
    liberar = (
        "" if n["rapido"] else
        gatilho(T_LIBERA, "Imperial Exchange - unlock the Brokerage Office with Artisans",
                cond_contador(POP_ARTESAOS, "AtLeast", n["artesaos_para_liberar"], "PopulationByLevel"),
                acoes(a_destrava(BOLSA1)))
    )
    # início: o primeiro setor sai do zero (C_FASE 0 → 1, 2 ou 3), pelo pedido que lê o boato da Era 1 (boatos())
    inicio = "".join(
        gatilho(T_INICIO[era], f"Imperial Exchange - cycle starts (era {era} mark, once)", cond_marcas(MARCA_ERA[era]),
                depois=(cond_contador(C_INICIO, "AtMost", 0),
                        acoes(a_soma(C_INICIO, 1), a_trava(BOATOS_ON), a_destrava(PEDE_PRIMEIRO),
                              *entra_calmaria(sorteia=False), a_registra(T_TIQUE))))
        for era in (2, 3, 4))
    # troca de setor na entrada da Calmaria: lê o setor anterior
    sorteios = "".join(
        gatilho(R_SORTEIO[s], f"Imperial Exchange - next boom sector (from {CHAVE_SETOR[s]})", cond_marcas(PEDE_SORTEIO, SETOR[s]),
                acoes(a_trava(PEDE_SORTEIO), sorteio3([
                    [a_destrava(PEDE_PREV_SETOR)] if d == s else
                    [a_trava(SETOR[s]), a_destrava(SETOR[d], PEDE_PREV_SETOR), a_soma(C_FASE, NUM_SETOR[d] - NUM_SETOR[s])]
                    for d in SETORES])), repete=True)
        for s in SETORES)
    respostas = "".join(
        gatilho(R_EUF[s], f"Imperial Exchange - {CHAVE_SETOR[s]} boom begins", cond_marcas(PEDE_EUF_S, SETOR[s]),
                acoes(a_trava(PEDE_EUF_S), a_destrava(EUF[s], *(OUTRO[o] for o in outros(s))), a_buff(BUFF_EUF[s], ms),
                      a_aviso(TX[f"aviso.euforia.{CHAVE_SETOR[s]}"], icone=ICONE_EUFORIA)), repete=True)
        + gatilho(R_PAN[s], f"Imperial Exchange - {CHAVE_SETOR[s]} panic begins", cond_marcas(PEDE_PAN_S, SETOR[s]),
                  acoes(a_trava(PEDE_PAN_S), a_destrava(PAN[s]), a_aviso(TX[f"aviso.panico.{CHAVE_SETOR[s]}"], icone=ICONE_PANICO),
                        a_edicao_especial(ESP_PAN[s], ESP_FAIR)), repete=True)
        for s in SETORES)
    return liberar + inicio + sorteios + respostas + (
        gatilho(T_TIQUE, "Imperial Exchange - one minute of market phase", cond_tempo(n["tique_s"]),
                acoes(a_soma(C_MIN, -1)), auto=False, repete=True)
        + arma(ARM_CAL, "Imperial Exchange - arm end of Calm", FIM_CAL)
        + arma(ARM_EUF_P, "Imperial Exchange - arm end of Boom (to Panic)", FIM_EUF_P)
        + arma(ARM_EUF_C, "Imperial Exchange - arm end of Boom (to Calm)", FIM_EUF_C)
        + arma(ARM_PAN, "Imperial Exchange - arm end of Panic", FIM_PAN)
        + gatilho(FIM_CAL, "Imperial Exchange - Calm ends: Boom", fim, acoes(*entra_euforia()), auto=False)
        + gatilho(FIM_EUF_P, "Imperial Exchange - Boom ends: Panic", fim,
                  acoes(*sai_euforia, *entra_panico()), auto=False)
        + gatilho(FIM_EUF_C, "Imperial Exchange - Boom ends: Calm", fim,
                  acoes(*sai_euforia, a_soma(C_FASE, -3), *entra_calmaria()), auto=False)
        + gatilho(FIM_PAN, "Imperial Exchange - Panic ends: Calm", fim,
                  acoes(a_trava(F_PAN, *PAN.values()), a_buff(BUFF_PAN, ms, liga=False), a_soma(C_FASE, -6),
                        *entra_calmaria()), auto=False)
    )


def boatos(n):
    """Era 1 (D10, D38): sem Bolsa, de tempos em tempos um sorteio publica um boato no jornal apontando um setor
    (o primeiro 20 min depois do começo, os outros a cada 100 min: um boato por edição, no máximo).
    Só o último boato vale. Quando a Bolsa abre, o início do ciclo pede o primeiro setor: segue o boato com a
    precisão da Era 1 (55%) e, no erro, um dos outros dois; sem boato, sorteio igual. Na Era 1 não há aviso,
    efeito nem oferta: o jogo segue igual para quem ignora a Bolsa.

    BOATOS_ON e SEM_BOATO ligam no começo de uma partida em que o ciclo ainda não começou (inclusive num save
    da 1.0 sem Bolsa); o relógio dos boatos só é registrado aí. Exatamente uma entre SEM_BOATO e BOATO[*] fica
    ligada até a Bolsa abrir: é o que garante a resposta ao pedido do primeiro setor."""
    escolhe = lambda s: [a_soma(C_FASE, NUM_SETOR[s]), a_destrava(SETOR[s], PEDE_PREV_SETOR)]   # noqa: E731
    publica = lambda s: ([a_trava(SEM_BOATO, *BOATO.values()), a_destrava(BOATO[s])]           # noqa: E731
                         + ([a_aviso(TEXTO_TESTE_BOATO[s])] if n["rapido"] else []))
    out = (gatilho(T_BOATOS_LIGA, "Imperial Exchange - era 1 rumours on (cycle not started)",
                   cond_contador(C_INICIO, "AtMost", 0),
                   acoes(a_destrava(BOATOS_ON, SEM_BOATO), a_registra(T_BOATO_PRIMEIRO)))
           + gatilho(T_BOATO_PRIMEIRO, "Imperial Exchange - era 1 first rumour", cond_tempo(n["boato_primeiro_s"]),
                     acoes(a_destrava(PEDE_BOATO), a_registra(T_BOATO_RELOGIO)), auto=False)
           + gatilho(T_BOATO_RELOGIO, "Imperial Exchange - era 1 rumour clock", cond_tempo(n["boato_intervalo_s"]),
                     acoes(a_destrava(PEDE_BOATO)), auto=False, repete=True)
           + gatilho(R_BOATO, "Imperial Exchange - era 1 rumour draw", cond_marcas(PEDE_BOATO, BOATOS_ON),
                     acoes(a_trava(PEDE_BOATO), a_sorteio(n["boato_chance"], [sorteio3([publica(s) for s in SETORES])],
                                                          [a_trava(PEDE_BOATO)])), repete=True))
    for s in SETORES:
        o1, o2 = outros(s)
        out += gatilho(R_PRIMEIRO[s], f"Imperial Exchange - first boom sector after the {CHAVE_SETOR[s]} rumour "
                                      f"({n['boato_precisao']}%)",
                       cond_marcas(PEDE_PRIMEIRO, BOATO[s]),
                       acoes(a_trava(PEDE_PRIMEIRO, *BOATO.values()),
                             a_sorteio(n["boato_precisao"], escolhe(s), [a_sorteio(50, escolhe(o1), escolhe(o2))])),
                       repete=True)
    out += gatilho(R_PRIMEIRO_SEM, "Imperial Exchange - first boom sector (no rumour)", cond_marcas(PEDE_PRIMEIRO, SEM_BOATO),
                   acoes(a_trava(PEDE_PRIMEIRO, SEM_BOATO), sorteio3([escolhe(s) for s in SETORES])), repete=True)
    return out


def textos_boatos():
    return {TXT_BOATO[(s, p)]: TEXTOS_BOATOS[f"boato.{CHAVE_SETOR[s]}.{p}"] for s in SETORES for p in ("manchete", "texto")}


def disputa(n):
    """Oferta disputada (D39). Só vale com rival de IA vivo na partida (HA_RIVAL, do contador C_RIVAIS de rivais.py).

    1. Sorteio: cada entrada na Calmaria liga PEDE_DISP. R_DISP sorteia um setor disputado com chances iguais:
       liga DISP[d] e LIVRE dos outros dois. Sem rival, o pedido espera; quando o último rival cai, as marcas
       de disputa apagam e as ofertas deixam de ser acertadas.
    2. Era 4: o pedido de aviso fica ligado até haver Pregão; aí anuncia o setor disputado do ciclo (antes de
       abrir a oferta). O tooltip da Era 4 mostra o setor e os rivais vivos.
    3. Abertura: T_ABRE detecta a oferta em andamento (rearmado junto com a detecção do fechamento) e pede a
       foto da disputa. A resposta guarda DISP_OF ou LIVRE_OF; nas Eras 3 e 4 o telégrafo avisa a disputa.
       Guardar na abertura faz o aviso do Pregão valer até o fechamento, mesmo que o ciclo vire no meio.
    4. Fechamento: FECHOU_D liga junto com FECHOU; o acerto lê DISP_OF ou LIVRE_OF, paga e avisa à parte.
       Sem foto (nenhum rival), FECHOU_D fica ligado até a próxima abertura, que o apaga antes de pedir a foto.
    O artigo do jornal sai pelo rastreador de marca quando DISP[s] liga: na Era 2 é a única pista, e atrasada.
    O Tesouro fica de fora (não tem fechamento).
    """
    pct = n["disputa"]
    teste = lambda s: [a_aviso(TEXTO_TESTE_DISP[s])] if n["rapido"] else []   # noqa: E731
    sorteia = lambda d: ([a_destrava(DISP[d], *(LIVRE[o] for o in outros(d)), PEDE_AVISO_DISP)]   # noqa: E731
                         + teste(d))
    out = (gatilho(T_HA_LIGA, "Imperial Exchange - contest: a rival is in the game",
                   cond_contador(C_RIVAIS, "AtLeast", 1),
                   acoes(a_destrava(HA_RIVAL), a_registra(T_HA_DESLIGA)))
           + gatilho(T_HA_DESLIGA, "Imperial Exchange - contest: no rival left",
                     cond_contador(C_RIVAIS, "AtMost", 0),
                     acoes(a_trava(HA_RIVAL, *DISP.values(), *LIVRE.values()), a_registra(T_HA_LIGA)), auto=False)
           + gatilho(R_DISP, "Imperial Exchange - contest: draw the contested sector", cond_marcas(PEDE_DISP, HA_RIVAL),
                     acoes(a_trava(PEDE_DISP, *DISP.values(), *LIVRE.values()), sorteio3([sorteia(d) for d in SETORES])),
                     repete=True))
    for s in SETORES:
        out += gatilho(R_AVISO_DISP[s], f"Imperial Exchange - contest: Trading Floor announces {CHAVE_SETOR[s]}",
                       cond_marcas(PEDE_AVISO_DISP, DISP[s], ERA4),
                       acoes(a_trava(PEDE_AVISO_DISP), a_aviso(TXD[f"disputa.pregao.{CHAVE_SETOR[s]}"])), repete=True)
    k, a = G_GUARDA0, G_ACERTO0
    for (s, t) in _OF9:
        of, _, nome = OFERTAS[(s, t)]
        pede, d_of, l_of, fechou = PEDE_OF[(s, t)], DISP_OF[(s, t)], LIVRE_OF[(s, t)], FECHOU_D[(s, t)]
        out += gatilho(T_ABRE[(s, t)], f"Imperial Exchange - contest: {nome} opens", cond_oferta(of),
                       acoes(a_trava(fechou, d_of, l_of), a_destrava(pede)))
        respostas = [(f"{nome} opened uncontested", (pede, LIVRE[s]), [a_destrava(l_of)])]
        respostas += [(f"{nome} opened contested (era {era})", (pede, DISP[s], MARCA_ERA[era]),
                       [a_destrava(d_of)] + ([a_aviso(TXD[f"disputa.telegrama.{CHAVE_SETOR[s]}"])] if era >= 3 else []))
                      for era in ERAS_DO_TAM[t]]
        for i, (rotulo, marcas_, extra) in enumerate(respostas):
            out += gatilho(G(k + i), f"Imperial Exchange - contest: {rotulo}", cond_marcas(*marcas_),
                           acoes(a_trava(pede), *extra), repete=True)
        k += 4
        for i, (f, marca_of) in enumerate((("disputada", d_of), ("livre", l_of))):
            valor = round(n["aporte"][t] * pct[f] / 100)
            out += gatilho(G(a + i), f"Imperial Exchange - contest: {nome} closed {'contested' if f == 'disputada' else 'uncontested'}",
                           cond_marcas(fechou, marca_of),
                           acoes(a_trava(fechou, marca_of), a_soma(MOEDAS, valor),
                                 a_aviso_fechamento(TXD[f"disputa.fechou.{f}.{t}"])), repete=True)
        a += 2
    assert k <= G_ACERTO0 and a <= 3200
    return out


def textos_disputa(n):
    """Textos da disputa com GUID fixo; o acerto de fechamento leva o valor de cada tamanho."""
    out = {}
    for k, g in TXD.items():
        partes = k.split(".")
        if partes[1] == "fechou":
            f, t = partes[2], partes[3]
            out[g] = preenche(TEXTOS_DISPUTA[f"disputa.fechou.{f}"], VALOR=round(n["aporte"][t] * n["disputa"][f] / 100))
        else:
            out[g] = TEXTOS_DISPUTA[k]
    if n["rapido"]:
        out.update({g: {"en": f"Test build: contested sector drawn ({CHAVE_SETOR[s]}).",
                        "pt": f"Versão de teste: setor disputado sorteado ({CHAVE_SETOR[s]})."}
                    for s, g in TEXTO_TESTE_DISP.items()})
    return out


def previsao(n):
    """Duas previsões com a precisão da era do prédio (65, 85, 95%).

    Na Calmaria, o setor da próxima Euforia: o pedido liga junto com o setor sorteado; um gatilho por
    (setor, era) anuncia o certo ou, no erro, um dos outros dois. PREV_SETOR guarda o anunciado.
    Na Euforia, a fase seguinte (Pânico ou Calmaria), como na v0.2. PREV_* guarda o anunciado.
    O sorteio de uma lista de ações não lê marcas; por isso um pedido e um gatilho permanente por era."""
    out, k = "", G_PREV_SETOR0
    anuncia = lambda s: [a_aviso(TX[f"aviso.previsao.{CHAVE_SETOR[s]}"]), a_destrava(PREV_SETOR[s])]   # noqa: E731
    for s in SETORES:
        o1, o2 = outros(s)
        for era, p in n["precisao_era"].items():
            out += gatilho(G(k), f"Imperial Exchange - sector forecast ({CHAVE_SETOR[s]}, era {era}, {p}%)",
                           cond_marcas(PEDE_PREV_SETOR, SETOR[s], MARCA_ERA[era]),
                           acoes(a_trava(PEDE_PREV_SETOR), a_sorteio(p, anuncia(s), [a_sorteio(50, anuncia(o1), anuncia(o2))])),
                           repete=True)
            k += 1
    assert k <= G_PREV0
    k = G_PREV0
    for pedido, certo, errado, m_certo, m_errado in (
            (PEDE_PAN, "aviso.euforia.prev_panico", "aviso.euforia.prev_calmaria", PREV_PAN, PREV_CAL),
            (PEDE_CAL, "aviso.euforia.prev_calmaria", "aviso.euforia.prev_panico", PREV_CAL, PREV_PAN)):
        for era, p in n["precisao_era"].items():
            out += gatilho(G(k), f"Imperial Exchange - forecast (era {era}, {p}%)", cond_marcas(pedido, MARCA_ERA[era]),
                           acoes(a_trava(pedido), a_sorteio(p, [a_aviso(TX[certo]), a_destrava(m_certo)],
                                                            [a_aviso(TX[errado]), a_destrava(m_errado)])),
                           repete=True)
            k += 1
    assert k <= G_DETECTA0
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
            + gatilho(T_BOAS_VINDAS, "Imperial Exchange - welcome notice (Brokerage Office built)",
                      cond_contador(BOLSA1, "AtLeast", 1, "ObjectBuilt"), acoes(a_aviso(TX_BOAS_VINDAS)))
            + gatilho(T_ERA3, "Imperial Exchange - era 3 (Telegraph Room built)",
                      cond_contador(BOLSA2, "AtLeast", 1, "ObjectBuilt"),
                      acoes(a_trava(ERA2), a_destrava(ERA3), a_aviso(TX["aviso.era3"])))
            + gatilho(T_ERA4, "Imperial Exchange - era 4 (Trading Floor built)",
                      cond_contador(BOLSA3, "AtLeast", 1, "ObjectBuilt"),
                      acoes(a_trava(ERA2, ERA3), a_destrava(ERA4), a_aviso(TX["aviso.era4"]))))


def fechamento(n):
    """No fechamento da oferta, a fase do mercado e o setor decidem o ajuste sobre o retorno base (D30).

    Por oferta: um par detecção/rearme (D30) e uma marca de passagem. Toda ação fica no subgatilho: no
    teste da v0.2, as ações do gatilho principal de um gatilho com SubTriggers não rodaram de forma confiável.
    Os pagamentos leem a marca de passagem junto com a marca da fase do setor: Euforia do setor (com a
    era: o bônus encolhe quando a informação melhora), Pânico do setor, Calmaria, ou agitação em outro
    setor (só o retorno base). As marcas de setor ligam alguns segundos depois da virada; enquanto isso a
    marca de passagem espera. O Tesouro não tem fechamento: o retorno é fixo.
    """
    out, k, d = "", G_PAGA0, G_DETECTA0
    for s in SETORES:
        for t in TAMANHOS:
            of, chave, nome = OFERTAS[(s, t)]
            fechou, t_of, t_re = FECHOU[(s, t)], G(d), G(d + 1)
            d += 2
            out += (gatilho(t_of, f"Imperial Exchange - {nome} closes", cond_oferta(of),
                            depois=(cond_tempo(n["duracao_s"]),
                                    acoes(a_destrava(fechou, FECHOU_D[(s, t)]), a_trava(PEDE_OF[(s, t)]),
                                          a_registra(t_re))))
                    + gatilho(t_re, f"Imperial Exchange - re-arm {nome} closing", cond_tempo(5),
                              acoes(a_registra(t_of), a_registra(T_ABRE[(s, t)])), auto=False))
            casos = [(f"in the boom (era {era}, {rec} revenue)", (EUF[s], MARCA_ERA[era], REC[rec]),
                      ajuste(n, t, rec, era), f"euforia.e{era}.{rec}") for rec in RECEITAS for era in ERAS_DO_TAM[t]]
            casos += [(f"in the panic ({rec} revenue)", (PAN[s], REC[rec]), ajuste(n, t, rec), f"panico.{rec}")
                      for rec in RECEITAS]
            casos += [("in the calm", (F_CAL,), 0, "calmaria"),
                      ("while another sector moved", (OUTRO[s],), 0, "outro")]
            for rotulo, marcas_, valor, texto in casos:
                pagar = [a_soma(MOEDAS, valor)] if valor else []
                out += gatilho(G(k), f"Imperial Exchange - {nome} closed {rotulo}", cond_marcas(fechou, *marcas_),
                               acoes(a_trava(fechou), *pagar, a_aviso_fechamento(TX[f"fechamento.{chave}.{texto}"])),
                               repete=True)
                k += 1
    assert d <= 1260 and k <= 1500
    return out + receita(n)


def receita(n):
    """Marca de receita da partida (D14). A média liga primeiro, quando o ciclo já começou (também num
    save antigo); se a partida for farta ou escassa, um gatilho troca a marca. Se a condição de dificuldade
    nunca valer, fica a média e os pagamentos seguem funcionando."""
    teste = n["rapido"]
    aviso = lambda rec: [a_aviso(G(1110 + RECEITAS.index(rec)))] if teste else []   # noqa: E731
    out = gatilho(T_REC0, "Imperial Exchange - revenue setting: medium by default",
                  cond_contador(C_INICIO, "AtLeast", 1),
                  acoes(a_destrava(REC["media"]), *(a_registra(g) for g in T_REC.values()),
                        *([a_registra(T_REC_TESTE)] if teste else [])))
    if teste:
        out += gatilho(T_REC_TESTE, "Imperial Exchange - (test) revenue setting is medium",
                       cond_dificuldade("media"), acoes(*aviso("media")), auto=False)
    for rec, g in T_REC.items():
        out += gatilho(g, f"Imperial Exchange - revenue setting: {rec}", cond_dificuldade(rec),
                       acoes(a_trava(REC["media"]), a_destrava(REC[rec]), *aviso(rec)), auto=False)
    return out


def cond_dificuldade(rec):
    return ("<TriggerCondition><Template>ConditionCorporationDifficulty</Template><Values><Condition />"
            f"<ConditionCorporationDifficulty><DifficultyRevenue>{DIFICULDADE[rec]}</DifficultyRevenue>"
            "</ConditionCorporationDifficulty></Values></TriggerCondition>")


# ---------------------------------------------------------------- painel (título e tooltip)
def mapa(guid, nome, faixas):
    itens = "".join(f"<Item><ValidFrom>{v}</ValidFrom><Asset>{a}</Asset></Item>" for v, a in faixas)
    return asset("ValueAssetMap", guid, nome,
                 f"\n        <ValueAssetMap><ValueAssetMap>{itens}</ValueAssetMap></ValueAssetMap>")


def mapas(n):
    a, b = n["dur_faixas"]
    faixas = ([(-1000000, TX["fase.nenhuma"]), (1, TX["fase.calmaria"])]
              + [(3 + NUM_SETOR[s], TX[f"fase.euforia.{CHAVE_SETOR[s]}"]) for s in SETORES]
              + [(6 + NUM_SETOR[s], TX[f"fase.panico.{CHAVE_SETOR[s]}"]) for s in SETORES]
              + [(10, TX["fase.nenhuma"])])
    return (mapa(MAP_FASE, "Imperial Exchange - map: market phase and sector", faixas)
            + mapa(MAP_DUR, "Imperial Exchange - map: time left band", [
                (-1000000, TX["faixa.curta"]), (a, TX["faixa.media"]), (b, TX["faixa.longa"])]))


SEMPRE = "<VisibilityElement><ElementType><ElementType>2</ElementType></ElementType><OperatorType /></VisibilityElement>"


def se_marca(g):
    return ("<VisibilityElement><ElementType><ElementType>1</ElementType></ElementType><CompareOperator />"
            f"<ResultType /><Condition>{LIG(g)}</Condition></VisibilityElement>")


def linha(rotulo_tx, valor, visivel=SEMPRE, icone=None):
    """Rótulo por TextGUID (traduz); valor literal com expressão (não depende de idioma).
    O tipo 4 sempre reserva o lugar do ícone: sem ícone, aparece um quadrado escuro (teste da v1.0)."""
    ic = f"<Icon><IconGUID>{icone}</IconGUID></Icon>" if icone else ""
    return (f"<InfoElement><ElementType>4</ElementType>{visivel}{ic}"
            f"<Text><TextGUID>{rotulo_tx}</TextGUID><Style /></Text>"
            f"<Value><Text>{valor}</Text><Style /></Value><WarningType /><BackgroundType /></InfoElement>")


def nota(texto_tx, visivel=SEMPRE):
    return f"<InfoElement><ElementType>5</ElementType>{visivel}<Text><TextGUID>{texto_tx}</TextGUID><Style /></Text></InfoElement>"


def grupo(visivel, conteudo):
    return f"<InfoElement><ElementType>8</ElementType><ChildCount>1</ChildCount>{visivel}{conteudo}</InfoElement>"


def texto_de(tx):
    return f"[AssetData({tx}) Text]"


def infotip(n, rv=None):
    """Bloco do Escritório no tooltip do menu de construção (sonda C: ModOp no InfoTip 25000020).
    Na Era 4, com rival vivo, também o setor disputado do ciclo e os rivais na partida (D39)."""
    presenca = (rv or {}).get("presenca", [])
    disputa_ = grupo(se_marca(HA_RIVAL),
                     "".join(linha(TXD["disputa.tip.setor"], texto_de(CATEGORIA[(s, 2)]), se_marca(DISP[s]), CATEGORIA[(s, 2)])
                             for s in SETORES)
                     + "".join(linha(TXD["disputa.tip.rival"], f"[AssetData({perfil}) Text]", se_marca(p), perfil)
                               for p, perfil in presenca))

    def bloco_era(era):
        conf = f"{n['precisao_era'][era]}%"
        tempo = EXPR["{FAIXA}"] if era == 3 else EXPR["{MIN}"] + " min"
        return grupo(se_marca(MARCA_ERA[era]),
                     linha(TX["tip.tempo"], tempo, icone=ICONE_TIP["tempo"])
                     + linha(TX["tip.previsao"], texto_de(TX["fase.euforia"]), se_marca(F_CAL), ICONE_TIP["previsao"])
                     # o nome do setor está no GUID da categoria (CHAVES_ASSET)
                     + "".join(linha(TX["tip.prev_setor"], texto_de(CATEGORIA[(s, 2)]), se_marca(PREV_SETOR[s]), CATEGORIA[(s, 2)])
                               for s in SETORES)
                     + linha(TX["tip.previsao"], texto_de(TX["fase.calmaria"]), se_marca(F_PAN), ICONE_TIP["previsao"])
                     + linha(TX["tip.previsao"], texto_de(TX["fase.panico"]), se_marca(PREV_PAN), ICONE_TIP["previsao"])
                     + linha(TX["tip.previsao"], texto_de(TX["fase.calmaria"]), se_marca(PREV_CAL), ICONE_TIP["previsao"])
                     + linha(TX["tip.confianca"], conf, se_marca(F_EUF), ICONE_TIP["confianca"])
                     + (disputa_ if era == 4 else "")
                     + linha(TX["tip.acoes_recebe"], "[Money ShareIncome]", icone=ICONE_TIP["acoes_recebe"])
                     + linha(TX["tip.acoes_paga"], "[Money ShareLoosings]", icone=ICONE_TIP["acoes_paga"]))
    linhas = (
        linha(TX["tip.mercado"], EXPR["{FASE}"], icone=ICONE_TIP["mercado"])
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
    # o retorno aparece num quadro com ícone na escolha de setor e de tamanho (como o 14428 da Feira Mundial)
    textos = "".join(texto_asset(g, f"Imperial Exchange - text {k}", ICONE_MOEDAS if k.endswith(".retorno") else None)
                     for k, g in TX.items())
    if n["rapido"]:
        textos += "".join(texto_asset(g, "Imperial Exchange - text (test) revenue setting") for g in TEXTO_TESTE)
        textos += "".join(texto_asset(g, f"Imperial Exchange - text (test) rumour {s}") for s, g in TEXTO_TESTE_BOATO.items())
        textos += "".join(texto_asset(g, f"Imperial Exchange - text (test) contested {s}") for s, g in TEXTO_TESTE_DISP.items())
    textos += "".join(texto_asset(g, f"Imperial Exchange - text {k}",
                                  ICONE_MOEDAS if k.startswith("disputa.fechou") else None) for k, g in TXD.items()
                      if not k.startswith("disputa.artigo"))
    textos += texto_asset(TX_BOAS_VINDAS, "Imperial Exchange - text ajuda.boas_vindas")
    nomes_marcas = [
        (F_CAL, "phase Calm"), (F_EUF, "phase Boom"), (F_PAN, "phase Panic"),
        (PREV_CAL, "forecast announced: Calm"), (PREV_PAN, "forecast announced: Panic"),
        (ERA2, "era 2 (Brokerage Office)"), (ERA3, "era 3 (Telegraph Room)"), (ERA4, "era 4 (Trading Floor)"),
        (PEDE_PAN, "forecast request: Panic is next"), (PEDE_CAL, "forecast request: Calm is next"),
        (PEDE_SORTEIO, "request: draw the next boom sector"), (PEDE_PREV_SETOR, "request: sector forecast"),
        (PEDE_EUF_S, "request: sector boom begins"), (PEDE_PAN_S, "request: sector panic begins")]
    for s in SETORES:
        c = CHAVE_SETOR[s]
        nomes_marcas += [(SETOR[s], f"cycle sector: {c}"), (EUF[s], f"boom in {c}"), (PAN[s], f"panic in {c}"),
                         (OUTRO[s], f"boom or panic outside {c}"), (PREV_SETOR[s], f"forecast announced: boom in {c}")]
    nomes_marcas += [(g, f"{OFERTAS[st][2]} just closed") for st, g in FECHOU.items()]
    nomes_marcas += [(g, f"game revenue setting: {rec}") for rec, g in REC.items()]
    nomes_marcas += [(BOATO[s], f"era 1 rumour: {CHAVE_SETOR[s]}") for s in SETORES]
    nomes_marcas += [(BOATOS_ON, "era 1 rumours on"), (SEM_BOATO, "no era 1 rumour yet"),
                     (PEDE_PRIMEIRO, "request: first boom sector"), (PEDE_BOATO, "request: era 1 rumour draw")]
    nomes_marcas += [(HA_RIVAL, "contest: a rival is in the game"), (PEDE_DISP, "request: draw the contested sector"),
                     (PEDE_AVISO_DISP, "request: Trading Floor announces the contest")]
    nomes_marcas += [(DISP[s], f"contested sector: {CHAVE_SETOR[s]}") for s in SETORES]
    nomes_marcas += [(LIVRE[s], f"uncontested sector: {CHAVE_SETOR[s]}") for s in SETORES]
    for st in _OF9:
        o = OFERTAS[st][2]
        nomes_marcas += [(PEDE_OF[st], f"request: contest snapshot of {o}"), (DISP_OF[st], f"{o} opened contested"),
                         (LIVRE_OF[st], f"{o} opened uncontested"), (FECHOU_D[st], f"{o} just closed (contest)")]
    marcas = "".join(marca(g, f"Imperial Exchange - {nome}") for g, nome in nomes_marcas)
    ofertas = (setores() + "".join(oferta(n, s, t) for (s, t) in OFERTAS)
               + "".join(premio(g, v) for t in TAMANHOS for g, v in zip(PREMIOS[t], n["retornos"][t]))
               + "".join(premio(PREMIO_TESOURO[t], n["tesouro"][t]) for t in TAMANHOS)
               + especialistas(n))
    jornal = icones() + imagens_jornal() + (artigo(ART_CAL, "Imperial Exchange - article: Calm", "artigo.calmaria", IMAGEM_CAL)
              + especial(ESP_FAIR, "Imperial Exchange - special edition: Fairweather", "especial.fairweather", IMAGEM_FAIR))
    for s in SETORES:
        c = CHAVE_SETOR[s]
        jornal += (artigo(ART_EUF[s], f"Imperial Exchange - article: {c} boom", f"artigo.euforia.{c}", IMAGEM_EUF[s])
                   + artigo(ART_PAN[s], f"Imperial Exchange - article: {c} panic", f"artigo.panico.{c}", IMAGEM_PAN[s])
                   + especial(ESP_PAN[s], f"Imperial Exchange - special edition: {c} panic", f"especial.panico.{c}")
                   + artigo(ART_BOATO[s], f"Imperial Exchange - article: era 1 rumour ({c})", None, IMAGEM_EUF[s],
                            textos=(TXT_BOATO[(s, "manchete")], TXT_BOATO[(s, "texto")])))
    jornal += "".join(texto_asset(g, f"Imperial Exchange - text era 1 rumour {s} {p}") for (s, p), g in TXT_BOATO.items())
    for s in SETORES:
        c = CHAVE_SETOR[s]
        jornal += artigo(ART_DISP[s], f"Imperial Exchange - article: contested {c}", None, IMAGEM_EUF[s],
                         textos=(TXD[f"disputa.artigo.{c}.manchete"], TXD[f"disputa.artigo.{c}.texto"]))
    jornal += "".join(texto_asset(g, f"Imperial Exchange - text {k}") for k, g in TXD.items() if k.startswith("disputa.artigo"))
    menus = [MENU_FAZENDEIROS] if n["rapido"] else [MENU_ARTESAOS]
    menu_ops = "".join(
        f'\n  <ModOp Type="add" GUID="{m}" Path="/Values/ConstructionCategory/BuildingList">'
        f"\n    <Item><Building>{BOLSA1}</Building></Item>\n  </ModOp>" for m in menus
    )
    rastreador = "".join(
        f"\n    <Item><UnlockAsset>{f}</UnlockAsset><Article>{a}</Article></Item>"
        for f, a in [(F_CAL, ART_CAL)] + [(EUF[s], ART_EUF[s]) for s in SETORES] + [(PAN[s], ART_PAN[s]) for s in SETORES]
        + [(BOATO[s], ART_BOATO[s]) for s in SETORES] + [(DISP[s], ART_DISP[s]) for s in SETORES]
    )
    contadores = "".join(contador(g, f"Imperial Exchange - {nome}") for g, nome in (
        (C_MIN, "minutes left in the market phase"), (C_FASE, "market phase and sector (1-9)"),
        (C_INICIO, "market cycle started"), (C_RIVAIS, "rivals in the game (contest)")))
    return f"""<ModOps>
  <!-- Imperial Exchange (Bolsa do Império) {VERSAO}{' RAPIDO (teste)' if n['rapido'] else ''}: gerado por mod/tools/gera_mod.py. Não editar à mão. -->
  <ModOp Type="addNextSibling" GUID="{MOEDAS}">{contadores}
  </ModOp>
  <ModOp Type="addNextSibling" GUID="{FEIRA_MUNDIAL_FINAL}">{predios(n)}
  </ModOp>
  <ModOp Type="addNextSibling" GUID="{CATEGORIA_FEIRA}">{ofertas}{marcas}{textos}{jornal}{mapas(n)}{buffs(n)}{rv.get('assets', '')}
  </ModOp>
  <ModOp Type="addNextSibling" GUID="{GATILHO_VANILLA}">{ciclo(n, rv)}{boatos(n)}{previsao(n)}{fases_gatilhos(n)}{fechamento(n)}{disputa(n)}{rv.get('gatilhos', '')}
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
    extras = {**rv.get("textos", {}), **textos_chegada(), **textos_boatos(), **(TEXTO_TESTE if args.rapido else {}),
              **({g: {"en": f"Test build: era 1 rumour published ({CHAVE_SETOR[s]}).",
                      "pt": f"Versão de teste: boato da Era 1 publicado ({CHAVE_SETOR[s]})."}
                  for s, g in TEXTO_TESTE_BOATO.items()} if args.rapido else {}),
              **textos_disputa(n), TX_BOAS_VINDAS: TEXTOS_AJUDA['ajuda.boas_vindas']}
    grava(os.path.join(raiz, "data/config/export/main/asset/assets.xml"), assets)
    grava(os.path.join(raiz, "data/config/gui/texts_english.xml"), xml_textos_add(textos_por_guid(n, "en", extras)))
    grava(os.path.join(raiz, "data/infotips/export.bin.xml"), infotip(n, rv))
    # artes (arte.py) e modelo da Bourse (D18/D23): copiados como estão. A pasta das artes é refeita
    # para não levar arte que saiu de uso.
    pasta_artes = os.path.join(raiz, os.path.dirname(ART))
    if os.path.isdir(pasta_artes):
        shutil.rmtree(pasta_artes)
    for origem in (os.path.join(ARTE, "dds"), os.path.join(ARTE, "bourse"), os.path.join(ARTE, "andaime")):
        shutil.copytree(os.path.join(origem, "data"), os.path.join(raiz, "data"), dirs_exist_ok=True)
    shutil.copy(os.path.join(AQUI, "..", "publicacao", "CREDITOS.md"), os.path.join(raiz, "CREDITOS.md"))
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
    grava(os.path.join(raiz_pt, "data/config/gui/texts_english.xml"), xml_textos_troca(textos_por_guid(n, "pt", extras)))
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
          f"{len(textos_por_guid(n, 'en', extras))} textos; rivais: {'sim' if rv else 'não'}")


if __name__ == "__main__":
    main()
