---
tipo: propostas
status: vivo
data: 2026-12-17
tags: [propostas, design, lacunas]
---

# 🧩 Propostas para as Lacunas

← [[00 - Home]] · [[Registro de Decisões]] · [[Questões Técnicas em Aberto]]

Lacunas encontradas na revisão do vault em 17/12/2026, com a proposta de cada uma e o que foi decidido. Base: [[Achados nos Arquivos do Jogo]] e [[Mods Open Source de Referência]].

> ✅ **Situação em 17/12/2026:** as dez lacunas têm decisão ou caminho definido. O que resta aberto está em "Pendentes" no [[Registro de Decisões]]. Números com ⚠️ são rascunho e nada foi testado em jogo.

| # | Lacuna | O que ficou | Decisão |
|---|---|---|---|
| 1 | Não existe mecânica para investir | Ofertas como eventos de monumento | ✅ D7 |
| 2 | Tabela de precisão contradiz "valor esperado parecido" | Mesma média em todas as eras; aportes maiores por era | ✅ D9 |
| 3 | Era 1 acerta menos que uma moeda | 55% com dois resultados | ✅ D10 |
| 4 | Pânico atinge quem não investiu | Três níveis: nada, leve, forte | ✅ D11 |
| 5 | Ciclo depende de sistema de cenário | Recriar com temporizador + marcas + contador | ✅ D12 |
| 6 | Boletim pode chegar atrasado | Notificação lateral na virada, artigo de registro no jornal normal, edição especial só na entrada no Pânico | ✅ D29 (revisa a D13) |
| 7 | Tooltip não tem "tempo restante" | Contador de minutos (segue da D12) | segue da D12 |
| 8 | Ciclo não consegue mexer nas ações de ilhas | Só adicionar informação | limite do jogo |
| 9 | Rivais não participam da Bolsa | Só no texto na v1; oferta disputada depois | ✅ D8 · D21 |
| 10 | Dificuldade da partida não entra na conta | Perda no erro conforme a receita | ✅ D14 |

---

## 1. Como investir
**Lacuna:** o tooltip mostra "capital aplicado: 420.000" e o ciclo afeta "o retorno do capital", mas nenhuma nota diz como o jogador põe e tira dinheiro. Na Era 1, sem prédio, o multiplicador ×1.6 não se aplica a nada.

**Decidido (D7, 2026-12-17):** [[Ofertas da Bolsa]]. Usar os eventos de monumento (o painel das exposições da Feira Mundial): setor, tamanho do aporte, prazo, retorno.

**Consequência para a Era 1:** sem prédio não há oferta. Os boatos viram só o teaser que a nota [[Era 1 - Boatos]] já descreve, e o primeiro investimento acontece na Era 2. A Era 1 saiu da tabela de retorno: o boato tem precisão (55%), mas não vale dinheiro (decisão D10).

---

## 2. Tabela de precisão
**Lacuna:** [[Precisão da Previsão]] pede valor esperado parecido entre as eras, mas precisão × multiplicador dá 0,64 / 0,78 / 0,94 / 0,95: sobe a cada era. A nota também não diz quanto se perde quando a previsão erra.

**Decidido (D9, 2026-12-17):** mescla de duas opções. A média é igual em todas as eras e o ganho no acerto é derivado; evoluir rende mais em moedas porque cada era destrava aportes maiores (50.000, 200.000, 1.000.000 ⚠️). Tabela atual em [[Precisão da Previsão]].

A fórmula:

```
ganho = (alvo + (1 − precisão) × perda) ÷ precisão
```

Exemplo original, com alvo de +8% por oferta e perda de 30% no erro ⚠️ rascunho (a linha da Era 1 não vale mais):

| Era | Precisão | Ganho se acertar | Perda se errar | Valor esperado |
|---|---|---|---|---|
| 1 Boatos | 55% | +39% | −30% | +8% |
| 2 Boletim | 65% | +28% | −30% | +8% |
| 3 Telégrafo | 85% | +15% | −30% | +8% |
| 4 Pregão | 95% | +10% | −30% | +8% |

- O valor esperado fica igual; só a variância cai. É a regra de ouro ("quanto mais você sabe, menor a margem") com a conta fechando.
- Como XML não faz conta, cada célula vira um valor fixo por tamanho de aporte.
- O modelo acima é de dois desfechos. Com fases neutras no meio (Calmaria, Recuperação), entra um terceiro desfecho com ganho pequeno, e a fórmula precisa das três probabilidades. Calibrar depois de definir o ciclo.

---

## 3. Era 1 pior que uma moeda
**Lacuna:** ~40% de acerto numa previsão de dois resultados ("clima bom ou ruim") rende mais para quem faz o contrário do boato.

**Decidido (D10, 2026-12-17):** 55% com dois resultados.

Opção descartada: manter 40% com três resultados (bom, neutro, ruim), em que o acaso seria 33%.

---

## 4. Pânico e quem não investiu
**Lacuna:** a regra anti-tédio 1 diz que o ciclo só afeta quem está investido, mas a tabela de [[Ciclo de Mercado]] traz "Investidores insatisfeitos" no Pânico e mudanças de demanda como efeitos no mundo.

**Decidido (D11, 2026-12-17):** mescla das duas opções, "porque na vida real é assim".
- **Sem Bolsa:** nada. Boatos são texto sem efeito.
- **Com a Bolsa construída:** efeito leve e temporário em cada fase, positivo na Euforia e na Bolha, negativo no Pânico ("Investidores insatisfeitos"). Vem como efeito de artigo de jornal, que o jogo já tem.
- **Com oferta aberta:** ganho ou perda sobre o aporte.

A proposta original era debitar só de quem tem oferta ativa e deixar os efeitos no mundo só positivos. A regra anti-tédio 1 foi ajustada. → [[Ciclo de Mercado#Fases]]

---

## 5. Como montar o ciclo
**Lacuna:** a nota apostava em levar o mercado do *Pride & Peddlers* para o modo livre. Esse sistema (`Season`) é ligado pelo motor conforme o tipo de cenário e ninguém conseguiu ligá-lo fora.

**Decidido (D12, 2026-12-17):** recriar em XML, no padrão que o mod New Horizons usa para monção/seca, com sorteio:
- **Fase atual:** uma flag por fase, só uma destravada.
- **Duração irregular:** ao entrar na fase, um sorteio em cascata grava 20, 35 ou 50 ⚠️ num **contador de minutos** (produto oculto). Um tick de 1 minuto decrementa. Em zero, troca de fase.
- **Próxima fase:** sorteada já na entrada, guardada numa segunda família de flags.
- **Previsão:** sorteio com a precisão da era (`ActionExecuteActionByChance` com chance fixa). Acertou: publica a manchete verdadeira. Errou: publica outra.
- **Bolha → Pânico:** chance por minuto enquanto durar a Bolha. "Quanto mais tempo, maior o risco" sai de graça.
- **Progresso:** pools diferentes de fases conforme a camada de população, como o cenário faz com `ActionSetNewSeasonPool`.

O que se perde: o indicador de estação no canto da tela. Fica o tooltip.

---

## 6. Entrega do Boletim
**Lacuna:** o intervalo entre edições normais do jornal vai de 30 a 120 minutos (90 a 120 no fim de jogo). Um Boletim enfileirado como artigo comum pode sair depois da fase que ele previa.

**Decidido (D29, 2026-12-17, revisa a D13):** **notificação lateral na virada + artigo de registro no jornal normal; edição especial só na entrada no Pânico.** A D13 tinha escolhido a edição especial em toda virada (opção B); depois do teste no jogo, a escolha voltou para a opção recomendada, com a edição especial guardada para o Pânico.
- O jogo já força edições especiais (`ActionForceNewspaper`, 35 usos).
- Custo que a D13 tinha e a D29 tira: o jornal abrindo a cada 20–50 minutos.
- Testado em 17/12/2026: a edição especial não sai em silêncio. A notificação lateral avisa na hora e fica na lista; o artigo posto na fila sai na edição normal seguinte (30 a 90 minutos depois) e fica no arquivo do jornal. → [[Questões Técnicas em Aberto#Resultado das sondas B e C]]
- A edição especial do Pânico leva mais de um artigo: previsão, resultado dos rivais e efeito leve da fase. Nas demais viradas, a previsão vai na notificação e o resultado dos rivais no artigo de registro.

---

## 7. Tempo restante no tooltip
O contador de minutos da proposta 5 é legível por texto dinâmico.
- [[Era 3 - Telégrafo]]: mostra a faixa ("curta", "média", "longa") por um mapa número → texto.
- [[Era 4 - Pregão]]: mostra o número exato.

De quebra resolve a dúvida de persistência: o contador fica no save, sem depender de o temporizador continuar de onde parou.

---

## 8. Ações de ilhas
O rendimento por fatia é um valor fixo da partida; nenhum trigger o altera. Fica o plano B que a nota [[Ações de Ilhas]] já previa: **só adicionar informação** (rendimento por fatia no tooltip, artigos sobre ilhas rivais). O jogo base já tem artigos de compra e venda de ações.

---

## 9. Rivais na Bolsa
**Lacuna:** nenhuma nota dizia se os rivais (IA ou humanos) investem. Sem isso o jogador investe sozinho e não sente competição.

**Decidido para a v1 (D8, 2026-12-17):** só a camada 1. Depois da v1 entra a oferta disputada; dar dinheiro à IA foi descartado (D21). → [[Rivais na Bolsa]]
1. **Presença (v1):** os rivais "investem" no texto do jornal e das notificações, com sorteio por rival. Não mexe em dinheiro.
2. **Dinheiro de verdade:** o rival ganha e perde moedas pela mesma tabela do jogador, e só depois que o jogador constrói a Bolsa. Depende do teste T9.
3. **Disputa:** ofertas disputadas e "investidor do ciclo". Ideia para depois.

Humanos em multiplayer investem cada um na sua Bolsa, com a mesma regra.

---

## 10. Dificuldade
**Lacuna:** o mod trata igual uma partida fácil e uma difícil.

**Decidido (D14, 2026-12-17):**
- **Rivais:** o nível de cada rival (fácil, médio, difícil) define a chance de acerto dele: 55%, 65%, 85% ⚠️.
- **Jogador:** a opção de receita da partida define a perda quando a previsão erra: −20%, −30%, −40% ⚠️. O ganho é recalculado por dificuldade para a média seguir igual entre as eras. → [[Precisão da Previsão#Dificuldade (opção de receita da partida)]]
- **Teto de renda:** o ganho médio da Bolsa fica abaixo de uma fração da renda normal ⚠️.

Detalhes em [[Rivais na Bolsa#Dificuldade da partida]].

---

## Pendências antigas
| # | Pendência | O que ficou | Decisão |
|---|---|---|---|
| P1 | Visual da Fase 3 | Modelo da Bourse do jje1000, com crédito ao autor (ele autorizou) | ✅ D18 |
| P2 | Nome do mod | Inglês na frente, "Bolsa do Império" visível. Título: "Imperial Exchange (Bolsa do Império)" | ✅ D19 · D20 |
| P3 | Multiplayer na v1 | Um jogador; co-op como "melhor esforço" | ✅ D16 |
| P4 | Como prender o capital | Custo da oferta | ✅ D7 |
| P5 | Idioma base | Inglês como base + pacote PT-BR, que carrega quando a tradução PT-BR do jogo está instalada (condição `#ModID` do modloader) | ✅ D17 |
