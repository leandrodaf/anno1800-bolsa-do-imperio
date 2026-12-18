#!/usr/bin/env python3
"""Envia o zip de lançamento ao mod.io como arquivo novo do mod (a versão passa a ser a ativa).

Usa a API REST do mod.io (POST /games/{jogo}/mods/{mod}/files) com um token OAuth 2 de escrita do dono do mod,
lido da variável de ambiente MODIO_TOKEN (no GitHub, o segredo MODIO_TOKEN; crie em https://mod.io/me/access).
Se a versão já estiver no mod.io, não envia de novo. Com --descricao e --resumo, atualiza também o texto da
página do mod (POST /games/{jogo}/mods/{mod}, multipart), mesmo quando o arquivo já estava lá. Só biblioteca padrão.

Uso:
  MODIO_TOKEN=... python3 mod/tools/modio.py mod/dist/Imperial_Exchange_v1.0.0.zip --versao 1.0.0 \
      --changelog mod/publicacao/notas/v1.0.0.md \
      --descricao mod/publicacao/pagina_modio.html --resumo mod/publicacao/resumo_modio.txt
  python3 mod/tools/modio.py ... --ensaio     monta o pedido e mostra o que faria, sem enviar
"""
import argparse
import hashlib
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid

JOGO = int(os.environ.get("MODIO_GAME_ID", "4169"))      # Anno 1800 no mod.io
MOD = int(os.environ.get("MODIO_MOD_ID", "6601332"))     # Imperial Exchange (imperial-exchange)
API = os.environ.get("MODIO_API", f"https://g-{JOGO}.modapi.io/v1")


def pede(metodo, caminho, token, corpo=None, tipo=None):
    req = urllib.request.Request(API + caminho, data=corpo, method=metodo)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Accept", "application/json")
    req.add_header("User-Agent", "imperial-exchange-release")
    if tipo:
        req.add_header("Content-Type", tipo)
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        try:
            erro = json.loads(e.read()).get("error", {})
        except ValueError:
            erro = {}
        sys.exit(f"ERRO: mod.io respondeu {e.code} em {metodo} {caminho}: "
                 f"{erro.get('message', '')} (ref {erro.get('error_ref', '?')})")


def multipart(campos, arquivo=None):
    limite = uuid.uuid4().hex
    partes = []
    for nome, valor in campos.items():
        partes.append(f'--{limite}\r\nContent-Disposition: form-data; name="{nome}"\r\n\r\n{valor}\r\n'.encode())
    if arquivo is None:
        partes.append(f"--{limite}--\r\n".encode())
        return b"".join(partes), f"multipart/form-data; boundary={limite}", None
    with open(arquivo, "rb") as f:
        dados = f.read()
    nome = os.path.basename(arquivo)
    partes.append((f'--{limite}\r\nContent-Disposition: form-data; name="filedata"; filename="{nome}"\r\n'
                   "Content-Type: application/zip\r\n\r\n").encode() + dados + b"\r\n")
    partes.append(f"--{limite}--\r\n".encode())
    return b"".join(partes), f"multipart/form-data; boundary={limite}", hashlib.md5(dados).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("zip")
    ap.add_argument("--versao", required=True)
    ap.add_argument("--changelog", help="arquivo de texto com as notas da versão")
    ap.add_argument("--descricao", help="HTML da descrição da página (até 50.000 caracteres)")
    ap.add_argument("--resumo", help="texto do resumo da página (até 250 caracteres)")
    ap.add_argument("--ensaio", action="store_true", help="não envia; mostra o que faria")
    a = ap.parse_args()

    pagina = {}
    for campo, arq, limite in (("description", a.descricao, 50000), ("summary", a.resumo, 250)):
        if arq:
            with open(arq, encoding="utf-8") as f:
                pagina[campo] = f.read().strip()
            if not pagina[campo] or len(pagina[campo]) > limite:
                sys.exit(f"ERRO: {arq} tem {len(pagina[campo])} caracteres (de 1 a {limite})")

    changelog = ""
    if a.changelog and os.path.isfile(a.changelog):
        with open(a.changelog, encoding="utf-8") as f:
            changelog = f.read().strip()
    campos = {"version": a.versao, "changelog": changelog, "active": "true"}
    corpo, tipo, md5 = multipart(campos, a.zip)
    campos["filehash"] = md5
    corpo, tipo, _ = multipart(campos, a.zip)
    mb = os.path.getsize(a.zip) / 1048576
    print(f"mod.io: jogo {JOGO}, mod {MOD}, versão {a.versao}, {os.path.basename(a.zip)} ({mb:.1f} MB, md5 {md5})")
    if mb > 500:
        sys.exit("ERRO: o envio direto aceita até 500 MB")

    if a.ensaio:
        print(f"ensaio: POST {API}/games/{JOGO}/mods/{MOD}/files com {len(corpo)} bytes; nada foi enviado")
        if pagina:
            print("ensaio: POST da página com " + ", ".join(f"{k} ({len(v)} caracteres)" for k, v in pagina.items()))
        return

    token = os.environ.get("MODIO_TOKEN", "").strip()
    if not token:
        sys.exit("ERRO: falta MODIO_TOKEN (token OAuth 2 de escrita, criado em https://mod.io/me/access)")

    _, lista = pede("GET", f"/games/{JOGO}/mods/{MOD}/files?" + urllib.parse.urlencode({"version": a.versao}), token)
    if any(f.get("version") == a.versao for f in lista.get("data", [])):
        print(f"a versão {a.versao} já está no mod.io; o arquivo não é enviado de novo")
    else:
        status, arq = pede("POST", f"/games/{JOGO}/mods/{MOD}/files", token, corpo, tipo)
        print(f"enviado ({status}): arquivo {arq.get('id')}, versão {arq.get('version')}, "
              f"verificação de vírus: {arq.get('virus_status')}")

    if pagina:
        corpo_p, tipo_p, _ = multipart(pagina)
        status, mod = pede("POST", f"/games/{JOGO}/mods/{MOD}", token, corpo_p, tipo_p)
        print(f"página atualizada ({status}): descrição com {len(mod.get('description') or '')} caracteres, "
              f"resumo com {len(mod.get('summary') or '')}")


if __name__ == "__main__":
    main()
