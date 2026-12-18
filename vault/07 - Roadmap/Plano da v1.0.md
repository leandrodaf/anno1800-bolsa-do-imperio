---
tipo: plano
status: quase pronta
tags: [roadmap, v1.0]
---

# Plano da v1.0: lançamento

Escrito em 17/12/2026, depois do teste da v0.3. A v1.0 é a [[Roadmap#Fase 5 — Lançamento (v1.0)|Fase 5 do Roadmap]]. O código continua em `mod/`; o material de publicação fica em `mod/publicacao/`.

## O que entra
| Pacote | O quê |
|---|---|
| A. Dificuldade pela receita (D14) | A perda no Pânico e o bônus da Euforia mudam com a receita da partida (farta, média, escassa). O jogo deixa ler a opção (`DifficultyRevenue`) |
| B. Créditos | Arquivo de créditos no mod (copiado pelo gerador) e seção na página, com o crédito ao jje1000 (D18) e a declaração das artes feitas com IA (D33) |
| C. Página de publicação | Inglês na frente, seção em português (D19), título "Imperial Exchange (Bolsa do Império)" (D20), imagem de capa e lista de problemas conhecidos |
| D. Compatibilidade | Revisão das alterações em assets do jogo base; nada de substituir o que outros mods também mexem |
| E. Versão normal no jogo | Carregar a partida de teste com a versão normal: tempos reais, valores reais, dificuldade da partida |
| F. Pacote final | Versão 1.0.0, validador sem erros, zip pronto para o mod.io |
| G. Prédio e artes (D33) | Modelo da Bourse nas três fases, com a cúpula dourada durante uma oferta; telas, jornal, obra, ícones e retrato próprios, gerados no estilo do jogo |
| H. Prédio em obra (D35) | Andaimes, guindastes e material de obra do jogo base em volta da Bourse nas Fases 1 e 2 |
| I. Especialistas (D36) | Seis especialistas temáticos nas faixas de confiança 300 e 400 das ofertas de setor |

## Dificuldade (D14)
Números da [[Precisão da Previsão#Dificuldade (opção de receita da partida)|tabela de dificuldade]] ⚠️, em % do aporte, somados ao retorno base (+8%):
| Receita | Euforia, Era 2 | Era 3 | Era 4 | Pânico |
|---|---|---|---|---|
| Farta | +18% | +7% | +4% | −28% (fica em −20%) |
| Média | +20% | +7% | +2% | −38% (fica em −30%) |
| Escassa | +23% | +6% | 0% | −48% (fica em −40%) |

A Calmaria e o fechamento fora do setor pagam o retorno base nas três receitas. Por isso a média da farta fica um pouco abaixo do alvo de +10% e a da escassa um pouco acima de +6% ⚠️. Ajustar o retorno base por receita pediria uma oferta por receita.

Montagem: três marcas de receita, ligadas no início da partida por gatilhos com `ConditionCorporationDifficulty`. Cada pagamento da Euforia e do Pânico ganha uma versão por receita.

## Fica fora da v1.0
- **Prédio que cresce por fase:** feito pela D35 (andaimes nas Fases 1 e 2, modelo do jje1000 intocado).
- **Boatos da Era 1 (D10):** pedem que o ciclo rode antes de existir a Bolsa. Ficam para a v1.1.
- **Alemão:** só com tradutor.
- **Publicar no mod.io:** fica pronto para publicar; a publicação é feita só com a aprovação do Leandro.

## Antes de publicar
- Faixa de GUIDs ainda não aceita ([pull request 179](https://github.com/anno-mods/GuidRanges/pull/179)). O mod.io modera pelas faixas registradas.
- Efeito leve das fases não verificado no jogo.

## Artes e interface (G, D33)
Tudo em `mod/arte/`: as fontes geradas (`fontes/`), os DDS convertidos por `mod/tools/arte.py` (`dds/`) e o modelo da Bourse copiado sem alteração (`bourse/`). O gerador copia as duas pastas para o mod.

| Onde aparece | O que é |
|---|---|
| Telas da oferta | Cena de cada setor (tamanho e andamento), preparação com desbotado à direita, escolha do setor, retirada do retorno (`BackgroundReward`, no lugar da Feira Mundial) |
| Cartões de categoria | Recorte da cena do setor |
| Jornal | Gravuras da Calmaria, da Euforia e do Pânico por setor, e das edições especiais (Pânico e banco Fairweather) |
| Construção | Planta, duas fases (planejada e em obra) e prédio pronto, como a Feira Mundial |
| Ícones | Prédio, setores (objeto do setor com certificado), efeitos da Euforia e do Pânico, linha de previsão do tooltip (telégrafo) |
| Notificações | Retrato do Sr. Whitcombe nos avisos dele; símbolos próprios na Euforia, no Pânico e no fechamento |
| mod.io | Capa 16:9 (`mod/tools/capa.py`, título com fonte de verdade) e galeria de capturas em `mod/publicacao/galeria/` |

**GUIDs:** os pagamentos foram para G(1400)–G(1498). As faixas G(1260)–G(1358) ficam aposentadas, porque o save guarda cada gatilho com as ações de quando ele nasceu (ver [[Boas Práticas de Modding#Aprendido na v1.0 (testado no jogo)]]).

## Prédio em obra (D35)
`mod/tools/andaime.py` lê os `.cfg` da Bourse (`bourse.cfg` e `bourseV2.cfg`, a variação da cúpula dourada) e grava `bourse_fase1/2.cfg` e `bourseV2_fase1/2.cfg` em `mod/arte/andaime/`. O gerador põe esses arquivos nas variações das Fases 1 e 2; a Fase 3 usa o modelo original.

| Peça | De onde vem |
|---|---|
| Andaimes | Painéis da obra da Feira Mundial (`monument_01_01/rdm/scaffold_0x_lod0.rdm`, material copiado do `m01.cfg`) |
| Guindastes | `monument_crane_01.cfg` e `monument_crane_02.cfg` |
| Material de obra | Tábuas, caixas, barris, cordas, lanterna e vigas de aço (props do jogo base) |

O terreno da Bourse é um L (x −4..4 × z −4..1, mais x −1..4 × z 1..4), com a entrada no canto de dentro. As faces da frente para a câmera padrão são a ala oeste (z = 1) e a ala sul (x = −1); é nelas que ficam os andaimes que aparecem. Fase 1: sete painéis (incluindo a cúpula), dois guindastes, pátio e fundos com material. Fase 2: três painéis, um guindaste, parte do material.

## Especialistas (D36)
| Setor | Faixa 300 (incomum) | Faixa 400 (raro) |
|---|---|---|
| Ferrovias | Agrimensor Ferroviário | Engenheira-Chefe Ferroviária |
| Mineração | Prospectora de Veios | Geólogo de Minas |
| Plantações | Agrônomo Itinerante | Mestra Cultivadora |

Equipam no Sindicato e agem nos mesmos prédios do efeito leve da Euforia do setor (produtividade e, no raro, manutenção menor), com atributos de expedição. A faixa paga o dinheiro dela e uma carta (produto `Meta` invisível, com o retrato do especialista); um gatilho que se repete troca a carta pelo item num entreposto do Velho Mundo e avisa: "Chegou a um dos seus entrepostos, cortesia da Bolsa: …". O Tesouro não dá especialista.

**GUIDs:** especialistas G(1140)–G(1145), prêmios G(1150)–G(1167), cartas G(1177)–G(1182), gatilhos G(1183)–G(1188), avisos G(1189)–G(1194). G(1170)–G(1176) ficaram vagos (pools e prêmio de diagnóstico, que não funcionaram).

## Teste no jogo (17/12/2026, versão rápida, Sonda Bolsa 6)
- A Bourse aparece no mapa, com a cúpula dourada durante uma oferta. Ícone no menu, no painel e nos cartões.
- Todas as telas da oferta mostram as artes novas, inclusive a retirada do retorno. "Retorno do capital" e "Maior retorno" ganharam o cifrão.
- Pagamento por receita: a Casa Exportadora de Café (P) fechou no Pânico das Plantações com perda de 1.400 moedas, o valor exato da receita farta. O erro anterior (setor e valor trocados) era o save misturando gatilhos da v0.3 com os novos GUIDs.
- O ícone de telégrafo aparece no tooltip, o que confirma os assets de ícone próprios. Nas notificações, o save de teste continua com o ícone antigo pelo mesmo motivo dos pagamentos; numa partida nova, os ícones novos valem.
- Não verificado: imagens de obra (o prédio de teste já está pronto), efeito leve.

## Teste no jogo (17/12/2026, noite)
- **Andaimes (partida nova "Mario Mellingos", versão rápida):** na Fase 1, a planta e o prédio assentado mostram andaimes na cúpula e nas fachadas da frente, guindaste no telhado e material no pátio. Log do carregador sem erros. A Fase 2 não foi vista no jogo.
- **Especialistas (Sonda Bolsa 6, versão rápida, com o Tesouro dando especialista só para o teste):** as dicas e a tela de fim mostram os retratos nas faixas 300 e 400. A retirada da faixa 400 mostra o dinheiro e a carta; logo depois o Boletim avisou a chegada e a Engenheira-Chefe Ferroviária apareceu nos itens do entreposto, com efeito, atributos e texto completos.
- **Versão normal (partida nova "Sonda Bolsa 8", dificuldade Normal):** carregou sem erros no log do carregador; a Bolsa fica escondida até os Artesãos, como previsto.

## Estado
| Pacote | Estado |
|---|---|
| A, B, C, G, H, I | prontos |
| D | sem mudanças em assets do jogo base além do necessário |
| E | carregada numa partida nova, sem erros |
| F | build 1.0.0 validado; release v1.0.0 no GitHub; mod criado no mod.io (privado, galeria pronta); falta o arquivo, que sai pelo Action quando o token do mod.io estiver salvo (D37) |

## Publicação (D37, 18/12/2026)
- **GitHub:** repositório público `leandrodaf/anno1800-bolsa-do-imperio`, com `CREDITOS.md` e README. Fora do git: builds, DDS, zip, capturas cruas e saves pessoais.
- **Build automático:** `.github/workflows/build.yml` gera as artes e o mod de um clone limpo, confere com `mod/tools/empacota.py` e monta o zip (reproduzível: mesmo hash local e na nuvem).
- **Release:** uma tag `v*` cria a release do GitHub com o zip e as notas de `mod/publicacao/notas/<tag>.md`.
- **mod.io:** o job `modio` envia o zip da release como arquivo ativo (`mod/tools/modio.py`, API REST, mod 6601332, jogo 4169). O token fica no segredo `MODIO_TOKEN` do environment `mod.io`, que só tags `v*` e execuções manuais na `main` leem.
- **Versão nova:** mudar `VERSAO` em `gera_mod.py`, escrever as notas, commit, `git tag -a vX.Y.Z` e push. O resto é automático.

