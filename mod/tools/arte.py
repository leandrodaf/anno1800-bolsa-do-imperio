"""Converte as artes do mod (mod/arte/fontes/*.png) para DDS no formato do jogo.

As fontes foram geradas no Nano Banana Pro (Gemini) com artes do jogo como referência de estilo.
Cada imagem sai em três qualidades (_0 inteira, _1 metade, _2 um quarto), em DXT5 com mipmaps,
em mod/arte/dds/<CAMINHO>. O jogo recebe o caminho com ".png" e procura os arquivos _N.dds.

Uso: python3 mod/tools/arte.py [--previa pasta]   (--previa grava PNGs para conferir)
"""
import argparse
import io
import os
import struct

from PIL import Image, ImageEnhance, ImageFilter, ImageOps

AQUI = os.path.dirname(os.path.abspath(__file__))
ARTE = os.path.normpath(os.path.join(AQUI, "..", "arte"))
FONTES, DDS = os.path.join(ARTE, "fontes"), os.path.join(ARTE, "dds")
CAMINHO = "data/ui/2kimages/main/imperial_exchange"      # pasta própria: não colide com outros mods

# setor -> (arquivo de fonte, centro do recorte vertical do cartão, de 0 a 1)
SETORES = {"ferrovias": 0.47, "mineracao": 0.55, "plantacoes": 0.42, "tesouro": 0.55}


def png(nome):
    """Caminho que vai no XML do mod."""
    return f"{CAMINHO}/{nome}.png"


# ---------------------------------------------------------------- DDS (DXT5 com mipmaps)
def _dxt5(im):
    b = io.BytesIO()
    im.save(b, "DDS", pixel_format="DXT5")
    d = b.getvalue()
    esperado = max(1, (im.width + 3) // 4) * max(1, (im.height + 3) // 4) * 16
    assert len(d) - 128 == esperado, (im.size, len(d))
    return d[:128], d[128:]


def salva_dds(im, caminho):
    im = im.convert("RGBA")
    cab, dados = _dxt5(im)
    niveis, w, h = [dados], im.width, im.height
    while min(w, h) > 4:
        w, h = max(1, w // 2), max(1, h // 2)
        niveis.append(_dxt5(im.resize((w, h), Image.LANCZOS))[1])
    cab = bytearray(cab)
    flags = struct.unpack_from("<I", cab, 8)[0] | 0x20000          # DDSD_MIPMAPCOUNT
    struct.pack_into("<I", cab, 8, flags)
    struct.pack_into("<I", cab, 28, len(niveis))
    caps = struct.unpack_from("<I", cab, 108)[0] | 0x400008         # COMPLEX | MIPMAP
    struct.pack_into("<I", cab, 108, caps)
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    with open(caminho, "wb") as f:
        f.write(bytes(cab) + b"".join(niveis))


def exporta(im, nome, previa=None):
    """Grava nome_0/_1/_2.dds. O _1 e o _2 são as qualidades média e baixa de textura."""
    base = os.path.join(DDS, CAMINHO, nome)
    for i in range(3):
        f = 2 ** i
        salva_dds(im if i == 0 else im.resize((max(4, im.width // f), max(4, im.height // f)), Image.LANCZOS),
                  f"{base}_{i}.dds")
    if previa:
        os.makedirs(previa, exist_ok=True)
        im.save(os.path.join(previa, nome + ".png"))


# ---------------------------------------------------------------- tratamentos
def abre(nome):
    return Image.open(os.path.join(FONTES, nome + ".png")).convert("RGBA")


def cobre(im, w, h, cx=0.5, cy=0.5):
    """Redimensiona para cobrir w x h e recorta em volta de (cx, cy)."""
    k = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x = min(max(0, round(im.width * cx - w / 2)), im.width - w)
    y = min(max(0, round(im.height * cy - h / 2)), im.height - h)
    return im.crop((x, y, x + w, y + h))


def sem_verde(im):
    """Tira o fundo verde puro (#00FF00) e o reflexo verde nas bordas."""
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, _ = px[x, y]
            d = g - max(r, b)
            if d > 140:
                px[x, y] = (0, 0, 0, 0)
            elif d > 40:
                a = round(255 * (140 - d) / 100)
                px[x, y] = (r, max(r, b), b, a)
    return im


def ajusta_na_tela(im, w, h, largura=0.9, chao=0.95):
    """Põe o objeto (sem fundo) numa tela w x h, centrado, com a base em `chao` da altura."""
    im = im.crop(im.getchannel("A").getbbox())
    k = min(w * largura / im.width, h * chao * 0.92 / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    tela = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    tela.alpha_composite(im, ((w - im.width) // 2, round(h * chao) - im.height))
    return tela


def corta_acima(im, frac):
    """Etapa de obra: mantém só a parte de baixo do prédio (frac da altura do prédio), com borda suave."""
    x0, y0, x1, y1 = im.getchannel("A").getbbox()
    corte = round(y1 - (y1 - y0) * frac)
    mascara = Image.new("L", im.size, 0)
    mascara.paste(255, (0, corte, im.width, im.height))
    mascara = mascara.filter(ImageFilter.GaussianBlur(3))
    a = Image.composite(im.getchannel("A"), Image.new("L", im.size, 0), mascara)
    out = im.copy()
    out.putalpha(a)
    return out


def planejada(im):
    """Versão "planejada" de uma etapa: sépia clara, como no Tribunal do jogo."""
    a = im.getchannel("A")
    s = ImageOps.colorize(ImageOps.grayscale(im), (70, 52, 30), (236, 222, 190)).convert("RGBA")
    s = ImageEnhance.Brightness(s).enhance(1.05)
    s.putalpha(a)
    return s


def planta(im):
    """Planta (blueprint): desenho cinza claro e meio transparente, como no jogo."""
    a = im.getchannel("A").point(lambda v: round(v * 0.83))
    g = ImageOps.grayscale(im)
    linhas = ImageOps.invert(g.filter(ImageFilter.FIND_EDGES)).point(lambda v: 0 if v < 200 else 255)
    g = Image.blend(ImageOps.autocontrast(g), Image.new("L", g.size, 235), 0.45)
    g = Image.composite(g, Image.new("L", g.size, 95), linhas)
    out = Image.merge("RGBA", (g, g, g, a))
    return out


def glifo(im, cor=(255, 224, 156)):
    """Símbolo preto sobre branco -> símbolo creme sobre transparente (cor do ícone de jornal do jogo)."""
    g = ImageOps.grayscale(im)
    a = ImageOps.invert(g).point(lambda v: 0 if v < 40 else min(255, round((v - 40) * 255 / 175)))
    out = Image.new("RGBA", im.size, cor + (0,))
    out.putalpha(a)
    return out


# ---------------------------------------------------------------- conjunto
def gera(previa=None):
    feitos = []

    def sai(im, nome):
        exporta(im, nome, previa)
        feitos.append(nome)

    # telas de oferta (1400 x 800) e cartões das categorias (340 x 616)
    for s, cx in SETORES.items():
        im = abre(f"evento_{s}")
        sai(cobre(im, 1400, 800), f"evento_{s}")
        sai(cobre(im, 340, 616, cx=cx), f"cartao_{s}")

    # preparação: mesma transparência à direita da arte do jogo (o texto da oferta fica ali)
    im = cobre(abre("evento_preparacao"), 1400, 800)
    im.putalpha(Image.open(os.path.join(ARTE, "ref", "alfa_preparacao.png")).convert("L").resize(im.size))
    sai(im, "evento_preparacao")

    # fundo da escolha de setor: cinza, como o da Feira Mundial
    im = cobre(abre("evento_selecao"), 1400, 800)
    g = ImageEnhance.Brightness(ImageEnhance.Contrast(ImageOps.grayscale(im)).enhance(0.9)).enhance(1.35)
    sai(Image.merge("RGBA", (g, g, g, Image.new("L", g.size, 255))), "evento_selecao")

    # ícone do prédio (128 x 128, fundo transparente)
    icone = sem_verde(abre("icone_predio"))
    sai(ajusta_na_tela(icone, 128, 128, largura=0.94, chao=0.97), "icone_bolsa")

    # ícones 3D: efeitos (buffs) e setores; símbolos das notificações
    for n in ("icone_buff_euforia", "icone_buff_panico", "icone_setor_ferrovias", "icone_setor_mineracao",
              "icone_setor_plantacoes", "icone_setor_tesouro"):
        sai(ajusta_na_tela(sem_verde(abre(n)), 128, 128, largura=0.96, chao=0.98), n)
    # especialistas das faixas 300 e 400 (v1.0), no tamanho dos ícones de especialista do jogo
    for st in ("fer", "min", "pla"):
        for r in ("inc", "rar"):
            n = f"esp_{st}_{r}"
            sai(ajusta_na_tela(sem_verde(abre(n)), 128, 128, largura=1.0, chao=1.0), n)
    for n in ("glifo_euforia", "glifo_panico", "glifo_previsao", "glifo_fechamento"):
        sai(ajusta_na_tela(glifo(abre(n)), 128, 128, largura=0.86, chao=0.93), n)

    # retirada do retorno (como monument_reward_image) e retrato do Sr. Whitcombe (ícone das notificações)
    sai(cobre(abre("evento_retorno"), 1412, 772), "evento_retorno")
    sai(sem_verde(abre("retrato_whitcombe")).resize((256, 256), Image.LANCZOS), "retrato_whitcombe")

    # obra do monumento (972 x 544): pronta, etapas 1 e 2 (planejada e feita) e planta
    final = ajusta_na_tela(sem_verde(abre("obra_final")), 972, 544, largura=0.8, chao=0.93)
    etapa1, etapa2 = corta_acima(final, 0.30), corta_acima(final, 0.62)
    sai(final, "obra_pronta")
    sai(planta(final), "obra_planta")
    sai(planejada(etapa1), "obra_etapa1_planejada")
    sai(etapa1, "obra_etapa1")
    sai(planejada(etapa2), "obra_etapa2_planejada")
    sai(etapa2, "obra_etapa2")

    # jornal: artigos (528 x 440) e edição especial (1100 x 628)
    for n in ["jornal_calmaria"] + [f"jornal_{f}_{s}" for f in ("euf", "pan") for s in ("fer", "min", "pla")]:
        sai(cobre(abre(n), 528, 440), n)
    for n in ("especial_panico", "especial_fairweather"):
        sai(cobre(abre(n), 1100, 628), n)
    return feitos


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--previa", help="pasta para gravar PNGs de conferência")
    args = ap.parse_args()
    feitos = gera(args.previa)
    print(f"{len(feitos)} imagens em {os.path.join(DDS, CAMINHO)}")


if __name__ == "__main__":
    main()
