#!/usr/bin/env python3
"""Validador estático do mod Bolsa do Império (Anno 1800).

Uso:
    python3 valida_mod.py <pasta_do_mod> --faixa 2001000000 2001009999 \
        [--jogo /caminho/dos/arquivos/extraidos] [--com <outro_mod> ...] \
        [--cache indice.json] [--refaz-cache]

Só biblioteca padrão. Cada problema vira uma linha "ERRO: ..." ou "AVISO: ...".
Sai com código 1 se houver algum ERRO.
"""

import argparse
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

# --------------------------------------------------------------------------
# Listas fáceis de editar
# --------------------------------------------------------------------------

PASTA_JOGO_PADRAO = "/tmp/claude-1000/s/485469587991/scratchpad/game"
CACHE_PADRAO = "/tmp/claude-1000/s/485469587991/scratchpad/indice_guids.json"
VERSAO_CACHE = 1

# Tags cujo conteúdo numérico (6 a 10 dígitos) é referência a um asset ou texto.
TAGS_REFERENCIA = {
    "Asset", "UnlockAsset", "UnlockNeeded", "Article", "Object", "Event",
    "EventCategory", "Reward", "Resource", "Ingredient", "Product",
    "TriggerAsset", "MonumentEventGUID", "UpgradeTarget", "IconAsset",
    "Context", "GoodsOrPool", "NeededWorkforce", "Building", "ItemLink",
}

# Tags de referência a texto: o GUID precisa ter texto (regra 5).
TAGS_TEXTO = {
    "BuildingCategoryName", "NotificationText", "NotificationSideTitle",
    "Headline", "Subline", "Text", "ArticleText", "ArticleHeadline",
    "MonumentFluff", "MonumentHeadline", "AccessEventText", "DescriptionFluff",
    "SelectionText", "RunningText", "RewardText", "PotentialEventReward",
    "PotentialCategoryReward", "CategoryDescriptionFluff", "ShortSizeName",
    "SpecialEditionHeadline", "SpecialEditionSubline",
}

# Sufixos: tag terminada nestes nomes também conta como referência.
SUFIXOS_REFERENCIA = ("Asset", "GUID")
# Sufixos de texto (só quando o valor é numérico).
SUFIXOS_TEXTO = ("Text", "Name")
# Tags que nunca são referência, mesmo casando com um sufixo.
TAGS_IGNORADAS = {"Name", "IsBaseAutoCreateAsset"}

# Templates de assets novos que o jogador vê: o próprio GUID precisa de texto.
# (Além destes, qualquer asset com <Text> direto em <Values>.)
TEMPLATES_VISIVEIS = {
    "Monument", "MonumentEvent", "MonumentEventCategory",
    "MonumentEventReward", "NewspaperArticle",
}
# Templates que o jogo nunca mostra, mesmo com <Text /> (no jogo base, os RewardPool trazem <Text /> sem texto).
TEMPLATES_INVISIVEIS = {"RewardPool"}
# Templates cujo texto visível vem de outra tag: se ela existir, o texto do
# próprio GUID é dispensado (a tag já é conferida pela regra de textos).
TEXTO_PROPRIO_VEM_DE = {
    "NewspaperArticle": "Headline",
}

LIMITE_CONTADOR = 100000
TAGS_CONTADOR = {"ResourceAmount", "CounterAmount"}
CAMPOS_NEWSPRIORITY = ("StartValue", "LossOnPublish", "RecoveryByInterval",
                       "GainByNotPublished", "Minimum", "Maximum")

TIPOS_NOVOS = {"add", "addnextsibling", "addprevsibling"}
CAMINHO_ASSETS = os.path.join("data", "config", "export", "main", "asset", "assets.xml")
CAMINHO_TEXTOS = os.path.join("data", "config", "gui", "texts_english.xml")
CAMINHO_INFOTIPS = os.path.join("data", "infotips", "export.bin.xml")

RE_NUM_REF = re.compile(r"^\d{6,10}$")
RE_GUID_NO_PATH = re.compile(r"(?:Standard/GUID|\bGUID)\s*=\s*['\"](\d+)['\"]")
RE_GUID_EXPRESSAO = re.compile(r"\((\d{6,10})\)")
RE_GUID_TEXTO_PATH = re.compile(r"Text\[\s*GUID\s*=\s*['\"]?(\d+)['\"]?\s*\]")


# --------------------------------------------------------------------------
# Relatório
# --------------------------------------------------------------------------

class Relatorio:
    def __init__(self):
        self.erros = []
        self.avisos = []

    def erro(self, msg):
        self.erros.append(msg)
        print("ERRO: " + msg)

    def aviso(self, msg):
        self.avisos.append(msg)
        print("AVISO: " + msg)


# --------------------------------------------------------------------------
# Índice do jogo base (com cache)
# --------------------------------------------------------------------------

def _assinatura(caminho):
    st = os.stat(caminho)
    return [st.st_size, int(st.st_mtime)]


def _indexa_assets_jogo(caminho):
    """Lê o assets.xml do jogo em streaming: GUID -> Template."""
    templates = {}
    bases = {}
    for _evento, elem in ET.iterparse(caminho, events=("end",)):
        if elem.tag != "Asset":
            continue
        valores = elem.find("Values")
        if valores is None:
            continue
        guid = valores.findtext("Standard/GUID")
        if guid and guid.strip().lstrip("-").isdigit():
            guid = guid.strip()
            tpl = (elem.findtext("Template") or "").strip()
            templates[guid] = tpl
            if not tpl:
                base = (elem.findtext("BaseAssetGUID") or
                        elem.findtext("ScenarioBaseAssetGUID") or "").strip()
                if base:
                    bases[guid] = base
        elem.clear()
    # Assets herdados (BaseAssetGUID) recebem o Template da base.
    for guid, base in bases.items():
        vistos = set()
        atual = base
        while atual and atual not in vistos:
            vistos.add(atual)
            tpl = templates.get(atual, "")
            if tpl:
                templates[guid] = tpl
                break
            atual = bases.get(atual)
    return templates


def _indexa_textos(caminho):
    """GUID -> True se o texto não for vazio."""
    textos = {}
    for _evento, elem in ET.iterparse(caminho, events=("end",)):
        if elem.tag != "Text":
            continue
        guid = elem.findtext("GUID")
        if guid is None:
            continue  # é o <Text> interno; tratado pelo pai
        texto = elem.findtext("Text") or ""
        textos[guid.strip()] = bool(texto.strip())
        elem.clear()
    return textos


def _indexa_templates(caminho):
    nomes = set()
    for _evento, elem in ET.iterparse(caminho, events=("end",)):
        if elem.tag == "Template":
            nome = elem.findtext("Name")
            if nome:
                nomes.add(nome.strip())
    return nomes


def carrega_indice_jogo(pasta_jogo, caminho_cache, refazer):
    fontes = {
        "assets": os.path.join(pasta_jogo, "assets.xml"),
        "textos": os.path.join(pasta_jogo, "texts_english.xml"),
        "templates": os.path.join(pasta_jogo, "templates.xml"),
    }
    for nome, caminho in fontes.items():
        if not os.path.isfile(caminho):
            if nome == "templates":
                continue
            sys.exit("Arquivo do jogo não encontrado: %s" % caminho)
    assinaturas = {n: _assinatura(c) for n, c in fontes.items() if os.path.isfile(c)}

    if not refazer and os.path.isfile(caminho_cache):
        try:
            with open(caminho_cache, encoding="utf-8") as f:
                cache = json.load(f)
            if (cache.get("versao") == VERSAO_CACHE and
                    cache.get("fontes") == {n: [fontes[n]] + a for n, a in assinaturas.items()}):
                return cache
        except (OSError, ValueError):
            pass

    print("Montando o índice do jogo (só na primeira vez)...", file=sys.stderr)
    cache = {
        "versao": VERSAO_CACHE,
        "fontes": {n: [fontes[n]] + a for n, a in assinaturas.items()},
        "assets": _indexa_assets_jogo(fontes["assets"]),
        "textos": _indexa_textos(fontes["textos"]),
        "templates": sorted(_indexa_templates(fontes["templates"]))
        if os.path.isfile(fontes["templates"]) else [],
    }
    try:
        os.makedirs(os.path.dirname(caminho_cache) or ".", exist_ok=True)
        tmp = caminho_cache + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(cache, f)
        os.replace(tmp, caminho_cache)
    except OSError as e:
        print("Não consegui gravar o cache (%s): %s" % (caminho_cache, e), file=sys.stderr)
    return cache


# --------------------------------------------------------------------------
# Leitura de um mod
# --------------------------------------------------------------------------

class Mod:
    def __init__(self, pasta, rotulo):
        self.pasta = pasta
        self.rotulo = rotulo
        self.info = None
        self.mod_id = None
        self.dependencias = []
        self.arvores = {}        # caminho relativo -> raiz XML
        self.assets_novos = []   # (guid, template, elem_asset, arquivo)
        self.modops = []         # (elem_modop, arquivo)
        self.textos = {}         # guid -> texto
        self.textos_ordem = []   # guids na ordem, para achar repetidos

    def rel(self, caminho):
        return os.path.relpath(caminho, self.pasta)


def acha_submods(pasta):
    subs = []
    for raiz, dirs, arquivos in os.walk(pasta):
        dirs.sort()
        if raiz != pasta and "modinfo.json" in arquivos:
            subs.append(raiz)
            dirs[:] = []  # não desce dentro do submod
    return subs


def arquivos_xml(pasta, excluir):
    lista = []
    for raiz, dirs, arquivos in os.walk(pasta):
        dirs[:] = sorted(d for d in dirs if os.path.join(raiz, d) not in excluir)
        for a in sorted(arquivos):
            if a.lower().endswith(".xml"):
                lista.append(os.path.join(raiz, a))
    return lista


def le_modinfo(mod, rel, obrigatorio=True):
    caminho = os.path.join(mod.pasta, "modinfo.json")
    if not os.path.isfile(caminho):
        if obrigatorio:
            rel.erro("[%s] modinfo.json não existe" % mod.rotulo)
        return
    try:
        with open(caminho, encoding="utf-8-sig") as f:
            info = json.load(f)
    except ValueError as e:
        rel.erro("[%s] modinfo.json não é JSON válido: %s" % (mod.rotulo, e))
        return
    if not isinstance(info, dict):
        rel.erro("[%s] modinfo.json não é um objeto JSON" % mod.rotulo)
        return
    mod.info = info
    if not isinstance(info.get("ModID"), str) or not info.get("ModID").strip():
        rel.erro("[%s] modinfo.json sem ModID" % mod.rotulo)
    else:
        mod.mod_id = info["ModID"].strip()
    if not info.get("Version"):
        rel.erro("[%s] modinfo.json sem Version" % mod.rotulo)
    nome = info.get("ModName")
    if not (isinstance(nome, dict) and isinstance(nome.get("English"), str)
            and nome.get("English").strip()):
        rel.erro("[%s] modinfo.json sem ModName.English" % mod.rotulo)
    deps = info.get("ModDependencies") or []
    if isinstance(deps, list):
        mod.dependencias = [d for d in deps if isinstance(d, str)]


def le_xmls(mod, rel, excluir=()):
    """Confere se todo XML é bem formado e guarda as árvores."""
    for caminho in arquivos_xml(mod.pasta, set(excluir)):
        try:
            mod.arvores[mod.rel(caminho)] = ET.parse(caminho).getroot()
        except ET.ParseError as e:
            rel.erro("[%s] %s: XML mal formado: %s" % (mod.rotulo, mod.rel(caminho), e))


def _modops_de(raiz, base_dir, mod, rel, vistos):
    """ModOps de uma raiz, seguindo <Include File=...>."""
    for elem in raiz.iter():
        if elem.tag == "ModOp":
            yield elem
        elif elem.tag == "Include":
            arq = elem.get("File", "")
            caminho = os.path.normpath(os.path.join(
                mod.pasta if arq.startswith("/") else base_dir, arq.lstrip("/")))
            if caminho in vistos:
                continue
            vistos.add(caminho)
            if not os.path.isfile(caminho):
                rel.erro("[%s] Include aponta para arquivo inexistente: %s" % (mod.rotulo, arq))
                continue
            sub = mod.arvores.get(mod.rel(caminho))
            if sub is None:
                continue  # já acusado como mal formado
            yield from _modops_de(sub, os.path.dirname(caminho), mod, rel, vistos)


def le_assets(mod, rel):
    chave = CAMINHO_ASSETS
    raiz = mod.arvores.get(chave)
    if raiz is None:
        return
    vistos = {os.path.normpath(os.path.join(mod.pasta, chave))}
    for modop in _modops_de(raiz, os.path.dirname(os.path.join(mod.pasta, chave)), mod, rel, vistos):
        mod.modops.append((modop, chave))
        tipo = (modop.get("Type") or "").lower()
        if tipo not in TIPOS_NOVOS:
            continue
        for asset in modop.iter("Asset"):
            guid = asset.findtext("Values/Standard/GUID")
            if guid is None:
                continue
            tpl = (asset.findtext("Template") or "").strip()
            mod.assets_novos.append((guid.strip(), tpl, asset, chave))


def le_textos(mod, rel):
    raiz = mod.arvores.get(CAMINHO_TEXTOS)
    if raiz is None:
        return
    for modop in raiz.iter("ModOp"):
        # Formato "um ModOp por texto":
        # <ModOp Type="replace" Path="/TextExport/Texts/Text[GUID='n']/Text"><Text>...</Text></ModOp>
        guids_path = RE_GUID_TEXTO_PATH.findall(modop.get("Path") or "")
        if guids_path and modop.find(".//GUID") is None:
            alvo = modop.find("Text")
            if alvo is not None and alvo.find("Text") is not None:
                alvo = alvo.find("Text")  # Path aponta para o <Text> externo
            texto = "" if alvo is None else (alvo.text or "")
            for guid in guids_path:
                mod.textos_ordem.append(guid)
                mod.textos[guid] = texto
            continue
        for t in modop.iter("Text"):
            guid = t.findtext("GUID")
            if guid is None:
                continue
            guid = guid.strip()
            texto = t.findtext("Text")
            mod.textos_ordem.append(guid)
            mod.textos[guid] = texto or ""


def carrega_mod(pasta, rotulo, rel, silencioso=False):
    """Lê um mod. Com silencioso=True (mods de dependência), não acusa nada."""
    r = _RelatorioMudo() if silencioso else rel
    mod = Mod(pasta, rotulo)
    subs = acha_submods(pasta)
    le_modinfo(mod, r)
    le_xmls(mod, r, excluir=subs)
    le_assets(mod, r)
    le_textos(mod, r)
    return mod, subs


class _RelatorioMudo(Relatorio):
    def erro(self, msg):
        self.erros.append(msg)

    def aviso(self, msg):
        self.avisos.append(msg)


# --------------------------------------------------------------------------
# Classificação de tags
# --------------------------------------------------------------------------

def eh_tag_texto(tag):
    if tag in TAGS_IGNORADAS:
        return False
    return tag in TAGS_TEXTO or tag.endswith(SUFIXOS_TEXTO)


def eh_tag_referencia(tag):
    if tag in TAGS_IGNORADAS:
        return False
    return tag in TAGS_REFERENCIA or tag.endswith(SUFIXOS_REFERENCIA) or eh_tag_texto(tag)


# --------------------------------------------------------------------------
# Validação
# --------------------------------------------------------------------------

def valida(args):
    rel = Relatorio()
    pasta = os.path.abspath(args.pasta)
    if not os.path.isdir(pasta):
        sys.exit("Pasta do mod não encontrada: %s" % pasta)
    ini, fim = args.faixa
    if ini > fim:
        sys.exit("--faixa INI FIM: INI maior que FIM")

    jogo = carrega_indice_jogo(args.jogo, args.cache, args.refaz_cache)
    jogo_assets = jogo["assets"]
    jogo_textos = jogo["textos"]
    jogo_templates = set(jogo.get("templates", []))

    nome_mod = os.path.basename(pasta.rstrip(os.sep))
    print("Validando %s" % pasta)

    # --- Regra 1: modinfo e XML bem formados (mod e submods) --------------
    mod, subs = carrega_mod(pasta, nome_mod, rel)
    submods = []
    for s in subs:
        sm, _ = carrega_mod(s, nome_mod + "/" + os.path.relpath(s, pasta), rel)
        submods.append(sm)

    # --- Mods de dependência (para resolver referências cruzadas) --------
    deps = []
    pastas_dep = [os.path.abspath(p) for p in (args.com or [])]
    faltando = list(mod.dependencias)
    if faltando:
        pai = os.path.dirname(pasta)
        for nome in sorted(os.listdir(pai)):
            cand = os.path.join(pai, nome)
            if cand == pasta or not os.path.isfile(os.path.join(cand, "modinfo.json")):
                continue
            try:
                with open(os.path.join(cand, "modinfo.json"), encoding="utf-8-sig") as f:
                    mid = json.load(f).get("ModID")
            except (OSError, ValueError, AttributeError):
                continue
            if mid in faltando and cand not in pastas_dep:
                pastas_dep.append(cand)
                faltando.remove(mid)
    for d in faltando:
        rel.aviso("[%s] dependência %r não encontrada ao lado do mod; "
                  "referências a ela aparecerão como inexistentes (use --com)" % (nome_mod, d))
    for p in pastas_dep:
        dm, dsubs = carrega_mod(p, os.path.basename(p), rel, silencioso=True)
        deps.append(dm)
        for s in dsubs:
            deps.append(carrega_mod(s, os.path.basename(s), rel, silencioso=True)[0])
    if deps:
        print("Considerando também: " + ", ".join(d.rotulo for d in deps))

    dep_assets = {}
    dep_textos = {}
    for d in deps:
        for guid, tpl, _a, _f in d.assets_novos:
            dep_assets[guid] = tpl
        dep_textos.update(d.textos)

    # --- Regra 2: GUIDs novos ---------------------------------------------
    contagem = Counter(g for g, _t, _a, _f in mod.assets_novos)
    mod_assets = {}
    for guid, tpl, asset, arq in mod.assets_novos:
        mod_assets.setdefault(guid, tpl)
    for guid, n in sorted(contagem.items()):
        if n > 1:
            rel.erro("[%s] GUID %s declarado em %d assets novos" % (nome_mod, guid, n))
    for guid, tpl in sorted(mod_assets.items()):
        if not guid.isdigit():
            rel.erro("[%s] asset novo com GUID não numérico: %r" % (nome_mod, guid))
            continue
        if not (ini <= int(guid) <= fim):
            rel.erro("[%s] asset novo %s (%s) fora da faixa %d-%d" % (nome_mod, guid, tpl, ini, fim))
        if guid in jogo_assets:
            rel.erro("[%s] asset novo %s (%s) colide com asset do jogo (%s)"
                     % (nome_mod, guid, tpl, jogo_assets[guid]))
        if guid in dep_assets:
            rel.erro("[%s] asset novo %s (%s) colide com asset do mod de dependência"
                     % (nome_mod, guid, tpl))
        if not tpl:
            rel.erro("[%s] asset novo %s sem <Template>" % (nome_mod, guid))
        elif jogo_templates and tpl not in jogo_templates:
            rel.aviso("[%s] asset novo %s usa Template desconhecido no jogo: %s" % (nome_mod, guid, tpl))

    todos_textos_mod = dict(mod.textos)
    for sm in submods:
        for g, t in sm.textos.items():
            todos_textos_mod.setdefault(g, t)

    def existe(guid):
        return (guid in mod_assets or guid in jogo_assets or guid in dep_assets
                or guid in todos_textos_mod or guid in jogo_textos or guid in dep_textos)

    def tem_texto(guid):
        if guid in mod.textos:
            return bool(mod.textos[guid].strip())
        if guid in dep_textos:
            return bool(dep_textos[guid].strip())
        return bool(jogo_textos.get(guid))

    # --- Regra 3: atributo GUID de cada ModOp -----------------------------
    for modop, arq in mod.modops:
        alvos = []
        attr = modop.get("GUID")
        if attr:
            alvos += [g.strip() for g in attr.split(",") if g.strip()]
        for g in RE_GUID_NO_PATH.findall(modop.get("Path") or ""):
            alvos.append(g)
        tipo = modop.get("Type") or "?"
        for g in alvos:
            if not (g in jogo_assets or g in mod_assets or g in dep_assets):
                rel.erro("[%s] ModOp Type=%s aponta para GUID %s, que não existe no jogo nem no mod"
                         % (nome_mod, tipo, g))

    # --- Regras 4 e 5: referências e textos referenciados -----------------
    refs_texto = defaultdict(set)   # guid -> {onde}
    sem_ref = set()
    n_refs = [0]

    def onde_de(modop, asset_guid):
        if asset_guid:
            return "asset %s" % asset_guid
        return "ModOp %s GUID=%s" % (modop.get("Type") or "?", modop.get("GUID") or "-")

    for modop, arq in mod.modops:
        def visita(elem, asset_guid, caminho):
            for filho in elem:
                ag = asset_guid
                if filho.tag == "Asset":
                    g = filho.findtext("Values/Standard/GUID")
                    if g is not None:
                        ag = g.strip()
                c = caminho + "/" + filho.tag
                if len(filho) == 0:
                    v = (filho.text or "").strip()
                    eh_proprio = c.endswith("/Values/Standard/GUID") and v == ag
                    if (not eh_proprio and RE_NUM_REF.match(v)
                            and eh_tag_referencia(filho.tag)):
                        n_refs[0] += 1
                        if eh_tag_texto(filho.tag):
                            refs_texto[v].add("%s <%s>" % (onde_de(modop, ag), filho.tag))
                        if not existe(v) and (v, filho.tag, ag) not in sem_ref:
                            sem_ref.add((v, filho.tag, ag))
                            rel.erro("[%s] %s: <%s>%s</%s> não existe no mod nem no jogo"
                                     % (nome_mod, onde_de(modop, ag), filho.tag, v, filho.tag))
                else:
                    visita(filho, ag, c)
        visita(modop, None, "")

    for guid, ondes in sorted(refs_texto.items()):
        if not existe(guid):
            continue  # já acusado como inexistente
        if guid in mod.textos and not mod.textos[guid].strip():
            continue  # acusado abaixo como texto vazio
        if not tem_texto(guid):
            origem = "do mod" if (guid in mod_assets or ini <= int(guid) <= fim) else "do jogo"
            rel.erro("[%s] GUID %s %s usado como texto sem texto em texts_english.xml (%s)"
                     % (nome_mod, guid, origem, "; ".join(sorted(ondes)[:3])))

    # Assets visíveis precisam de texto próprio.
    for guid, tpl, asset, arq in mod.assets_novos:
        valores = asset.find("Values")
        visivel = tpl not in TEMPLATES_INVISIVEIS and (
            tpl in TEMPLATES_VISIVEIS or (valores is not None and valores.find("Text") is not None))
        if not visivel:
            continue
        tag_alt = TEXTO_PROPRIO_VEM_DE.get(tpl)
        if tag_alt and valores is not None and any(True for _ in valores.iter(tag_alt)):
            continue
        if guid in mod.textos and not mod.textos[guid].strip():
            continue  # acusado abaixo
        if not tem_texto(guid):
            rel.erro("[%s] asset %s (%s) é visível e não tem texto em texts_english.xml"
                     % (nome_mod, guid, tpl))

    # Textos: vazios, repetidos, cobertura do submod.
    def confere_textos(m, rotulo):
        for guid, n in Counter(m.textos_ordem).items():
            if n > 1:
                rel.aviso("[%s] texto %s aparece %d vezes em texts_english.xml" % (rotulo, guid, n))
        for guid, texto in sorted(m.textos.items()):
            if not texto.strip():
                rel.erro("[%s] texto %s está vazio" % (rotulo, guid))
            if not guid.lstrip("-").isdigit():
                rel.erro("[%s] texto com GUID não numérico: %r" % (rotulo, guid))

    confere_textos(mod, nome_mod)
    principais = set(mod.textos)
    for sm in submods:
        confere_textos(sm, sm.rotulo)
        if CAMINHO_TEXTOS not in sm.arvores:
            continue  # submod sem textos (ou com XML quebrado, já acusado)
        for guid in sorted(principais - set(sm.textos)):
            rel.erro("[%s] submod de textos não traduz o GUID %s" % (sm.rotulo, guid))
        for guid in sorted(set(sm.textos) - principais):
            rel.aviso("[%s] submod de textos tem o GUID %s, que o mod principal não tem"
                      % (sm.rotulo, guid))
        if sm.assets_novos:
            rel.aviso("[%s] submod declara %d assets novos (não conferidos)"
                      % (sm.rotulo, len(sm.assets_novos)))

    # --- Infotips: GUIDs dentro de expressões [...(GUID)...] -------------
    for m in [mod] + submods:
        raiz = m.arvores.get(CAMINHO_INFOTIPS)
        if raiz is None:
            continue
        vistos = set()
        for elem in raiz.iter():
            for g in RE_GUID_EXPRESSAO.findall(elem.text or ""):
                if g in vistos or existe(g):
                    continue
                vistos.add(g)
                msg = "[%s] infotips: expressão usa GUID %s, que não existe" % (m.rotulo, g)
                if ini <= int(g) <= fim:
                    rel.erro(msg)
                else:
                    rel.aviso(msg)

    # --- Regra 6: regras do projeto ----------------------------------------
    for guid, tpl, asset, arq in mod.assets_novos:
        valores = asset.find("Values")
        if valores is None:
            continue
        if tpl == "Trigger":
            v = valores.findtext("TriggerSetup/UsedBySecondParties")
            if v is None or v.strip() != "0":
                rel.erro("[%s] Trigger %s sem <UsedBySecondParties>0</UsedBySecondParties>"
                         % (nome_mod, guid))
        if tpl == "MonumentEvent":
            mv = valores.find("MonumentEvent/MonumentVariations")
            if mv is None:
                rel.erro("[%s] MonumentEvent %s sem MonumentVariations" % (nome_mod, guid))
            elif len(mv) == 0:
                rel.aviso("[%s] MonumentEvent %s com MonumentVariations vazio" % (nome_mod, guid))
        if tpl == "NewspaperArticle":
            np_ = valores.find("NewspaperArticle/NewsPriority")
            faltam = [c for c in CAMPOS_NEWSPRIORITY if np_ is None or np_.find(c) is None]
            if faltam:
                rel.aviso("[%s] NewspaperArticle %s: NewsPriority sem %s"
                          % (nome_mod, guid, ", ".join(faltam)))

    for modop, arq in mod.modops:
        pais = {f: p for p in modop.iter() for f in p}
        for elem in modop.iter():
            if elem.tag in TAGS_CONTADOR:
                # Moedas não são contador oculto: o jogo base soma até 10.000.000 numa ação.
                recurso = pais.get(elem)
                recurso = recurso.find("Resource") if recurso is not None else None
                if recurso is not None and (recurso.text or "").strip() == "1010017":
                    continue
                v = (elem.text or "").strip()
                try:
                    n = float(v)
                except ValueError:
                    continue
                if abs(n) >= LIMITE_CONTADOR:
                    rel.erro("[%s] <%s>%s</%s> (%s): contadores do jogo travam em 100.000"
                             % (nome_mod, elem.tag, v, elem.tag, onde_contador(modop, elem)))

    # --- Regra 7: resumo ----------------------------------------------------
    print()
    print("Resumo de %s" % nome_mod)
    por_tpl = Counter(tpl or "(sem Template)" for _g, tpl, _a, _f in mod.assets_novos)
    print("  Assets novos: %d" % len(mod.assets_novos))
    for tpl, n in sorted(por_tpl.items(), key=lambda x: (-x[1], x[0])):
        print("    %-32s %d" % (tpl, n))
    alterados = sum(1 for m, _ in mod.modops if (m.get("Type") or "").lower() not in TIPOS_NOVOS)
    print("  ModOps: %d (%d alteram assets existentes)" % (len(mod.modops), alterados))
    print("  Referências conferidas: %d (%d a textos)" % (n_refs[0], len(refs_texto)))
    print("  Textos: %d" % len(mod.textos))
    for sm in submods:
        print("  Textos no submod %s: %d" % (os.path.relpath(sm.pasta, pasta), len(sm.textos)))
    print("  ERROS: %d" % len(rel.erros))
    print("  AVISOS: %d" % len(rel.avisos))
    return 1 if rel.erros else 0


def onde_contador(modop, alvo):
    """Acha o GUID do asset novo que contém o elemento (para a mensagem)."""
    for asset in modop.iter("Asset"):
        g = asset.findtext("Values/Standard/GUID")
        if g is None:
            continue
        for e in asset.iter():
            if e is alvo:
                return "asset %s" % g.strip()
    return "ModOp %s GUID=%s" % (modop.get("Type") or "?", modop.get("GUID") or "-")


def main():
    p = argparse.ArgumentParser(description="Validador estático de mod do Anno 1800.")
    p.add_argument("pasta", help="pasta do mod (a que tem modinfo.json)")
    p.add_argument("--faixa", nargs=2, type=int, metavar=("INI", "FIM"), required=True,
                   help="faixa de GUIDs reservada para os assets novos do mod")
    p.add_argument("--jogo", default=PASTA_JOGO_PADRAO,
                   help="pasta com assets.xml, texts_english.xml e templates.xml do jogo")
    p.add_argument("--com", action="append", metavar="PASTA",
                   help="outro mod carregado junto (GUIDs dele contam como existentes); "
                        "as ModDependencies ao lado do mod já entram sozinhas")
    p.add_argument("--cache", default=CACHE_PADRAO, help="arquivo JSON do índice do jogo")
    p.add_argument("--refaz-cache", action="store_true", help="ignora o cache e relê o jogo")
    sys.exit(valida(p.parse_args()))


if __name__ == "__main__":
    main()
