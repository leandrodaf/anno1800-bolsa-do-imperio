#!/usr/bin/env python3
"""Gera os mods de teste "Sonda B" (ciclo) e "Sonda C" (jornal e tooltip).

Uso: python3 sondas/tools/gera_sondas_bc.py
Saída: sondas/[Teste] Bolsa - Sonda B/ e sondas/[Teste] Bolsa - Sonda C/

A sonda C lê as marcas e os contadores da sonda B: as duas precisam estar ativas juntas.
É código de teste descartável (decisão D26). GUIDs na faixa de testes pessoais
2.001.000.000 a 2.001.009.999: nunca publicar um mod com estes números.

Tempos comprimidos: um "minuto" do ciclo vale um tique de 10 segundos.
"""
import json
import os
import xml.dom.minidom

import gera_sonda_a as A

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ_B = os.path.normpath(os.path.join(AQUI, "..", "[Teste] Bolsa - Sonda B"))
RAIZ_C = os.path.normpath(os.path.join(AQUI, "..", "[Teste] Bolsa - Sonda C"))

MOEDAS = A.MOEDAS
GATILHO_VANILLA = A.GATILHO_VANILLA

# ---------------------------------------------------------------- GUIDs da sonda B
BB = 2001001000
CMIN, CBIG, CTICKS, CTROCAS = BB + 1, BB + 2, BB + 3, BB + 4   # contadores (produtos globais ocultos)
F = {1: BB + 11, 2: BB + 12, 3: BB + 13}                       # marcas de fase: só uma ligada por vez
OK50, OK110, OK1M, T480 = BB + 21, BB + 22, BB + 23, BB + 24   # marcas de diagnóstico
GINIT, GTICK = BB + 40, BB + 41
GF = {1: BB + 42, 2: BB + 43, 3: BB + 44}
GBIG1, GBIG2, GBIG3 = BB + 45, BB + 46, BB + 47
GK1, GK2, GK3 = BB + 48, BB + 49, BB + 50
GT480 = BB + 51
# Ciclo 2 (versão 0.2.0): igual ao primeiro, mas o gatilho de fim de fase só é armado 12 s depois da troca
CMIN2, CTROCAS2 = BB + 6, BB + 7
F2 = {1: BB + 14, 2: BB + 15, 3: BB + 16}
GINIT2, GTICK2 = BB + 60, BB + 67
ARM2 = {1: BB + 61, 2: BB + 62, 3: BB + 63}
GF2 = {1: BB + 64, 2: BB + 65, 3: BB + 66}

# ---------------------------------------------------------------- GUIDs da sonda C
BC = 2001002000
D1 = BC + 1                                   # prédio que serve de painel
CATC, EC1 = BC + 10, BC + 11
MAPA, TXC, TXM, TXL = BC + 20, BC + 21, BC + 22, BC + 23       # mapa número -> texto
ART1, ART2, ART3 = BC + 30, BC + 31, BC + 32
GN1, GN2, GN3 = BC + 40, BC + 41, BC + 42
# versão 0.3.0: caminhos que não interrompem o jogador
ART4, ART5 = BC + 33, BC + 34
GN4, GN5, GN6 = BC + 43, BC + 44, BC + 45
# versão 0.4.0: artigos do jornal normal (o que o jogo publica sozinho, sem abrir a tela)
ART6, ART7, ART8 = BC + 35, BC + 36, BC + 37
GN7, GN8 = BC + 46, BC + 47
# versão 0.5.0: artigos empurrados pelos rastreadores de notícia do jogo
ARTF = {1: BC + 51, 2: BC + 52, 3: BC + 53}    # um artigo por fase do ciclo 2
ARTB = BC + 54                                 # artigo de prédio construído
RASTREADOR_MARCA, RASTREADOR_OBRA = 140093, 140099   # UnlockNewsTracker e ObjectBuildNewsTracker do jogo
JORNAL_CONFIG = 140066                         # asset NewspaperBalancing do jogo
TC = lambda n: BC + 100 + n

# participantes: o jogador e os quatro primeiros rivais de IA do jogo base
RIVAIS = [24, 25, 27]   # Qing, Wibblesock e O'Mara, os três da partida de teste


# ---------------------------------------------------------------- peças de XML
def produto(guid, nome):
    return f"""
    <Asset>
      <Template>Product</Template>
      <Values>
        <Standard>
          <GUID>{guid}</GUID>
          <Name>{nome}</Name>
        </Standard>
        <Locked><DefaultLockedState>0</DefaultLockedState></Locked>
        <Product>
          <StorageLevel>Meta</StorageLevel>
          <CanBeNegative>0</CanBeNegative>
          <HideInUI>1</HideInUI>
        </Product>
      </Values>
    </Asset>"""


def marca(guid, nome):
    return f"""
    <Asset>
      <Template>UnlockableAsset</Template>
      <Values>
        <Standard>
          <GUID>{guid}</GUID>
          <Name>{nome}</Name>
        </Standard>
        <Locked />
      </Values>
    </Asset>"""


def cond_estoque(produto_guid, op, valor):
    return (
        "<TriggerCondition><Template>ConditionPlayerCounter</Template><Values><Condition />"
        f"<ConditionPlayerCounter><PlayerCounter>GoodsInStock</PlayerCounter><Context>{produto_guid}</Context>"
        f"<ComparisonOp>{op}</ComparisonOp><CounterAmount>{valor}</CounterAmount></ConditionPlayerCounter>"
        "</Values></TriggerCondition>"
    )


COND_SEMPRE = (
    "<TriggerCondition><IsBaseAutoCreateAsset>1</IsBaseAutoCreateAsset><Values><Condition />"
    "<ConditionAlwaysTrue /></Values></TriggerCondition>"
)


def acao(molde, corpo):
    """Uma ação solta; serve tanto em TriggerActions quanto dentro de um sorteio."""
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


def lista(*acoes_):
    return "<Actions>" + "".join(f"<Item><Action>{a}</Action></Item>" for a in acoes_) + "</Actions>"


def a_sorteio(chance, se_sim, se_nao):
    """Sorteio com chance fixa (padrão conferido em mod do Serp)."""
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


def acoes(*acoes_):
    return "<TriggerActions>" + "".join(f"<Item><TriggerAction>{a}</TriggerAction></Item>" for a in acoes_) + "</TriggerActions>"


def gatilho(guid, nome, condicao, acoes_xml, auto=True, repete=False):
    """repete = True: o gatilho volta a valer logo depois de disparar (tique)."""
    reset = (
        f"<ResetTrigger><Template>AutoCreateTrigger</Template><Values><Trigger>{COND_SEMPRE}</Trigger></Values></ResetTrigger>"
        if repete else ""
    )
    return f"""
    <Asset>
      <Template>Trigger</Template>
      <Values>
        <Standard>
          <GUID>{guid}</GUID>
          <Name>{nome}</Name>
        </Standard>
        <Trigger>{condicao}{acoes_xml}{reset}</Trigger>
        <TriggerSetup>
          <AutoRegisterTrigger>{1 if auto else 0}</AutoRegisterTrigger>
          <UsedBySecondParties>0</UsedBySecondParties>
        </TriggerSetup>
      </Values>
    </Asset>"""


# ---------------------------------------------------------------- sonda B
def monta_b():
    produtos = (
        produto(CMIN, "Sonda B - tiques que faltam para a fase acabar")
        + produto(CBIG, "Sonda B - contador grande (teto)")
        + produto(CTICKS, "Sonda B - tiques desde o inicio")
        + produto(CTROCAS, "Sonda B - trocas de fase")
        + produto(CMIN2, "Sonda B - ciclo 2: tiques que faltam")
        + produto(CTROCAS2, "Sonda B - ciclo 2: trocas de fase")
    )
    marcas = "".join(marca(F[i], f"Sonda B - fase {i}") for i in (1, 2, 3))
    marcas += "".join(marca(F2[i], f"Sonda B - ciclo 2: fase {i}") for i in (1, 2, 3))
    marcas += (
        marca(OK50, "Sonda B - gatilho viu contador >= 50.000")
        + marca(OK110, "Sonda B - gatilho viu contador >= 110.000")
        + marca(OK1M, "Sonda B - gatilho viu contador >= 1.000.000")
        + marca(T480, "Sonda B - temporizador de 8 minutos disparou")
    )

    def troca(i):
        """Fim da fase i: sorteia a duração e a próxima fase, e arma o gatilho da fase sorteada."""
        a, b = [j for j in (1, 2, 3) if j != i]
        return gatilho(
            GF[i], f"Sonda B - fim da fase {i}",
            cond_estoque(CMIN, "AtMost", 0),
            acoes(
                # a duração entra primeiro, para o gatilho da fase seguinte não disparar na mesma hora
                a_sorteio(50, [a_soma(CMIN, 3)], [a_soma(CMIN, 6)]),
                a_soma(CTROCAS, 1),
                a_trava(F[i]),
                a_sorteio(50, [a_destrava(F[a]), a_registra(GF[a])], [a_destrava(F[b]), a_registra(GF[b])]),
            ),
            auto=False,
        )

    def troca2(i):
        """Ciclo 2: a fase sorteada só arma o seu gatilho de fim 12 s depois, quando o contador já foi somado."""
        a, b = [j for j in (1, 2, 3) if j != i]
        return (
            gatilho(ARM2[i], f"Sonda B - ciclo 2: arma o fim da fase {i}", A.cond_tempo(12), acoes(a_registra(GF2[i])), auto=False)
            + gatilho(
                GF2[i], f"Sonda B - ciclo 2: fim da fase {i}",
                cond_estoque(CMIN2, "AtMost", 0),
                acoes(
                    a_sorteio(50, [a_soma(CMIN2, 3)], [a_soma(CMIN2, 6)]),
                    a_soma(CTROCAS2, 1),
                    a_trava(F2[i]),
                    a_sorteio(50, [a_destrava(F2[a]), a_registra(ARM2[a])], [a_destrava(F2[b]), a_registra(ARM2[b])]),
                ),
                auto=False,
            )
        )

    ciclo2 = (
        gatilho(GINIT2, "Sonda B - ciclo 2: inicio", A.cond_tempo(20),
                acoes(a_soma(CMIN2, 3), a_destrava(F2[1]), a_registra(ARM2[1])))
        + gatilho(GTICK2, "Sonda B - ciclo 2: tique de 10 s", A.cond_tempo(10), acoes(a_soma(CMIN2, -1)), repete=True)
        + troca2(1) + troca2(2) + troca2(3)
    )

    gatilhos = ciclo2 + (
        gatilho(GINIT, "Sonda B - inicio: fase 1 por 3 tiques", A.cond_tempo(20),
                acoes(a_soma(CMIN, 3), a_destrava(F[1]), a_registra(GF[1])))
        + gatilho(GTICK, "Sonda B - tique de 10 s", A.cond_tempo(10),
                  acoes(a_soma(CTICKS, 1), a_soma(CMIN, -1)), repete=True)
        + troca(1) + troca(2) + troca(3)
        # T7: o contador passa de 100.000?
        + gatilho(GBIG1, "Sonda B - 30 s: contador grande +60.000", A.cond_tempo(30), acoes(a_soma(CBIG, 60000)))
        + gatilho(GBIG2, "Sonda B - 60 s: contador grande +60.000", A.cond_tempo(60), acoes(a_soma(CBIG, 60000)))
        + gatilho(GBIG3, "Sonda B - 90 s: contador grande +900.000", A.cond_tempo(90), acoes(a_soma(CBIG, 900000)))
        + gatilho(GK1, "Sonda B - contador >= 50.000: +3.000", cond_estoque(CBIG, "AtLeast", 50000),
                  acoes(a_destrava(OK50), a_soma(MOEDAS, 3000)))
        + gatilho(GK2, "Sonda B - contador >= 110.000: +5.000", cond_estoque(CBIG, "AtLeast", 110000),
                  acoes(a_destrava(OK110), a_soma(MOEDAS, 5000)))
        + gatilho(GK3, "Sonda B - contador >= 1.000.000: +2.000", cond_estoque(CBIG, "AtLeast", 1000000),
                  acoes(a_destrava(OK1M), a_soma(MOEDAS, 2000)))
        # T3: um temporizador longo continua de onde parou depois de salvar e carregar?
        + gatilho(GT480, "Sonda B - temporizador de 8 minutos", A.cond_tempo(480), acoes(a_destrava(T480), a_soma(MOEDAS, 2900)))
    )
    return f"""<ModOps>
  <!-- Sonda B: gerado por sondas/tools/gera_sondas_bc.py. Não editar à mão. -->
  <ModOp Type="addNextSibling" GUID="{MOEDAS}">{produtos}
  </ModOp>
  <ModOp Type="addNextSibling" GUID="{A.CATEGORIA_FEIRA}">{marcas}
  </ModOp>
  <ModOp Type="addNextSibling" GUID="{GATILHO_VANILLA}">{gatilhos}
  </ModOp>
</ModOps>
"""


# ---------------------------------------------------------------- sonda C
def leitura():
    """Texto dinâmico com tudo o que a sonda B guarda."""
    est = lambda g: f"[Economy MetaStorage StorageAmount({g})]"
    lig = lambda g: f"[Unlock IsUnlocked({g})]"
    return (
        f"tiques {est(CTICKS)} | falta {est(CMIN)} | trocas {est(CTROCAS)} | "
        f"F1 {lig(F[1])} F2 {lig(F[2])} F3 {lig(F[3])} | grande {est(CBIG)} | "
        f"50k {lig(OK50)} 110k {lig(OK110)} 1M {lig(OK1M)} | t480 {lig(T480)}"
    )


def monta_c():
    A.TEXTOS.clear()
    est = lambda g: f"[Economy MetaStorage StorageAmount({g})]"
    # textos próprios, com leitura dinâmica em cada lugar onde o painel mostra texto
    A.TX.update({
        1: A.texto(TC(1), "Descricao da categoria: falta " + est(CMIN)),
        2: A.texto(TC(2), "Retorno | falta " + est(CMIN)),
        3: A.texto(TC(3), "Descricao da oferta: tiques " + est(CTICKS)),
        4: A.texto(TC(4), "Escolha | tiques " + est(CTICKS)),
        5: A.texto(TC(5), "Em andamento | tiques " + est(CTICKS)),
        6: A.texto(TC(6), "Fechou | tiques " + est(CTICKS)),
        11: A.texto(TC(11), "Abrir | " + leitura()),
        12: A.texto(TC(12), "Fluff | " + leitura()),
    })
    predio = A.predio(D1, "Sonda C D1 - painel", 4, "MonumentEvent", eventos=True, categorias=[CATC])
    A.texto(D1, "Sonda C | falta " + est(CMIN))          # o nome do prédio também é texto do jogo
    eventos = A.categoria(CATC, "Sonda C - categoria", [EC1])
    A.texto(CATC, "Sonda C: categoria | falta " + est(CMIN))
    completo = (
        "<MonumentEventTypeSwitch>227868</MonumentEventTypeSwitch>"
        "<MonumentVariations><Item><VariationIndex>1</VariationIndex></Item></MonumentVariations>"
    )
    eventos += A.evento(EC1, "Sonda C - oferta", (TC(7), "C"), 1000, 60, 60, None, None,
                        A.PREMIOS_FEIRA, extra=completo)
    A.texto(EC1, "Sonda C: oferta | tiques " + est(CTICKS))

    # mapa número -> texto (faixa de duração no tooltip)
    mapa = f"""
    <Asset>
      <Template>ValueAssetMap</Template>
      <Values>
        <Standard>
          <GUID>{MAPA}</GUID>
          <Name>Sonda C - mapa de faixa de duracao</Name>
        </Standard>
        <ValueAssetMap>
          <ValueAssetMap>
            <Item><ValidFrom>-1000000</ValidFrom><Asset>{TXC}</Asset></Item>
            <Item><ValidFrom>2</ValidFrom><Asset>{TXM}</Asset></Item>
            <Item><ValidFrom>4</ValidFrom><Asset>{TXL}</Asset></Item>
          </ValueAssetMap>
        </ValueAssetMap>
      </Values>
    </Asset>"""
    for g, nome, s in ((TXC, "curta", "curta (0 ou 1)"), (TXM, "media", "media (2 ou 3)"), (TXL, "longa", "longa (4 ou mais)")):
        A.texto(g, s)
        mapa += f"""
    <Asset>
      <Template>Text</Template>
      <Values>
        <Standard>
          <GUID>{g}</GUID>
          <Name>Sonda C - faixa {nome}</Name>
        </Standard>
        <Text />
      </Values>
    </Asset>"""

    def artigo(guid, nome, manchete, linha):
        return f"""
    <Asset>
      <Template>NewspaperSpecialEditionArticle</Template>
      <Values>
        <Standard>
          <GUID>{guid}</GUID>
          <Name>{nome}</Name>
        </Standard>
        <NewspaperSpecialEditionArticle>
          <SpecialEditionHeadline>{manchete}</SpecialEditionHeadline>
          <SpecialEditionSubline>{linha}</SpecialEditionSubline>
          <SpecialEditionImage>140723</SpecialEditionImage>
        </NewspaperSpecialEditionArticle>
      </Values>
    </Asset>"""

    artigos = (
        artigo(ART1, "Sonda C - edicao silenciosa",
               A.texto(TC(20), "SONDA C: EDICAO SILENCIOSA"), A.texto(TC(21), "Saiu sem abrir a tela? " + leitura()))
        + artigo(ART2, "Sonda C - edicao de controle",
                 A.texto(TC(22), "SONDA C: EDICAO DE CONTROLE"), A.texto(TC(23), "Esta abre a tela. " + leitura()))
        + artigo(ART3, "Sonda C - edicao sem nenhuma opcao",
                 A.texto(TC(24), "SONDA C: EDICAO SEM OPCOES"), A.texto(TC(25), "Sem OpenNewspaperUI e sem tipo. " + leitura()))
        + artigo(ART4, "Sonda C - artigo sem opcoes, espera a edicao normal",
                 A.texto(TC(26), "SONDA C: ARTIGO NA EDICAO NORMAL"), A.texto(TC(27), "Forcado sem opcoes aos 50 s. " + leitura()))
        + artigo(ART5, "Sonda C - artigo posto na fila",
                 A.texto(TC(28), "SONDA C: ARTIGO DA FILA"), A.texto(TC(29), "Posto na fila aos 400 s. " + leitura()))
    )

    def artigo_normal(guid, nome, manchete, linha, condicao=None, prioridade="<StartValue>900</StartValue>"):
        """Artigo do jornal normal. Sem condição: vale assim que o gatilho dele é registrado."""
        if condicao is None:
            cond = ("<TriggerCondition><IsBaseAutoCreateAsset>1</IsBaseAutoCreateAsset><Values><Condition />"
                    "<ConditionAlwaysTrue /></Values></TriggerCondition>")
            setup = "<TriggerSetup />"
        else:
            cond = ("<TriggerCondition><Template>ConditionUnlocked</Template><Values><Condition /><ConditionUnlocked>"
                    f"<UnlockNeeded>{condicao}</UnlockNeeded></ConditionUnlocked><ConditionPropsNegatable /></Values>"
                    "</TriggerCondition>")
            setup = "<TriggerSetup><AutoRegisterTrigger>1</AutoRegisterTrigger></TriggerSetup>"
        return f"""
    <Asset>
      <Template>NewspaperArticle</Template>
      <Values>
        <Standard>
          <GUID>{guid}</GUID>
          <Name>{nome}</Name>
        </Standard>
        <NewspaperArticle>
          <Headline>{manchete}</Headline>
          <Subline>{linha}</Subline>
          <Image>142710</Image>
          <Category>Progress</Category>
          <NewsPriority>{prioridade}</NewsPriority>
          <ArticleEffect>HappinessGlobal</ArticleEffect>
          <EffectValue>0</EffectValue>
        </NewspaperArticle>
        <Locked />
        <Trigger>{cond}<ResetTrigger><IsBaseAutoCreateAsset>1</IsBaseAutoCreateAsset><Values><EmptyAutoCreateValue /></Values></ResetTrigger></Trigger>
        {setup}
      </Values>
    </Asset>"""

    artigos += (
        artigo_normal(ART6, "Sonda C - artigo normal registrado por gatilho",
                      A.texto(TC(32), "SONDA C: ARTIGO REGISTRADO"), A.texto(TC(33), "Registrado por gatilho. " + leitura()))
        + artigo_normal(ART7, "Sonda C - artigo normal posto na fila",
                        A.texto(TC(34), "SONDA C: ARTIGO NORMAL NA FILA"), A.texto(TC(35), "Posto na fila. " + leitura()))
        + artigo_normal(ART8, "Sonda C - artigo normal que vale com a marca da fase 2 do ciclo 2",
                        A.texto(TC(36), "SONDA C: ARTIGO DA FASE 2"), A.texto(TC(37), "Vale com a marca da fase 2. " + leitura()),
                        condicao=F2[2])
    )

    # prioridade completa: o molde do jogo limita a 200 quem só declara o valor inicial
    alta = ("<StartValue>600</StartValue><LossOnPublish>0</LossOnPublish><RecoveryByInterval>0</RecoveryByInterval>"
            "<GainByNotPublished>0</GainByNotPublished><Minimum>0</Minimum><Maximum>700</Maximum>")
    for i in (1, 2, 3):
        artigos += artigo_normal(ARTF[i], f"Sonda C - artigo da fase {i} do ciclo 2 (rastreador de marca)",
                                 A.texto(TC(40 + i), f"SONDA C: CICLO 2 NA FASE {i}"),
                                 A.texto(TC(44 + i), f"Texto fixo. O rastreador de marca publicou a entrada na fase {i}."),
                                 prioridade=alta)
    artigos += artigo_normal(ARTB, "Sonda C - artigo de predio construido (rastreador de obra)",
                             A.texto(TC(48), "SONDA C: PREDIO S4 CONSTRUIDO"),
                             A.texto(TC(49), "Texto fixo. O rastreador de obra publicou a construcao."), prioridade=alta)
    rastreadores = (
        f'''
  <ModOp Type="add" GUID="{RASTREADOR_MARCA}" Path="/Values/UnlockNewsTracker/UnlockNews">'''
        + "".join(f"\n    <Item><UnlockAsset>{F2[i]}</UnlockAsset><Article>{ARTF[i]}</Article></Item>" for i in (1, 2, 3))
        + f'''
  </ModOp>
  <ModOp Type="add" GUID="{RASTREADOR_OBRA}" Path="/Values/ObjectBuildNewsTracker/ObjectNews">
    <Item><Object>{A.S4}</Object><Article>{ARTB}</Article><TriggerFilter>Always</TriggerFilter></Item>
  </ModOp>'''
    )

    def a_aviso(titulo, texto_guid):
        """Notificação lateral, no formato mais simples que o jogo usa."""
        return acao(
            "ActionNotification",
            "<ActionNotification><Notification><IsBaseAutoCreateAsset>1</IsBaseAutoCreateAsset><Values>"
            f"<SideNotification><IconAsset>114295</IconAsset><NotificationSideTitle>{titulo}</NotificationSideTitle>"
            "<FilterType>Items</FilterType><HasJumpLocation>0</HasJumpLocation></SideNotification>"
            f"<BaseNotification><NotificationText>{texto_guid}</NotificationText></BaseNotification>"
            "<NotificationSubtitle /></Values></Notification></ActionNotification>",
        )

    def a_fila(artigo_guid):
        return acao("ActionQueueNewspaperArticle", f"<ActionQueueNewspaperArticle><Article>{artigo_guid}</Article>"
                    "</ActionQueueNewspaperArticle>")

    def a_jornal(artigo_guid, abre):
        if abre is None:      # nenhuma opção: vale o padrão do jogo
            return acao("ActionForceNewspaper", f"<ActionForceNewspaper><Articles><Item><Article>{artigo_guid}</Article>"
                        "</Item></Articles></ActionForceNewspaper>")
        return acao(
            "ActionForceNewspaper",
            f"<ActionForceNewspaper><Articles><Item><Article>{artigo_guid}</Article></Item></Articles>"
            f"<OpenNewspaperUI>{abre}</OpenNewspaperUI><OpenNewspaperType>SpecialEdition</OpenNewspaperType>"
            "</ActionForceNewspaper>",
        )

    # Versão 0.3.0: GN1 a GN3 já deram resposta (README) e saíram, para não abrir a tela no meio do teste.
    gatilhos = (
        gatilho(GN4, "Sonda C - 40 s: notificacao lateral (+1.100)", A.cond_tempo(40),
                acoes(a_aviso(A.texto(TC(30), "Sonda C: aviso"), A.texto(TC(31), "Aviso lateral | " + leitura())),
                      a_soma(MOEDAS, 1100)))
        + gatilho(GN5, "Sonda C - 50 s: artigo forcado sem opcoes (+1.200)", A.cond_tempo(50),
                  acoes(a_jornal(ART4, None), a_soma(MOEDAS, 1200)))
        + gatilho(GN6, "Sonda C - 400 s: artigo posto na fila (+1.300)", A.cond_tempo(400),
                  acoes(a_soma(MOEDAS, 1300), a_fila(ART5)))
        + gatilho(GN7, "Sonda C - 30 s: registra o artigo normal (+1.400)", A.cond_tempo(30),
                  acoes(a_soma(MOEDAS, 1400), a_registra(ART6)))
        + gatilho(GN8, "Sonda C - 35 s: poe o artigo normal na fila (+1.600)", A.cond_tempo(35),
                  acoes(a_soma(MOEDAS, 1600), a_fila(ART7)))
    )
    # a edição normal do jornal sai a cada 30 a 90 min; no teste, a cada 2 a 2,5 min
    fases_jogo = ["EarlyGame", "EarlyMidGame", "MidGame", "LateMidGame", "LateGame", "EndGame"]
    intervalo = "".join(
        f'''
  <ModOp Type="replace" GUID="{JORNAL_CONFIG}" Path="/Values/NewspaperBalancing/NewspaperIntervalConfig/{f}/{campo}">
    <{campo}>{valor}</{campo}>
  </ModOp>'''
        for f in fases_jogo for campo, valor in (("MinNewspaperInterval", 120000), ("MaxNewspaperInterval", 150000))
    )
    assets = f"""<ModOps>
  <!-- Sonda C: gerado por sondas/tools/gera_sondas_bc.py. Não editar à mão. -->
  <ModOp Type="addNextSibling" GUID="{A.FEIRA_MUNDIAL_FINAL}">{predio}
  </ModOp>
  <ModOp Type="addNextSibling" GUID="{A.CATEGORIA_FEIRA}">{eventos}{mapa}{artigos}
  </ModOp>
  <ModOp Type="addNextSibling" GUID="{GATILHO_VANILLA}">{gatilhos}
  </ModOp>
  <ModOp Type="add" GUID="{A.MENU_FAZENDEIROS}" Path="/Values/ConstructionCategory/BuildingList">
    <Item><Building>{D1}</Building></Item>
  </ModOp>{intervalo}{rastreadores}
</ModOps>
"""
    return assets, dict(A.TEXTOS)


def infotip_c():
    """Bloco próprio no tooltip do menu de construção, só para o prédio D1 (padrão do mod de biogás)."""
    est = lambda g: f"[Economy MetaStorage StorageAmount({g})]"
    sempre = "<VisibilityElement><ElementType><ElementType>2</ElementType></ElementType><OperatorType /></VisibilityElement>"

    def se_marca(guid):
        return ("<VisibilityElement><ElementType><ElementType>1</ElementType></ElementType><CompareOperator />"
                f"<ResultType /><Condition>[Unlock IsUnlocked({guid})]</Condition></VisibilityElement>")

    def linha(rotulo, valor, visivel=sempre):
        return (
            f"<InfoElement><ElementType>4</ElementType>{visivel}"
            f"<Text><Text>{rotulo}</Text><Style /></Text><Value><Text>{valor}</Text><Style /></Value>"
            "<WarningType /><BackgroundType /></InfoElement>"
        )

    linhas = (
        linha("Sonda C: tiques", est(CTICKS))
        + linha("Ciclo 1: falta / trocas", est(CMIN) + " / " + est(CTROCAS))
        + linha("Ciclo 1: FASE 1", "ligada", se_marca(F[1]))
        + linha("Ciclo 1: FASE 2", "ligada", se_marca(F[2]))
        + linha("Ciclo 1: FASE 3", "ligada", se_marca(F[3]))
        + linha("Ciclo 2: falta / trocas", est(CMIN2) + " / " + est(CTROCAS2))
        + linha("Ciclo 2: FASE 1", "ligada", se_marca(F2[1]))
        + linha("Ciclo 2: FASE 2", "ligada", se_marca(F2[2]))
        + linha("Ciclo 2: FASE 3", "ligada", se_marca(F2[3]))
        + linha("Faixa (mapa)", f"[AssetForValue({MAPA}, {est(CMIN2)}) Text]")
        + linha("Contador grande", est(CBIG))
        + linha("Temporizador de 8 min", "disparou", se_marca(T480))
        # T12: dados de outros participantes
        + linha("Eu", "[Participants Current Profile CompanyName]")
        + linha("Eu: pontos", "[Participants Current Highscore HighscorePoints]")
        + "".join(
            linha(f"R{n} nome", f"[Participants ParticipantName({n})]")
            + linha(f"R{n} empresa", f"[Participants Participant({n}) Profile CompanyName]")
            + linha(f"R{n} pontos", f"[Participants Participant({n}) Highscore HighscorePoints]")
            for n in RIVAIS
        )
    )

    def bloco(n):
        return f"""
    <InfoElement>
      <ElementType>8</ElementType>
      <ChildCount>1</ChildCount>
      <VisibilityElement>
        <ElementType><ElementType>1</ElementType></ElementType>
        <CompareOperator />
        <ResultType><ResultType>1</ResultType></ResultType>
        <ExpectedValueInt>{D1}</ExpectedValueInt>
        <Condition>[RefGuid]</Condition>
      </VisibilityElement>
      <InfoElement>
        <ElementType>8</ElementType>
        <ChildCount>1</ChildCount>
        {linha("Bloco de teste", str(n))}{linhas}
      </InfoElement>
    </InfoElement>"""

    # Na versão 0.1.0 três pontos de encaixe casaram (este, o do texto 13659 e o fim do tooltip); fica o do topo.
    base = "//InfoTipData[Guid='25000020']"
    encaixes = [
        ("addPrevSibling", base + "//InfoElement[VisibilityElement/VisibilityElement[Condition='[FactoryAssetData([RefGuid]) HasProduction]']][1]"),
    ]
    ops = "".join(f'\n  <ModOp Type="{tipo}" Path="{caminho}">{bloco(i + 1)}\n  </ModOp>' for i, (tipo, caminho) in enumerate(encaixes))
    return f"""<ModOps>
  <!-- Sonda C: bloco de teste no tooltip do menu de construção, visível só para o prédio {D1}. -->{ops}
</ModOps>
"""


# ---------------------------------------------------------------- gravação
def grava(caminho, conteudo):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)


def grava_mod(raiz, mod_id, nome, assets, textos, depende=(), infotip=None):
    xml.dom.minidom.parseString(assets.encode("utf-8"))   # falha aqui se o XML estiver malformado
    grava(os.path.join(raiz, "data/config/export/main/asset/assets.xml"), assets)
    if textos:
        linhas = "".join(
            f"    <Text>\n      <GUID>{g}</GUID>\n      <Text>{s}</Text>\n    </Text>\n" for g, s in sorted(textos.items())
        )
        t = f'<ModOps>\n  <ModOp Type="add" Path="/TextExport/Texts">\n{linhas}  </ModOp>\n</ModOps>\n'
        xml.dom.minidom.parseString(t.encode("utf-8"))
        grava(os.path.join(raiz, "data/config/gui/texts_english.xml"), t)
    if infotip:
        xml.dom.minidom.parseString(infotip.encode("utf-8"))
        grava(os.path.join(raiz, "data/infotips/export.bin.xml"), infotip)
    modinfo = {
        "Version": "0.5.0",
        "ModID": mod_id,
        "Category": {"English": "Test"},
        "ModName": {"English": nome},
        "Description": {
            "English": "Mod de teste descartável do projeto Imperial Exchange (Bolsa do Império). "
            "Não use numa partida que você queira manter."
        },
        "CreatorName": "leandrodaf",
        "DLCDependencies": [],
        "ModDependencies": list(depende),
        "IncompatibleIds": [],
        "LoadAfterIds": list(depende),
    }
    grava(os.path.join(raiz, "modinfo.json"), json.dumps(modinfo, ensure_ascii=False, indent=2) + "\n")
    print("gerado em", raiz, "|", assets.count("<Asset>"), "assets;", len(textos), "textos")


def main():
    grava_mod(RAIZ_B, "bolsa-imperio-sonda-b", "Bolsa do Império - Sonda B (ciclo)", monta_b(), {})
    assets_c, textos_c = monta_c()
    grava_mod(RAIZ_C, "bolsa-imperio-sonda-c", "Bolsa do Império - Sonda C (jornal e tooltip)", assets_c, textos_c,
              depende=["bolsa-imperio-sonda-b"], infotip=infotip_c())


if __name__ == "__main__":
    main()
