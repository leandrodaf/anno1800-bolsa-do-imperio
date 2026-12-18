"""Rivais na Bolsa (v0.2): os rivais de IA aparecem só no texto (D8). Nenhum dinheiro muda (D21).

Comportamento
-------------
A cada entrada na Euforia e a cada entrada no Pânico, o ciclo sorteia UM dos 11 rivais. Se ele
está na partida (e não foi derrotado), sai uma notificação lateral do Boletim dizendo como ele se
saiu. A chance de "se sair bem" vem do nível do rival no jogo: fácil 55%, médio 65%, difícil 85%
(n["rival_acerto"]). Se o sorteado não está na partida, não sai nada (silêncio, sem "anel").

Desenho (só marcas e gatilhos, sem contador próprio)
-------------------------------------------------
1. Presença, uma vez por partida (também em save antigo): PRES_i é automático, com a condição
   ConditionIsParticipantInGame do rival i. Ao disparar, liga a marca P_i e registra DERROTA_i.
   Rival ausente: PRES_i fica pendente para sempre e P_i nunca liga. Não há marca de ausência
   nem condição negada (menos uma coisa para testar e nenhuma corrida entre "fala" e "limpa").
2. Derrota: DERROTA_i (registrado só depois de PRES_i, para valer a ordem num save antigo com o
   rival já derrotado) lê o contador do jogo ParticipantDefeated com Context = perfil do rival e
   trava P_i. A sonda C viu a condição de presença seguir verdadeira depois da derrota.
3. Pedido, na virada: as ações devolvidas em "virada_euforia" travam todas as marcas de pedido
   da Euforia (RE_*) e depois sorteiam uma para ligar; "virada_panico" faz o mesmo com RP_*.
   Uma marca de pedido por rival e por fase: não depende da ordem entre as ações de virada e a
   marca de fase F_EUF/F_PAN do ciclo.
4. Fala: FALA_E_i (cond_marcas(RE_i, P_i), permanente) trava RE_i e sorteia, com a chance do
   nível, a notificação "entrou cedo e lucra" ou "ficou de fora". FALA_P_i faz o mesmo com RP_i:
   "vendeu a tempo" ou "foi pego". É o padrão da marca FECHOU, já testado.
5. Limpeza: o pedido de um rival ausente (ou derrotado) fica ligado só até a próxima virada da
   mesma fase, quando a trava em bloco do item 3 o desliga. Nunca fica ligado para sempre.

Sorteio de 1 em 11: árvore binária equilibrada de a_sorteio (5 contra 6, depois 2 contra 3 ou
3 contra 3...), só 4 níveis de aninhamento em vez de 10. Cada rival sai com 8,9% a 9,2%.

GUIDs (todos por h.G)
---------------------
Assets (G(500)-G(699)):
  P_i        G(500)-G(510)   marca: rival i está na partida
  RE_i       G(520)-G(530)   marca: pedido de fala na Euforia
  RP_i       G(540)-G(550)   marca: pedido de fala no Pânico
  PRES_i     G(560)-G(570)   gatilho automático: presença
  FALA_E_i   G(580)-G(590)   gatilho permanente: fala na Euforia
  FALA_P_i   G(600)-G(610)   gatilho permanente: fala no Pânico
  DERROTA_i  G(620)-G(630)   gatilho (registrado por PRES_i): derrota
Textos (G(700)-G(799)), um por rival e frase:
  euforia_bem G(700)-G(710), euforia_mal G(720)-G(730), panico_bem G(740)-G(750), panico_mal G(760)-G(770)
Ordem dos rivais (i = 0..10): Jorgensen, Qing, Wibblesock, Smith, O'Mara, Gasparov, von Malching,
Mercier, Graves, Silva, Hunt.

Total: 33 marcas, 44 gatilhos, 44 textos (com os 44 assets de texto, 121 assets).

Contagem para a oferta disputada (v1.2, D39)
--------------------------------------------
CONTA_i (G(3070)-G(3080), automático) espera a marca P_i e soma 1 em h.C_RIVAIS; registra DESCONTA_i
(G(3085)-G(3095)), que tira 1 quando o rival é derrotado. São gatilhos novos, separados de PRES_i: num
save da v1.1, PRES_i já disparou, mas P_i continua ligada e CONTA_i dispara no primeiro carregamento.
Rival já derrotado num save antigo: P_i está travada e ele nunca entra na conta. "presenca" devolve
(P_i, perfil) para o tooltip da Era 4 listar os rivais na disputa.
"""

# chave, ParticipantID (enum do jogo), perfil (GUID do asset Profile), nível do modelo de IA
RIVAIS = [
    ("jorgensen", "Second_ai_01_Jorgensen", 47, "facil"),
    ("qing", "Second_ai_02_Qing", 79, "facil"),
    ("wibblesock", "Second_ai_03_Wibblesock", 80, "facil"),
    ("smith", "Second_ai_04_Smith", 81, "medio"),
    ("omara", "Second_ai_05_OMara", 82, "medio"),
    ("gasparov", "Second_ai_06_Gasparov", 83, "medio"),
    ("malching", "Second_ai_07_von_Malching", 11, "medio"),
    ("mercier", "Second_ai_11_Mercier", 220, "medio"),
    ("graves", "Second_ai_08_Gravez", 48, "dificil"),      # o enum do jogo é com z
    ("silva", "Second_ai_09_Silva", 84, "dificil"),
    ("hunt", "Second_ai_10_Hunt", 85, "dificil"),
]
NR = len(RIVAIS)
ACERTO_PADRAO = {"facil": 55, "medio": 65, "dificil": 85}

# blocos de GUID (número passado a h.G): início de cada bloco de 11
B_P, B_RE, B_RP = 500, 520, 540
B_PRES, B_FALA_E, B_FALA_P, B_DERROTA = 560, 580, 600, 620
B_CONTA, B_DESCONTA = 3070, 3085
FRASES = ("euforia_bem", "euforia_mal", "panico_bem", "panico_mal")
B_TXT = {"euforia_bem": 700, "euforia_mal": 720, "panico_bem": 740, "panico_mal": 760}

# Frases-modelo. {nome} vira [AssetData(<perfil>) Text], que o jogo troca pelo nome traduzido.
# Sem pronome nem adjetivo com gênero: há rivais homens e mulheres.
MODELOS = {
    "euforia_bem": {
        "en": "{nome} bought the right shares before the Boom broke and is now counting the profits. "
              "Mr. Whitcombe calls it foresight; the rest of the exchange calls it luck.",
        "pt": "{nome} comprou os títulos certos antes da Euforia e agora conta os lucros. "
              "O Sr. Whitcombe chama isso de visão; o resto da bolsa, de sorte.",
    },
    "euforia_mal": {
        "en": "A Boom on the exchange, and {nome} stayed out of it entirely. "
              "Mr. Whitcombe reports a great deal of sighing in that quarter.",
        "pt": "Euforia na bolsa, e {nome} ficou de fora. "
              "O Sr. Whitcombe relata muitos suspiros naquele escritório.",
    },
    "panico_bem": {
        "en": "{nome} sold every share in the doomed sector on the eve of the Panic. "
              "Mr. Whitcombe would very much like to know the source.",
        "pt": "{nome} vendeu todos os títulos do setor na véspera do Pânico. "
              "O Sr. Whitcombe gostaria muito de saber quem deu a dica.",
    },
    "panico_mal": {
        "en": "The Panic caught {nome} with a drawer full of the wrong shares. "
              "Mr. Whitcombe, discreet as ever, says nothing; the rest of the exchange says plenty.",
        "pt": "O Pânico apanhou {nome} com a gaveta cheia de títulos. "
              "O Sr. Whitcombe, discreto como sempre, não comenta; o resto da bolsa comenta por ele.",
    },
}


def cond_presente(participante):
    """ConditionIsParticipantInGame, sem negar (levantamento: rivais_acoes.md, item 1)."""
    return ("<TriggerCondition><Template>ConditionIsParticipantInGame</Template><Values><Condition />"
            f"<ConditionIsParticipantInGame><InGameParticipant>{participante}</InGameParticipant>"
            "</ConditionIsParticipantInGame><ConditionPropsNegatable /></Values></TriggerCondition>")


def uniforme(h, ramos):
    """Uma das listas de ações em `ramos`, com chance quase igual, por árvore binária equilibrada.
    Com 11 ramos: 4 níveis de ActionExecuteActionByChance aninhados."""
    if len(ramos) == 1:
        return ramos[0]
    k = len(ramos) // 2
    esquerda, direita = ramos[:k], ramos[k:]
    return [h.a_sorteio(round(100 * k / len(ramos)), uniforme(h, esquerda), uniforme(h, direita))]


def gera(h, n):
    acerto = dict(ACERTO_PADRAO, **(n.get("rival_acerto") or {}))
    G = h.G
    P = [G(B_P + i) for i in range(NR)]
    RE = [G(B_RE + i) for i in range(NR)]
    RP = [G(B_RP + i) for i in range(NR)]
    T_PRES = [G(B_PRES + i) for i in range(NR)]
    T_FALA_E = [G(B_FALA_E + i) for i in range(NR)]
    T_FALA_P = [G(B_FALA_P + i) for i in range(NR)]
    T_DERROTA = [G(B_DERROTA + i) for i in range(NR)]
    T_CONTA = [G(B_CONTA + i) for i in range(NR)]
    T_DESCONTA = [G(B_DESCONTA + i) for i in range(NR)]
    TXT = {f: [G(B_TXT[f] + i) for i in range(NR)] for f in FRASES}

    textos, assets, gatilhos = {}, "", ""
    for i, (k, pid, perfil, nivel) in enumerate(RIVAIS):
        nome = f"[AssetData({perfil}) Text]"
        for f in FRASES:
            g = TXT[f][i]
            textos[g] = {idioma: MODELOS[f][idioma].format(nome=nome) for idioma in ("en", "pt")}
            assets += h.texto_asset(g, f"Imperial Exchange - text rival.{k}.{f}")
        assets += (h.marca(P[i], f"Imperial Exchange - rival {k} in game")
                   + h.marca(RE[i], f"Imperial Exchange - rival {k} speaks in the Boom")
                   + h.marca(RP[i], f"Imperial Exchange - rival {k} speaks in the Panic"))

        chance = acerto[nivel]
        gatilhos += (
            h.gatilho(T_PRES[i], f"Imperial Exchange - rival {k} in game", cond_presente(pid),
                      h.acoes(h.a_destrava(P[i]), h.a_registra(T_DERROTA[i])))
            + h.gatilho(T_DERROTA[i], f"Imperial Exchange - rival {k} defeated",
                        h.cond_contador(perfil, "AtLeast", 1, "ParticipantDefeated"),
                        h.acoes(h.a_trava(P[i])), auto=False)
            + h.gatilho(T_FALA_E[i], f"Imperial Exchange - rival {k} in the Boom", h.cond_marcas(RE[i], P[i]),
                        h.acoes(h.a_trava(RE[i]), h.a_sorteio(chance, [h.a_aviso(TXT["euforia_bem"][i])],
                                                                [h.a_aviso(TXT["euforia_mal"][i])])),
                        repete=True)
            + h.gatilho(T_FALA_P[i], f"Imperial Exchange - rival {k} in the Panic", h.cond_marcas(RP[i], P[i]),
                        h.acoes(h.a_trava(RP[i]), h.a_sorteio(chance, [h.a_aviso(TXT["panico_bem"][i])],
                                                                [h.a_aviso(TXT["panico_mal"][i])])),
                        repete=True)
            + h.gatilho(T_CONTA[i], f"Imperial Exchange - rival {k} counts for the contest", h.cond_marcas(P[i]),
                        h.acoes(h.a_soma(h.C_RIVAIS, 1), h.a_registra(T_DESCONTA[i])))
            + h.gatilho(T_DESCONTA[i], f"Imperial Exchange - rival {k} leaves the contest (defeated)",
                        h.cond_contador(perfil, "AtLeast", 1, "ParticipantDefeated"),
                        h.acoes(h.a_soma(h.C_RIVAIS, -1)), auto=False)
        )

    # trava em bloco antes do sorteio: o pedido de um rival ausente não sobrevive à virada seguinte
    virada_euforia = [h.a_trava(*RE)] + uniforme(h, [[h.a_destrava(g)] for g in RE])
    virada_panico = [h.a_trava(*RP)] + uniforme(h, [[h.a_destrava(g)] for g in RP])
    return {
        "assets": assets,
        "gatilhos": gatilhos,
        "textos": textos,
        "virada_euforia": virada_euforia,
        "virada_panico": virada_panico,
        "presenca": [(P[i], perfil) for i, (_, _, perfil, _) in enumerate(RIVAIS)],
    }
