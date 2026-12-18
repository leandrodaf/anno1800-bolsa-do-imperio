#!/usr/bin/env python3
"""Confere o build normal e monta o zip de lançamento (o mesmo que vai ao mod.io e ao GitHub Releases).

Checagens (sem precisar dos arquivos do jogo):
  - todo .xml do mod abre como XML e todo modinfo.json abre como JSON;
  - a versão do modinfo.json é a esperada (--versao, por exemplo a tag sem o "v");
  - o build não é o de teste (--rapido) e não leva nada fora da lista de tipos esperados.

O zip leva só a pasta do mod (com o pacote PT-BR dentro), em ordem fixa e com data fixa, para que dois zips do
mesmo build saiam iguais.

Uso: python3 mod/tools/empacota.py [--versao 1.0.0] [--saida mod/dist]
"""
import argparse
import json
import os
import sys
import xml.etree.ElementTree as ET
import zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.normpath(os.path.join(AQUI, "..", "build"))
PASTA = "[Gameplay] Imperial Exchange (Bolsa do Imperio)"
TIPOS = {".xml", ".json", ".md", ".dds", ".cfg", ".ifo", ".fc", ".rdm"}
DATA_FIXA = (2026, 12, 17, 0, 0, 0)


def falha(msg):
    print("ERRO:", msg)
    sys.exit(1)


def arquivos(raiz):
    for pasta, subpastas, nomes in os.walk(raiz):
        subpastas.sort()
        for n in sorted(nomes):
            yield os.path.join(pasta, n)


def confere(raiz, versao):
    if not os.path.isdir(raiz):
        falha(f"build não encontrado: {raiz} (rode mod/tools/arte.py e mod/tools/gera_mod.py)")
    total = 0
    for f in arquivos(raiz):
        rel = os.path.relpath(f, raiz)
        ext = os.path.splitext(f)[1].lower()
        if ext not in TIPOS:
            falha(f"arquivo fora do esperado no build: {rel}")
        if ext == ".xml":
            try:
                ET.parse(f)
            except ET.ParseError as e:
                falha(f"XML inválido: {rel}: {e}")
        if os.path.basename(f) == "modinfo.json":
            with open(f, encoding="utf-8-sig") as fh:
                info = json.load(fh)
            if rel == "modinfo.json":
                v = info.get("Version", "")
                if "rapido" in v:
                    falha("este é o build de teste (--rapido), não o normal")
                if versao and v != versao:
                    falha(f"modinfo.json diz {v}, esperado {versao}")
                versao = v
        total += os.path.getsize(f)
    return versao, total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--versao", help="versão esperada no modinfo.json (por exemplo, a tag sem o v)")
    ap.add_argument("--saida", default=os.path.normpath(os.path.join(AQUI, "..", "dist")))
    a = ap.parse_args()

    raiz = os.path.join(BUILD, PASTA)
    versao, total = confere(raiz, a.versao)
    os.makedirs(a.saida, exist_ok=True)
    destino = os.path.join(a.saida, f"Imperial_Exchange_v{versao}.zip")
    n = 0
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for f in arquivos(raiz):
            info = zipfile.ZipInfo(os.path.join(PASTA, os.path.relpath(f, raiz)).replace(os.sep, "/"), DATA_FIXA)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            with open(f, "rb") as fh:
                z.writestr(info, fh.read(), compresslevel=9)
            n += 1
    print(f"ok: {n} arquivos, {total / 1048576:.1f} MB no build, zip de {os.path.getsize(destino) / 1048576:.1f} MB")
    print(destino)


if __name__ == "__main__":
    main()
