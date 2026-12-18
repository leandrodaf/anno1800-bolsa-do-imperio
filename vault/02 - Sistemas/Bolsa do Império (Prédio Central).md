---
tipo: sistema
status: rascunho
tags: [sistema, prédio, monumento]
depende_de: ["[[Fluxo da Informação]]"]
---

# 🏛️ Bolsa do Império (Prédio Central)

← [[00 - Home]] · Mapa: [[Mapa - Visão Geral.canvas|geral]]

## Papel
O **ponto único** onde o jogador:
1. vê a situação do [[Ciclo de Mercado]] (via tooltip);
2. libera as fontes de informação de cada era ([[Fluxo da Informação]]);
3. abre [[Ofertas da Bolsa]] (os [[Empreendimentos]]).

Não é uma tela nova: é um **monumento modular**, como os que o jogo já tem.

> ✅ **Decisão D7 (2026-12-17):** o prédio hospeda as [[Ofertas da Bolsa]], pelo painel de eventos de monumento. Cada fase destrava um tamanho de oferta (decisões D9 e D15). O teste T2 passou na sonda A: uma fase que não é a final hospeda ofertas.

## Modelo vanilla que imitamos
- **Instituto de Pesquisa** (Land of Lions): monumento de 3 fases, construído uma vez por jogador, no Velho Mundo ou em Cape Trelawney.
- **Docklands**: monumento modular, com módulos que adicionam funções.
→ [[Sistemas Vanilla Reaproveitados]]

## Fases do prédio (uma por era)
| Fase | Nome | Liberada com | O que adiciona |
|---|---|---|---|
| 0 | — | — | Nada. [[Era 1 - Boatos]] funciona sem prédio. |
| 1 | **Escritório de Corretagem** | Artesãos ⚠️ número a definir | [[Era 2 - Boletim Comercial]] · ofertas pequenas |
| 2 | **Sala do Telégrafo** | Engenheiros + eletricidade | [[Era 3 - Telégrafo]] · ofertas médias |
| 3 | **Pregão** | Investidores | [[Era 4 - Pregão]] · ofertas grandes |
| + | Módulo "Gabinete de Análise" | Pesquisa no Instituto (Estudiosos) | [[Era 5 - Análise]] |

> ✅ **Decisão D27 (2026-12-17):** cada fase declara as categorias de oferta da sua era. É assim que o tamanho de oferta é liberado, não por trava.
> ✅ **Decisão D28 (2026-12-17):** as fases são uma cadeia do mesmo prédio, todas com a tela de ofertas. A passagem de fase é a melhoria do jogo (ferramenta "Melhorar" da barra de construção, ou o atalho U); as ofertas seguem disponíveis e a oferta em andamento passa para a fase seguinte.
> 🧪 **Testado na terceira rodada da sonda A:** a fase seguinte travada segura a melhoria até um gatilho destravar (é assim que "Liberada com" funciona), a passagem pode cobrar materiais e mão de obra, e o jogo avisa quando a fase fica pronta. → [[Questões Técnicas em Aberto#Resultado da sonda A]]

> 💡 O prédio **cresce visualmente** a cada fase: de um escritório estreito com placa pintada até um salão de mármore com fita de cotações.

## Visual e crédito
> ✅ **Decisão D18 (2026-12-17):** a Fase 3 (Pregão) usa o modelo do mod "Bourse – Stock Exchange", do **jje1000**. O Leandro falou com o autor, que autorizou o uso desde que seja feita a referência a ele.

- **Crédito obrigatório:** citar o jje1000 e a Bourse na página do mod, no arquivo de créditos e na descrição do prédio.
- **Empacotamento (decisão D23):** usamos só os modelos 3D da Bourse (malha, texturas e arquivos do modelo), copiados para o nosso mod. Nenhum código dela: definição do prédio, efeitos, textos e ícone são nossos. O mod dele está no Nexus (id 346), sem repositório público.
- **Convivência:** quem tiver a Bourse instalada terá dois prédios parecidos, sem conflito entre os mods. Dar ao nosso um ícone próprio e, se o autor concordar, uma variação de cor ⚠️.
- **Fases 1 e 2 (decisão D22):** no protótipo, as três fases usam as etapas do Tribunal da campanha (jogo base, 11 × 9, quatro modelos por etapa). Na v1, as Fases 1 e 2 são montagens de peças do jogo base no terreno da Bourse.
- **Falta medir:** a área da Bourse em quadrados, porque as três fases ocupam o mesmo terreno. Está no arquivo `.ifo` do modelo.
- Detalhes e rascunho da mensagem ao autor: [[Sugestões para as Pendências#P16. Modelo da Bourse: incluir ou exigir]].

## O tooltip é o "painel"
> 🧪 **Testado na sonda C (17/12/2026):** o texto que lê marcas e contadores funciona no **tooltip do menu de construção**, no **título do painel do prédio** e no **jornal**. Não funciona no botão "Abrir ofertas" nem na tela de ofertas. O jogo não tem tooltip ao passar o mouse sobre um prédio no mapa (testado: só realça o contorno). → [[Questões Técnicas em Aberto#Resultado das sondas B e C]]
> 💡 Sugestão do Claude, ainda não decidida: pôr a fase do mercado no próprio título do painel ("Bolsa do Império · Euforia das Ferrovias"), que o jogador vê ao selecionar o prédio.

O conteúdo previsto (a partir da Fase 2):
```
BOLSA DO IMPÉRIO — Sala do Telégrafo
Mercado agora: CALMARIA (≈ 14 min restantes)
Próxima fase prevista: EUFORIA DAS FERROVIAS
Confiança da previsão: 85%
Seu capital aplicado: 420.000 · Retorno no último ciclo: +6%
```
- "Capital aplicado" precisa ser contado em milhares: um contador não passa de 100.000 (T7).
- "Tempo restante" e a faixa "curta / média / longa" saem do contador de minutos, com um mapa de número para texto (testado).
⚠️ exemplo ilustrativo. Viabilidade: flags e contadores são legíveis pelo tooltip ([[Questões Técnicas em Aberto#Tooltips dinâmicos]]). O tempo restante viria de um contador de minutos ([[Propostas para as Lacunas#7. Tempo restante no tooltip]]).

## Ligações
- [[Fluxo da Informação]]
- [[Precisão da Previsão]]
- [[Personagens]] (quem "trabalha" no prédio)
