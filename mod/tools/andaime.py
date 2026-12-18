#!/usr/bin/env python3
"""Prédio em obra (v1.0, D35): monta as configurações das Fases 1 e 2 da Bolsa.

Cada configuração é a da Bourse (jje1000) como está, mais peças do jogo base em volta: os painéis de andaime e
os guindastes da obra da Feira Mundial e pilhas de material. Os arquivos da Bourse não mudam; o .ifo e o .fc de
cada configuração nova são cópias dos originais com outro nome (o jogo procura os dois pelo nome do .cfg).

Medidas (em quadrados do mapa, já com o giro do modelo): a Bourse é um L, ala A x −4..3 × z −3..0, ala B
x 0..3 × z 0..4; paredes até y 2,7; cúpula em (1,3; −1,4), topo 5,3. Os painéis da Feira são planos:
  scaffold_01: espessura em x (−5,65..−4,68), z −2,0..4,4, y −3,2..2,75 (o guindaste da Feira fica em cima, y 2,7)
  scaffold_02: espessura em x (≈5,94), z −3,7..2,5, y −0,7..3,6
  scaffold_03: espessura em z (≈−4,82), x −3,4..3,1, y −0,8..3,5
Medidas tiradas dos vértices dos .rdm (ver o vault, Plano da v1.0).

Uso: python3 tools/andaime.py   (grava em mod/arte/andaime/; o gera_mod.py copia para o mod)
"""
import os
import re

AQUI = os.path.dirname(os.path.abspath(__file__))
BOURSE = os.path.join(AQUI, "..", "arte", "bourse", "data", "moddinggraphics_16", "buildings", "public", "bourse")
DESTINO_REL = "data/imperial_exchange/graphics"
DESTINO = os.path.join(AQUI, "..", "arte", "andaime", *DESTINO_REL.split("/"))
FEIRA = "data\\graphics\\buildings\\public\\monument_01\\monument_01_01\\"

# Material dos andaimes da Feira (copiado do estágio 1 da Feira Mundial, jogo base)
MATERIAL_ANDAIME = """<Materials><Config><ConfigType>MATERIAL</ConfigType>
<Name>01_monument_no_alt</Name>
<ShaderID>8</ShaderID>
<VertexFormat>P4h_N4b_G4b_B4b_T2h</VertexFormat>
<NumBonesPerVertex>0</NumBonesPerVertex>
<METALLIC_TEX_ENABLED>1</METALLIC_TEX_ENABLED>
<cModelMetallicTex>data/graphics/buildings/public/monument_01/monument_01_04/maps/monument_01_04_metal.psd</cModelMetallicTex>
<cUseTerrainTinting>0</cUseTerrainTinting>
<SEPARATE_AO_TEXTURE>0</SEPARATE_AO_TEXTURE>
<cSeparateAOTex>data/graphics/effects/default_model_mask.png</cSeparateAOTex>
<Common>Common</Common>
<DIFFUSE_ENABLED>1</DIFFUSE_ENABLED>
<cModelDiffTex>data/graphics/buildings/public/monument_01/monument_01_04/maps/monument_01_04_diff.psd</cModelDiffTex>
<NORMAL_ENABLED>1</NORMAL_ENABLED>
<cModelNormalTex>data/graphics/buildings/public/monument_01/monument_01_04/maps/monument_01_04_norm.psd</cModelNormalTex>
<cDiffuseColor.r>1.000000</cDiffuseColor.r>
<cDiffuseColor.g>1.000000</cDiffuseColor.g>
<cDiffuseColor.b>1.000000</cDiffuseColor.b>
<cTexScrollSpeed>0.000000</cTexScrollSpeed>
<DYE_MASK_ENABLED>0</DYE_MASK_ENABLED>
<HEIGHT_MAP_ENABLED>0</HEIGHT_MAP_ENABLED>
<cParallaxScale>1.000000</cParallaxScale>
<PARALLAX_MAPPING_ENABLED>1</PARALLAX_MAPPING_ENABLED>
<SELF_SHADOWING_ENABLED>0</SELF_SHADOWING_ENABLED>
<WATER_CUTOUT_ENABLED>0</WATER_CUTOUT_ENABLED>
<TerrainAdaption>TerrainAdaption</TerrainAdaption>
<ADJUST_TO_TERRAIN_HEIGHT>0</ADJUST_TO_TERRAIN_HEIGHT>
<VERTEX_COLORED_TERRAIN_ADAPTION>0</VERTEX_COLORED_TERRAIN_ADAPTION>
<ABSOLUTE_TERRAIN_ADAPTION>0</ABSOLUTE_TERRAIN_ADAPTION>
<Environment>Environment</Environment>
<cUseLocalEnvironmentBox>1</cUseLocalEnvironmentBox>
<cEnvironmentBoundingBox.x>0.000000</cEnvironmentBoundingBox.x>
<cEnvironmentBoundingBox.y>0.000000</cEnvironmentBoundingBox.y>
<cEnvironmentBoundingBox.z>0.000000</cEnvironmentBoundingBox.z>
<cEnvironmentBoundingBox.w>1.000000</cEnvironmentBoundingBox.w>
<Glow>Glow</Glow>
<GLOW_ENABLED>0</GLOW_ENABLED>
<cEmissiveColor.r>2.000000</cEmissiveColor.r>
<cEmissiveColor.g>2.000000</cEmissiveColor.g>
<cEmissiveColor.b>2.000000</cEmissiveColor.b>
<NIGHT_GLOW_ENABLED>0</NIGHT_GLOW_ENABLED>
<WindRipples></WindRipples>
<WIND_RIPPLES_ENABLED>0</WIND_RIPPLES_ENABLED>
<cWindRippleTiling>0.200000</cWindRippleTiling>
<cWindRippleSpeed>1.000000</cWindRippleSpeed>
<cWindRippleNormalIntensity>0.200000</cWindRippleNormalIntensity>
<cWindRippleMeshIntensity>0.200000</cWindRippleMeshIntensity>
<DisableReviveDistance>0</DisableReviveDistance>
</Config>
</Materials>"""


def transforma(x, y, z, escala=1.0, giro=None):
    rx, ry, rz, rw = giro or (0.0, 0.0, 0.0, 1.0)
    return (f"<Transformer><Config><ConfigType>ORIENTATION_TRANSFORM</ConfigType><Conditions>0</Conditions>"
            f"<Position.x>{x:.6f}</Position.x><Position.y>{y:.6f}</Position.y><Position.z>{z:.6f}</Position.z>"
            f"<Rotation.x>{rx:.6f}</Rotation.x><Rotation.y>{ry:.6f}</Rotation.y><Rotation.z>{rz:.6f}</Rotation.z>"
            f"<Rotation.w>{rw:.6f}</Rotation.w><Scale>{escala:.6f}</Scale></Config></Transformer>")


def andaime(peca, x, y, z, escala, giro=None):
    return (f"<Config><ConfigType>MODEL</ConfigType>{transforma(x, y, z, escala, giro)}{MATERIAL_ANDAIME}"
            f"<Name></Name><FileName>{FEIRA}rdm\\{peca}_lod0.rdm</FileName></Config>\n")


def guindaste(x, y, z, var="monument_crane_01", giro=None):
    return (f"<Config><ConfigType>FILE</ConfigType>{transforma(x, y, z, giro=giro)}"
            f"<Name></Name><FileName>{FEIRA}{var}.cfg</FileName><AdaptTerrainHeight>0</AdaptTerrainHeight></Config>\n")


def prop(arquivo, x, z, y=0.0, giro=None, esc=(1.0, 1.0, 1.0)):
    rx, ry, rz, rw = giro or (0.0, 0.0, 0.0, 1.0)
    nome = os.path.splitext(os.path.basename(arquivo.replace("\\", "/")))[0]
    return (f"<Config><ConfigType>PROP</ConfigType><Flags>1</Flags><FileName>{arquivo}</FileName><Name>{nome}</Name>"
            f"<Position.x>{x:.6f}</Position.x><Position.y>{y:.6f}</Position.y><Position.z>{z:.6f}</Position.z>"
            f"<Rotation.x>{rx:.6f}</Rotation.x><Rotation.y>{ry:.6f}</Rotation.y><Rotation.z>{rz:.6f}</Rotation.z>"
            f"<Rotation.w>{rw:.6f}</Rotation.w><Scale.x>{esc[0]:.6f}</Scale.x><Scale.y>{esc[1]:.6f}</Scale.y>"
            f"<Scale.z>{esc[2]:.6f}</Scale.z></Config>\n")


GIRO_90 = (0.0, 0.707107, 0.0, 0.707107)
GIRO_180 = (0.0, 1.0, 0.0, 0.0)
P = "data\\graphics\\props\\"

# O terreno da Bourse é um L (x −4..4 × z −4..1, mais x −1..4 × z 1..4). O prédio também: a entrada fica no canto de
# dentro, em (−1, 1), virada para a câmera padrão, entre a frente da ala oeste (face z = 1, x −4..−1) e a frente da
# ala sul (face x = −1, z 1..4). Visto no jogo (Sonda, v1.0): o que fica rente à parede some dentro dela, então cada
# painel sai uns 0,4 da face. Escala uniforme: o painel encolhe por inteiro.
#   scaffold_01: face para −x, espessura x −5,64..−4,68, z −2,03..4,39, y −3,19..2,75
#   scaffold_03: face para −z (girado 180°: +z), x −3,35..3,08, z −5,13..−4,53, y −0,81..3,53
OESTE = lambda: andaime("scaffold_01", -0.75, 0.9, -1.8, 0.65)                 # noqa: E731  x −4,42..−3,79, z −3,1..1,1
SUL = lambda: andaime("scaffold_03", 1.75, 0.5, 1.30, 0.6, GIRO_180)            # noqa: E731  x −0,1..3,8, z 4,0..4,4
ALA_OESTE = lambda: andaime("scaffold_03", -2.81, 0.4, -0.9, 0.42, GIRO_180)    # noqa: E731  x −4,1..−1,4, z 1,0..1,25
ALA_SUL = lambda: andaime("scaffold_01", 0.9, 1.4, 2.4, 0.4)                    # noqa: E731  x −1,36..−0,97, z 1,6..4,2
CUPULA = lambda: andaime("scaffold_01", 5.17 * 0.5, 2.55 + 3.19 * 0.5, -1.4 - 1.18 * 0.5, 0.5)  # noqa: E731
NORTE = lambda: andaime("scaffold_03", -0.5 + 0.13 * 0.95, -0.3 + 0.8 * 0.95, -3.35 + 4.82 * 0.95, 0.95)  # noqa: E731
LESTE = lambda: andaime("scaffold_02", 3.35 - 5.94, -0.3 + 0.73, 0.5 + 0.6, 1.0)  # noqa: E731


def material(*itens):
    return "".join(prop(P + f, x, z, giro=g) for f, x, z, g in itens)


PATIO = (("storage\\wood_plank_01.prp", -3.55, 1.9, GIRO_90), ("storage\\wooden_box_pile_01.prp", -3.5, 2.8, None),
         ("storage\\barrel_pile_small_04.prp", -2.9, 3.55, None), ("storage\\wood_plank_02.prp", -1.9, 3.7, None),
         ("storage\\rope_pile_01.prp", -3.75, 3.7, None), ("lamps\\lantern_01.prp", -1.3, 3.6, None))
FUNDOS = (("storage\\steel_beam_01.prp", -3.0, -3.75, None), ("storage\\steel_beam_02.prp", -1.4, -3.8, None),
          ("storage\\large_wooden_box_02.prp", 3.5, -3.6, None), ("storage\\wood_plank_01.prp", 1.6, -3.8, None))


def pecas_fase1():
    """Obra cheia: andaime nas quatro fachadas e na cúpula, dois guindastes, material no pátio da entrada e nos fundos."""
    modelos = ALA_OESTE() + ALA_SUL() + OESTE() + SUL() + CUPULA() + NORTE() + LESTE()
    arquivos = guindaste(-3.0, 2.7, -1.6) + guindaste(2.2, 2.7, 2.6, "monument_crane_02")
    return modelos, arquivos, material(*PATIO, *FUNDOS)


def pecas_fase2():
    """Acabamento: a cúpula, a frente da ala sul e a fachada sul ainda com andaime, um guindaste, pouco material."""
    modelos = ALA_SUL() + SUL() + CUPULA()
    arquivos = guindaste(-3.0, 2.7, -1.6)
    return modelos, arquivos, material(*PATIO[:3], *FUNDOS[:1])


def monta(origem, pecas):
    s = open(origem, encoding="utf-8").read()
    modelos, arquivos, props = pecas
    # caixa de visibilidade maior, para o jogo não sumir com os andaimes nas bordas da tela
    for k, v in (("Center.x", 0.0), ("Center.y", 3.0), ("Center.z", 0.0), ("Extent.x", 5.0), ("Extent.y", 4.5),
                 ("Extent.z", 5.0), ("Radius", 8.5)):
        s = re.sub(rf"(<{re.escape(k)}>)[-\d.]+(</{re.escape(k)}>)", rf"\g<1>{v:.6f}\g<2>", s, count=1)
    s = s.replace("\t</Models>", modelos + "\t</Models>", 1)
    s = s.replace("\t</Files>", arquivos + "\t</Files>", 1)
    novo = ("<Config><ConfigType>PROPCONTAINER</ConfigType><VariationEnabled>0</VariationEnabled>"
            "<VariationProbability>100</VariationProbability>" + transforma(0, 0, 0)
            + "<Name>imperial_exchange_obra</Name><Props>\n" + props + "</Props></Config>\n")
    s = s.replace("\t</PropContainers>", novo + "\t</PropContainers>", 1)
    for marca in ("</Models>", "</Files>", "</PropContainers>"):
        assert s.count(marca) == 1
    return s


def main():
    os.makedirs(DESTINO, exist_ok=True)
    feitos = []
    for fase, pecas in (("fase1", pecas_fase1()), ("fase2", pecas_fase2())):
        for base in ("bourse", "bourseV2"):
            nome = f"{base}_{fase}"
            texto = monta(os.path.join(BOURSE, base + ".cfg"), pecas)
            with open(os.path.join(DESTINO, nome + ".cfg"), "w", encoding="utf-8", newline="\r\n") as f:
                f.write(texto.replace("\r\n", "\n"))
            for ext in (".ifo", ".fc"):
                with open(os.path.join(BOURSE, base + ext), "rb") as a, open(os.path.join(DESTINO, nome + ext), "wb") as b:
                    b.write(a.read())
            feitos.append(f"{DESTINO_REL}/{nome}.cfg")
    print("\n".join(feitos))


if __name__ == "__main__":
    main()
