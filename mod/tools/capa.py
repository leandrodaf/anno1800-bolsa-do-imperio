#!/usr/bin/env python3
"""Capa do mod.io (16:9, 1920x1080): pintura de mod/arte/fontes/capa_modio.png + título composto aqui.

O título é desenhado com fonte de verdade (não pela IA, que erra letras). Saída: mod/publicacao/capa_modio.png
e uma versão JPG menor para a galeria.

Uso: python3 tools/capa.py
"""
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, ".."))
FONTE = os.path.join(RAIZ, "arte", "fontes", "capa_modio.png")
SAIDA = os.path.join(RAIZ, "publicacao")
SERIFA = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIFA_IT = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf"
OURO, CREME, ESCURO = (232, 190, 102), (244, 232, 205), (24, 16, 10)


def espaco(draw, xy, texto, fonte, cor, passo):
    """Texto com espaçamento entre letras (versaletes de cartaz)."""
    x, y = xy
    for ch in texto:
        draw.text((x, y), ch, font=fonte, fill=cor)
        x += draw.textlength(ch, font=fonte) + passo
    return x


def largura(draw, texto, fonte, passo):
    return sum(draw.textlength(c, font=fonte) for c in texto) + passo * (len(texto) - 1)


def main():
    im = Image.open(FONTE).convert("RGB")
    w, h = 1920, 1080
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    im = im.crop(((im.width - w) // 2, (im.height - h) // 2, (im.width - w) // 2 + w, (im.height - h) // 2 + h))

    # véu escuro à esquerda, para o título ler bem
    veu = Image.new("L", (w, h))
    dv = ImageDraw.Draw(veu)
    for x in range(w):
        dv.line([(x, 0), (x, h)], fill=int(190 * max(0.0, 1 - x / (w * 0.62)) ** 1.6))
    im = Image.composite(Image.new("RGB", (w, h), ESCURO), im, veu)

    camada = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    f1, f2, f3 = ImageFont.truetype(SERIFA, 112), ImageFont.truetype(SERIFA_IT, 62), ImageFont.truetype(SERIFA, 34)
    x0, y0 = 96, 150
    espaco(d, (x0, y0), "IMPERIAL", f1, OURO, 14)
    espaco(d, (x0, y0 + 128), "EXCHANGE", f1, OURO, 14)
    lx = largura(d, "EXCHANGE", f1, 14)
    d.line([(x0, y0 + 276), (x0 + lx, y0 + 276)], fill=OURO, width=3)
    d.text((x0, y0 + 296), "Bolsa do Império", font=f2, fill=CREME)
    espaco(d, (x0, y0 + 404), "BOOMS · PANICS · FORECASTS", f3, CREME, 5)
    espaco(d, (x0, h - 110), "A MOD FOR ANNO 1800", f3, OURO, 6)

    sombra = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sombra.paste((0, 0, 0, 220), mask=camada.getchannel("A"))
    sombra = sombra.filter(ImageFilter.GaussianBlur(6))
    im = Image.alpha_composite(Image.alpha_composite(im.convert("RGBA"), sombra), camada).convert("RGB")

    os.makedirs(SAIDA, exist_ok=True)
    im.save(os.path.join(SAIDA, "capa_modio.png"))
    im.resize((1280, 720), Image.LANCZOS).save(os.path.join(SAIDA, "capa_modio_1280.jpg"), quality=90)
    print("capa em", SAIDA)


if __name__ == "__main__":
    main()
