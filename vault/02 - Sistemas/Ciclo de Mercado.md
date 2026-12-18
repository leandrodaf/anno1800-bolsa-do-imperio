---
tipo: sistema
status: rascunho
atualizado: 2026-12-17
tags: [sistema, mercado, núcleo]
---

# 📈 Ciclo de Mercado

← [[00 - Home]] · [[Fluxo da Informação]]

## Ideia
Um estado global da economia que muda em **intervalos irregulares**. Cada fase traz modificadores e afeta o retorno do capital investido.

## Base vanilla
O cenário **Pride & Peddlers** (DLC New World Rising) já tem exatamente isso:
- situação do mercado muda em intervalos irregulares;
- eventos dão modificadores a produção, população e comércio;
- o jogador recebe uma **previsão** do próximo evento;
- as tendências são parcialmente aleatórias e dependem do progresso.

O cenário *Seasons of Silver* tem um elemento de interface no canto superior direito mostrando estação atual, duração e buffs.

Esses cenários servem de **modelo**, não de peça: o sistema deles (`Season`) só liga por tipo de cenário. → [[Achados nos Arquivos do Jogo#1. Mercado do Pride & Peddlers]]

## Como é montado
> ✅ **Decisão D12 (2026-12-17):** o ciclo é recriado no modo livre.
> 🧪 **Testado na sonda B (17/12/2026):** marcas, contadores, tique e temporizadores continuam de onde pararam depois de salvar, fechar o jogo e carregar (T3). → [[Questões Técnicas em Aberto#Resultado das sondas B e C]]

- **Fase atual:** uma marca por fase, só uma ligada por vez.
- **Duração irregular:** ao entrar na fase, um sorteio grava 20, 35 ou 50 ⚠️ num contador de minutos. Um tique por minuto desconta. Em zero, troca de fase.
- **Próxima fase:** sorteada já na entrada e guardada.
- **Previsão:** sorteio com a precisão da era. Acertou: publica a manchete verdadeira. Errou: publica outra. → [[Precisão da Previsão]]
- **Bolha → Pânico:** chance por minuto enquanto durar a Bolha.
- **Progresso:** conjuntos diferentes de fases conforme a camada de população.
- Perde-se o indicador de estação no canto da tela; fica o tooltip da Bolsa.

Duas regras de montagem que saíram do teste:
- **Armar o fim de fase com atraso.** Um gatilho registrado no mesmo instante em que o contador é somado ainda lê o valor antigo e dispara na hora. O gatilho de fim de fase só pode ser armado alguns segundos depois da troca (no teste, 12).
- **Nenhum contador passa de 100.000.** O contador de minutos fica longe disso; valores em moedas precisam ser contados em milhares.

Detalhe técnico em [[Propostas para as Lacunas#5. Como montar o ciclo]] e [[Mods Open Source de Referência#Ciclo global por timer]].

## Fases
> ✅ **Decisão D11 (2026-12-17):** o ciclo atinge em três níveis. Sem Bolsa, nada. Com a Bolsa construída, efeito leve. Com oferta aberta, ganho ou perda sobre o aporte.

| Fase | Com oferta aberta | Só com a Bolsa construída | Duração |
|---|---|---|---|
| 🌤️ **Calmaria** | retorno base | nada | longa |
| 🚀 **Euforia** (setorial) | bônus no setor | leve: procura maior por um bem do setor | média |
| 🫧 **Bolha** | bônus alto, com risco de virar Pânico | leve: atratividade em alta | curta |
| 💥 **Pânico** | perda sobre o aporte | leve: "Investidores insatisfeitos" | curta |
| 🛠️ **Recuperação** | retorno abaixo do normal | nada | média |

Quem não construiu a Bolsa não sente nenhuma fase.

Limites do efeito leve ⚠️:
- dura no máximo a fase, com teto de 10 minutos;
- tamanho pequeno, da ordem de 5%;
- vem como efeito de artigo de jornal, com ícone e duração, que o jogo já tem;
- positivo e negativo se equilibram ao longo do ciclo: só ter a Bolsa não dá lucro nem prejuízo.

⚠️ números e durações são rascunho.

## Regras
- **Bolha sempre pode virar Pânico.** Quanto mais tempo em Bolha, maior a chance.
- **Pânico machuca quem está investido** e só respinga em quem tem a Bolsa ([[Regras Anti-Tédio]] regra 1).
- **Euforias são setoriais:** ferrovias, gás, ouro, café… ligadas a [[Catálogo de Empreendimentos]].
- A sequência não é totalmente aleatória: depende do progresso do jogador (mais indústria → mais euforias industriais).

## O que o jogador pode fazer em cada fase
- **Antes** (com previsão): abrir ou não uma oferta, e em qual setor. O aporte fica preso até o fechamento ([[Ofertas da Bolsa]]).
- **Durante:** nada obrigatório. Na [[Era 4 - Pregão]], uma ação opcional por fase.
- **Depois:** colher o resultado.

## Ligações
- [[Eventos de Mercado]] (catálogo)
- [[Precisão da Previsão]]
- [[Manchetes de Jornal]]
