#!/usr/bin/env python3
"""Vitrine do mod.io: capa e galeria com cara de página de DLC.

Usa a pintura da capa (arte/fontes/capa_modio.png), os ícones e retratos do mod (arte/fontes/) e as capturas
do jogo em inglês (publicacao/capturas/, tiradas em 3440x1440). Todo texto é desenhado aqui, com fonte de
verdade. Saída em publicacao/: capa_modio.png (1920x1080), capa_modio_1280.jpg e galeria/NN_nome.jpg (1920x1080).

Uso: python3 mod/tools/vitrine.py
"""
import os

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

from arte import sem_verde

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, ".."))
FONTES = os.path.join(RAIZ, "arte", "fontes")
PUB = os.path.join(RAIZ, "publicacao")
CAPT = os.path.join(PUB, "capturas")
GAL = os.path.join(PUB, "galeria")

URW = "/usr/share/fonts/opentype/urw-base35"
TITULO = f"{URW}/P052-Bold.otf"
ITALICO = f"{URW}/P052-Italic.otf"
TEXTO = f"{URW}/P052-Roman.otf"
CAIXA = f"{URW}/C059-Bold.otf"

OURO_CLARO, OURO, OURO_ESCURO = (255, 230, 160), (226, 182, 92), (140, 96, 36)
CREME, TINTA = (243, 230, 202), (20, 13, 8)
VINHO, VINHO_ESCURO = (112, 30, 42), (66, 16, 24)
W, H = 1920, 1080


def fonte(caminho, tamanho):
    return ImageFont.truetype(caminho, tamanho)


# ---------------------------------------------------------------- peças
def recorta(im, w, h, cx=0.5, cy=0.5):
    """Escala para cobrir w x h e recorta em volta de (cx, cy)."""
    k = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x = min(max(0, round(im.width * cx - w / 2)), im.width - w)
    y = min(max(0, round(im.height * cy - h / 2)), im.height - h)
    return im.crop((x, y, x + w, y + h))


def cabe(im, w, h):
    k = min(w / im.width, h / im.height)
    return im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)


def sem_fundo(nome, lado=560):
    im = Image.open(os.path.join(FONTES, nome)).convert("RGBA").resize((lado, lado), Image.LANCZOS)
    im = sem_verde(im)
    return im.crop(im.getchannel("A").getbbox())


def gradiente(w, h, cima, baixo):
    g = Image.new("RGB", (1, h))
    for y in range(h):
        t = y / max(1, h - 1)
        g.putpixel((0, y), tuple(round(cima[i] + (baixo[i] - cima[i]) * t) for i in range(3)))
    return g.resize((w, h))


def mascara_texto(texto, f, passo=0):
    """Máscara (L) do texto, com espaçamento entre letras."""
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    larg = sum(d.textlength(c, font=f) for c in texto) + passo * (len(texto) - 1)
    asc, desc = f.getmetrics()
    m = Image.new("L", (round(larg) + 4, asc + desc + 4))
    dm = ImageDraw.Draw(m)
    x = 2
    for c in texto:
        dm.text((x, 2), c, font=f, fill=255)
        x += dm.textlength(c, font=f) + passo
    return m.crop(m.getbbox())


def texto_ouro(base, texto, f, centro_x, y, passo=0, contorno=3, sombra=10):
    """Letreiro dourado com degradê, contorno escuro e sombra (como os títulos das DLCs)."""
    m = mascara_texto(texto, f, passo)
    x = round(centro_x - m.width / 2)
    pad = contorno + sombra * 2
    grande = Image.new("L", (m.width + pad * 2, m.height + pad * 2))
    grande.paste(m, (pad, pad))
    sombra_m = grande.filter(ImageFilter.MaxFilter(contorno * 2 + 1)).filter(ImageFilter.GaussianBlur(sombra))
    base.paste(Image.new("RGB", grande.size, (0, 0, 0)), (x - pad + 4, y - pad + 6),
               sombra_m.point(lambda v: round(v * 0.85)))
    borda = grande.filter(ImageFilter.MaxFilter(contorno * 2 + 1))
    base.paste(Image.new("RGB", grande.size, (52, 30, 10)), (x - pad, y - pad), borda)
    cor = gradiente(m.width, m.height, OURO_CLARO, OURO_ESCURO)
    brilho = gradiente(m.width, m.height, (255, 246, 214), OURO)
    meio = Image.new("L", (m.width, m.height))
    ImageDraw.Draw(meio).rectangle([0, 0, m.width, m.height * 0.45], fill=110)
    cor = Image.composite(brilho, cor, meio.filter(ImageFilter.GaussianBlur(m.height * 0.08)))
    base.paste(cor, (x, y), m)
    return x, x + m.width, y + m.height


def texto(d, xy, s, f, cor, ancora="la", passo=0):
    if not passo:
        d.text(xy, s, font=f, fill=cor, anchor=ancora)
        return
    larg = sum(d.textlength(c, font=f) for c in s) + passo * (len(s) - 1)
    x, y = xy
    if ancora[0] == "m":
        x -= larg / 2
    for c in s:
        d.text((x, y), c, font=f, fill=cor, anchor="l" + ancora[1])
        x += d.textlength(c, font=f) + passo


def losango(d, cx, cy, r, cor):
    d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=cor)


def filete(d, x0, x1, y, cor=OURO, losangos=True):
    """Linha dourada com losango no meio e nas pontas."""
    meio = (x0 + x1) / 2
    d.line([(x0, y), (meio - 16, y)], fill=cor, width=2)
    d.line([(meio + 16, y), (x1, y)], fill=cor, width=2)
    if losangos:
        losango(d, meio, y, 8, cor)
        losango(d, x0, y, 4, cor)
        losango(d, x1, y, 4, cor)


def moldura(im, m=22, cor=OURO):
    """Moldura dupla dourada com cantos ornados."""
    d = ImageDraw.Draw(im)
    w, h = im.size
    d.rectangle([m, m, w - m, h - m], outline=cor, width=3)
    d.rectangle([m + 9, m + 9, w - m - 9, h - m - 9], outline=OURO_ESCURO, width=1)
    for cx, cy in ((m, m), (w - m, m), (m, h - m), (w - m, h - m)):
        losango(d, cx, cy, 13, cor)
        losango(d, cx, cy, 6, TINTA)
    return im


def fita(im, cx, cy, larg, alt, s, f):
    """Fita vinho com pontas recortadas e bordas douradas (como a faixa do nome da oferta no jogo)."""
    d = ImageDraw.Draw(im)
    x0, x1, y0, y1 = cx - larg / 2, cx + larg / 2, cy - alt / 2, cy + alt / 2
    n = alt * 0.45
    for dx, sinal in ((x0, -1), (x1, 1)):
        pts = [(dx, y0 + 10), (dx + sinal * (n + 40), y0 + 10), (dx + sinal * 40, cy + 5),
               (dx + sinal * (n + 40), y1 + 10), (dx, y1 + 10)]
        d.polygon(pts, fill=VINHO_ESCURO, outline=OURO_ESCURO)
    d.rectangle([x0, y0, x1, y1], fill=VINHO)
    d.line([(x0, y0 + 5), (x1, y0 + 5)], fill=OURO, width=2)
    d.line([(x0, y1 - 5), (x1, y1 - 5)], fill=OURO, width=2)
    d.text((cx, cy), s, font=f, fill=CREME, anchor="mm")


def medalhao(icone, lado, fundo=(30, 34, 58)):
    """Disco com o ícone, anel dourado duplo e brilho no alto."""
    k = 4
    L = lado * k
    disco = Image.new("RGBA", (L, L), (0, 0, 0, 0))
    d = ImageDraw.Draw(disco)
    d.ellipse([0, 0, L - 1, L - 1], fill=OURO_ESCURO)
    d.ellipse([L * 0.03, L * 0.03, L * 0.97, L * 0.97], fill=OURO)
    d.ellipse([L * 0.07, L * 0.07, L * 0.93, L * 0.93], fill=(60, 40, 14))
    d.ellipse([L * 0.085, L * 0.085, L * 0.915, L * 0.915], fill=fundo)
    luz = Image.new("L", (L, L))
    ImageDraw.Draw(luz).ellipse([L * 0.2, L * 0.1, L * 0.8, L * 0.55], fill=70)
    disco.alpha_composite(Image.new("RGBA", (L, L), (255, 240, 200, 0)).convert("RGBA"))
    claro = Image.new("RGBA", (L, L), (255, 236, 190, 255))
    claro.putalpha(luz.filter(ImageFilter.GaussianBlur(L * 0.08)))
    corte = Image.new("L", (L, L))
    ImageDraw.Draw(corte).ellipse([L * 0.085, L * 0.085, L * 0.915, L * 0.915], fill=255)
    claro.putalpha(Image.composite(claro.getchannel("A"), Image.new("L", (L, L)), corte))
    disco.alpha_composite(claro)
    ic = cabe(icone, int(L * 0.66), int(L * 0.66))
    disco.alpha_composite(ic, ((L - ic.width) // 2, (L - ic.height) // 2 + int(L * 0.01)))
    return disco.resize((lado, lado), Image.LANCZOS)


def sombra_caixa(base, caixa, raio=24, forca=200):
    x0, y0, x1, y1 = caixa
    m = Image.new("L", base.size)
    ImageDraw.Draw(m).rectangle([x0 + 8, y0 + 12, x1 + 8, y1 + 12], fill=forca)
    base.paste(Image.new("RGB", base.size, (0, 0, 0)), (0, 0), m.filter(ImageFilter.GaussianBlur(raio)))


def veu(im, cor, forca_fn):
    """Escurece a imagem com uma máscara calculada por forca_fn(x, y) em 0..1 (numa grade pequena)."""
    w, h = im.size
    pw, ph = 192, 108
    m = Image.new("L", (pw, ph))
    for y in range(ph):
        for x in range(pw):
            m.putpixel((x, y), round(255 * max(0.0, min(1.0, forca_fn(x / (pw - 1), y / (ph - 1))))))
    return Image.composite(Image.new("RGB", (w, h), cor), im, m.resize((w, h), Image.BICUBIC))


# ---------------------------------------------------------------- capa
def capa():
    fundo = Image.open(os.path.join(FONTES, "capa_modio.png")).convert("RGB")
    im = recorta(fundo, W, H, cx=0.56)
    im = ImageEnhance.Color(im).enhance(1.08)
    im = veu(im, TINTA, lambda x, y: 0.88 * max(0.0, 1 - x / 0.6) ** 1.3 + 0.35 * max(0.0, y - 0.7) / 0.3)
    im = veu(im, TINTA, lambda x, y: 0.55 * (max(0, abs(x - 0.5) - 0.38) / 0.12 + max(0, abs(y - 0.5) - 0.38) / 0.12))

    cx = 520
    emblema = medalhao(sem_fundo("icone_predio.png"), 196)
    rgba = im.convert("RGBA")
    rgba.alpha_composite(emblema, (cx - 98, 70))
    im = rgba.convert("RGB")
    d = ImageDraw.Draw(im)
    filete(d, cx - 330, cx - 120, 168)
    filete(d, cx + 120, cx + 330, 168)

    ft = fonte(TITULO, 128)
    _, _, b1 = texto_ouro(im, "IMPERIAL", ft, cx, 292, passo=12, contorno=4)
    _, _, b2 = texto_ouro(im, "EXCHANGE", ft, cx, b1 + 26, passo=12, contorno=4)
    fita(im, cx, b2 + 78, 520, 74, "Bolsa do Império", fonte(ITALICO, 48))
    d = ImageDraw.Draw(im)
    texto(d, (cx, b2 + 178), "INVEST  ·  SPECULATE  ·  PROSPER", fonte(CAIXA, 30), CREME, "mm", passo=3)
    filete(d, cx - 300, cx + 300, b2 + 222)

    # quatro medalhões: os setores e o especialista
    icones = [sem_fundo(n) for n in ("icone_setor_ferrovias.png", "icone_setor_mineracao.png",
                                     "icone_setor_plantacoes.png", "icone_setor_tesouro.png")]
    rotulos = ("RAILWAYS", "MINING", "PLANTATIONS", "TREASURY")
    rgba = im.convert("RGBA")
    y_med = b2 + 262
    passo = 168
    for i, (ic, r) in enumerate(zip(icones, rotulos)):
        x = cx + (i - 1.5) * passo
        rgba.alpha_composite(medalhao(ic, 112, fundo=(52, 34, 22)), (round(x - 56), y_med))
    im = rgba.convert("RGB")
    d = ImageDraw.Draw(im)
    for i, r in enumerate(rotulos):
        texto(d, (cx + (i - 1.5) * passo, y_med + 132), r, fonte(CAIXA, 17), OURO, "mm", passo=1)

    texto(d, (cx, H - 78), "A FAN-MADE EXPANSION FOR ANNO 1800", fonte(CAIXA, 26), OURO, "mm", passo=4)
    moldura(im)
    os.makedirs(PUB, exist_ok=True)
    im.save(os.path.join(PUB, "capa_modio.png"))
    im.resize((1280, 720), Image.LANCZOS).save(os.path.join(PUB, "capa_modio_1280.jpg"), quality=92)
    return im


# ---------------------------------------------------------------- galeria
def captura(nome, caixa=None):
    im = Image.open(os.path.join(CAPT, nome + ".jpg")).convert("RGB")
    return im.crop(caixa) if caixa else im


JANELA = (790, 236, 2660, 1336)   # janela das ofertas na captura 3440x1440


def cartao(titulo, legenda, pecas, fundo=None):
    """Cartão 1920x1080: fundo desfocado, peças com borda dourada, título e legenda embaixo.
    pecas: lista de (imagem, caixa x0, y0, x1, y1) onde a imagem é encaixada (cabe) e centrada."""
    base = fundo if fundo is not None else pecas[0][0]
    im = recorta(base, W, H).filter(ImageFilter.GaussianBlur(28))
    im = ImageEnhance.Brightness(im).enhance(0.42)
    im = veu(im, TINTA, lambda x, y: 0.75 * max(0.0, y - 0.62) / 0.38)
    for p, (x0, y0, x1, y1) in pecas:
        p = cabe(p, x1 - x0, y1 - y0)
        px, py = x0 + (x1 - x0 - p.width) // 2, y0 + (y1 - y0 - p.height) // 2
        sombra_caixa(im, (px, py, px + p.width, py + p.height))
        im.paste(p, (px, py))
        d = ImageDraw.Draw(im)
        d.rectangle([px - 4, py - 4, px + p.width + 3, py + p.height + 3], outline=OURO, width=3)
        d.rectangle([px - 9, py - 9, px + p.width + 8, py + p.height + 8], outline=OURO_ESCURO, width=1)
    rodape(im, titulo, legenda)
    return moldura(im)


def rodape(im, titulo, legenda, y=938):
    texto_ouro(im, titulo, fonte(TITULO, 54), W // 2, y - 30, passo=5, contorno=3, sombra=8)
    d = ImageDraw.Draw(im)
    filete(d, W // 2 - 420, W // 2 + 420, y + 44)
    d.text((W // 2, y + 82), legenda, font=fonte(ITALICO, 31), fill=CREME, anchor="mm")


def tela_cheia(nome, cx, cy, titulo, legenda):
    """Captura de mundo em tela cheia, com título sobre um degradê embaixo."""
    im = recorta(captura(nome), W, H, cx, cy)
    im = veu(im, TINTA, lambda x, y: 0.92 * max(0.0, y - 0.7) / 0.3)
    rodape(im, titulo, legenda, y=958)
    return moldura(im)


def galeria():
    os.makedirs(GAL, exist_ok=True)
    area = (90, 70, W - 90, 860)
    saidas = []

    # 1. o Pregão na vista de cartão-postal (sem interface); recorte 16:9 do meio
    saidas.append(("01_trading_floor", tela_cheia(
        "pregao_pc2", 0.5, 0.5, "THE IMPERIAL EXCHANGE",
        "A stock exchange for your empire, crowned with a golden dome while the books are open.")))
    # 2. em obra (Fase 1); o ícone de estado do jogo sobre a cúpula é coberto com a mata logo acima
    obra = captura("obra1")
    # o ícone ocupa x 1670–1736, y 242–304; a mata logo acima (y 198–242) é esticada para cobri-lo
    remendo = obra.crop((1662, 198, 1744, 242)).resize((82, 68), Image.LANCZOS)
    m = Image.new("L", remendo.size)
    ImageDraw.Draw(m).rectangle([4, 0, remendo.width - 5, remendo.height - 4], fill=255)
    obra.paste(remendo, (1662, 238), m.filter(ImageFilter.GaussianBlur(2)))
    obra = obra.crop((633, 170, 2766, 1370))
    saidas.append(("02_construction", tela_cheia_img(
        obra, "RISES IN THREE STAGES",
        "Scaffolding, cranes and stacked timber around the Brokerage Office and the Telegraph Room.")))
    # 3. o Pregão de perto
    saidas.append(("03_golden_dome", tela_cheia_img(
        captura("pregao1", (650, 175, 2783, 1375)), "THE TRADING FLOOR",
        "The finished exchange, unlocked with your Investors. The dome turns gold during an offer.")))
    # 4. setores
    saidas.append(("04_sectors", cartao(
        "CHOOSE YOUR SECTOR", "Railways, Mining and Plantations ride the market cycle. Treasury Bonds never move.",
        [(captura("setores", JANELA), area)])))
    # 5. preparação
    saidas.append(("05_preparation", cartao(
        "PREPARE YOUR VENTURE", "Deliver goods to raise market confidence, just like a World's Fair exhibition.",
        [(captura("prep", JANELA), area)])))
    # 6. faixas com especialistas
    saidas.append(("06_confidence", cartao(
        "CONFIDENCE PAYS", "Reach 300 or 400 market confidence and a themed specialist joins the dividend.",
        [(captura("fim", JANELA), area)])))
    # 7. retirada
    saidas.append(("07_collect", cartao(
        "COLLECT YOUR RETURN", "The books close, the dividend is paid and the specialist heads to your trading post.",
        [(captura("reveal", JANELA), area)])))
    # 8. especialistas: retratos + dica no jogo + aviso
    saidas.append(("08_specialists", especialistas()))
    # 9. ler o mercado: dica do menu + painel
    dica = captura("tip", (2030, 640, 2404, 1320))
    painel = captura("painel", (2985, 1020, 3428, 1418))
    aviso = captura("chegada1", (80, 120, 470, 256))
    saidas.append(("09_read_the_market", cartao(
        "READ THE MARKET", "Phase, time left, next-phase forecast and its confidence, one hover away.",
        [(dica, (240, 70, 900, 860)), (painel, (1000, 110, 1680, 560)), (aviso, (1000, 640, 1680, 840))],
        fundo=captura("tip"))))
    # 10. jornal
    saidas.append(("10_headlines", jornal()))

    for nome, im in saidas:
        im.save(os.path.join(GAL, nome + ".jpg"), quality=92)
    return saidas


def tela_cheia_img(im, titulo, legenda):
    im = recorta(im, W, H)
    im = veu(im, TINTA, lambda x, y: 0.92 * max(0.0, y - 0.7) / 0.3)
    rodape(im, titulo, legenda, y=958)
    return moldura(im)


NOMES_ESP = (("esp_fer_inc.png", "Railway Surveyor"), ("esp_fer_rar.png", "Chief Railway Engineer"),
             ("esp_min_inc.png", "Vein Prospector"), ("esp_min_rar.png", "Mining Geologist"),
             ("esp_pla_inc.png", "Travelling Agronomist"), ("esp_pla_rar.png", "Master Grower"))


def especialistas():
    dica = captura("esp", (2640, 740, 3428, 1420))
    im = cartao("SIX THEMED SPECIALISTS",
                "Uncommon at 300 confidence, rare at 400. Equip them in the Trade Union.",
                [(dica, (1240, 70, 1830, 860))], fundo=captura("esp"))
    rgba = im.convert("RGBA")
    d = ImageDraw.Draw(rgba)
    for i, (arq, nome) in enumerate(NOMES_ESP):
        col, lin = i % 3, i // 3
        x, y = 140 + col * 345, 90 + lin * 390
        rgba.alpha_composite(medalhao(sem_fundo(arq), 250, fundo=(46, 40, 60)), (x + 20, y))
        raro = arq.endswith("rar.png")
        d.text((x + 145, y + 288), nome, font=fonte(TITULO, 25), fill=CREME, anchor="mm")
        d.text((x + 145, y + 322), "RARE" if raro else "UNCOMMON", font=fonte(CAIXA, 19),
               fill=OURO if raro else (170, 190, 205), anchor="mm")
    return rgba.convert("RGB")


def jornal():
    fundo = Image.open(os.path.join(FONTES, "especial_panico.png")).convert("RGB")
    pecas = [(Image.open(os.path.join(FONTES, n)).convert("RGB"), caixa) for n, caixa in (
        ("jornal_euf_fer.png", (110, 90, 640, 520)),
        ("especial_panico.png", (690, 70, 1230, 540)),
        ("jornal_pan_min.png", (1280, 90, 1810, 520)),
        ("jornal_euf_pla.png", (400, 560, 930, 860)),
        ("especial_fairweather.png", (990, 560, 1520, 860)))]
    return cartao("BOOMS AND PANICS MAKE THE HEADLINES",
                  "The Commercial Bulletin, newspaper articles and special editions follow every turn of the market.",
                  pecas, fundo=fundo)


if __name__ == "__main__":
    capa()
    for nome, _ in galeria():
        print(nome)
    print("ok:", PUB)
