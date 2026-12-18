#!/usr/bin/env python3
"""Converte publicacao/pagina_modio.md em pagina_modio.html, para colar no editor do mod.io.

Cobre só o que a página usa: títulos #, ##, ###, citação >, listas - e 1., **negrito**, *itálico*, --- e parágrafos.
Uso: python3 mod/tools/pagina_html.py
"""
import html
import os
import re

PUB = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "publicacao"))


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)


def converte(md):
    out, lista, par = [], None, []

    def fecha():
        nonlocal lista
        if par:
            out.append("<p>" + inline(" ".join(par)) + "</p>")
            par.clear()
        if lista:
            out.append(f"</{lista}>")
            lista = None

    for linha in md.splitlines():
        t = linha.strip()
        m_tit = re.match(r"(#{1,3}) (.*)", t)
        m_ul = re.match(r"- (.*)", t)
        m_ol = re.match(r"\d+\. (.*)", t)
        if not t:
            fecha()
        elif t == "---":
            fecha()
            if not out or out[-1] != "<hr>":
                out.append("<hr>")
        elif m_tit:
            fecha()
            n = len(m_tit.group(1))
            out.append(f"<h{n}>{inline(m_tit.group(2))}</h{n}>")
        elif t.startswith("> "):
            fecha()
            out.append(f"<blockquote><p>{inline(t[2:])}</p></blockquote>")
        elif m_ul or m_ol:
            if par:
                out.append("<p>" + inline(" ".join(par)) + "</p>")
                par.clear()
            tipo = "ul" if m_ul else "ol"
            if lista != tipo:
                if lista:
                    out.append(f"</{lista}>")
                out.append(f"<{tipo}>")
                lista = tipo
            out.append(f"<li>{inline((m_ul or m_ol).group(1))}</li>")
        else:
            par.append(t)
    fecha()
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    with open(os.path.join(PUB, "pagina_modio.md"), encoding="utf-8") as f:
        corpo = converte(f.read())
    with open(os.path.join(PUB, "pagina_modio.html"), "w", encoding="utf-8") as f:
        f.write(corpo)
    print(len(corpo), "caracteres")
