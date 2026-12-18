---
tipo: sistema
status: rascunho
atualizado: 2026-12-17
tags: [sistema, balanceamento, números]
---

# 🎯 Precisão da Previsão

← [[00 - Home]] · [[Fluxo da Informação]]

> ✅ **Decisões D9, D10 e D14 (2026-12-17):** a média de retorno é **igual em todas as eras**; o que cai é a variância. Evoluir rende mais em moedas porque cada era destrava **aportes maiores**. A dificuldade entra pela opção de receita da partida. → [[Registro de Decisões]]
> ⚠️ A estrutura está decidida. Os números são rascunho, para calibrar em jogo.

## Conceito
A cada mudança do [[Ciclo de Mercado]], o jogo sorteia a **próxima fase real**. O jogador recebe uma **previsão**, que é verdadeira com uma chance igual à precisão da sua era.

## Precisão por era
| Era | Precisão | O que é revelado | Pode abrir oferta? |
|---|---|---|---|
| [[Era 1 - Boatos\|1 Boatos]] | 55% | O setor da primeira Euforia (D38) | Não: ainda não há Bolsa |
| [[Era 2 - Boletim Comercial\|2 Boletim]] | 65% | Tipo de fase + setor | Sim, aporte pequeno |
| [[Era 3 - Telégrafo\|3 Telégrafo]] | 85% | Tipo, setor e duração aproximada | Sim, até aporte médio |
| [[Era 4 - Pregão\|4 Pregão]] | 95% | Tudo, com contagem | Sim, até aporte grande |
| [[Era 5 - Análise\|5 Análise]] | +5% por item ⚠️ | Bônus | — |

Na Era 1 a previsão é só um boato no jornal: serve de teaser e não vale dinheiro (decisão D10).

## Retorno por era
O ganho no acerto é derivado, para a média fechar:

```
ganho = (alvo + (1 − precisão) × perda) ÷ precisão
```

Partida com receita **média** (alvo +8%, perda −30%) ⚠️:

| Era | Precisão | Ganho se acertar | Perda se errar | Média por oferta |
|---|---|---|---|---|
| 2 Boletim | 65% | +28% | −30% | ≈ +8% |
| 3 Telégrafo | 85% | +15% | −30% | ≈ +8% |
| 4 Pregão | 95% | +10% | −30% | ≈ +8% |

É a regra de ouro com a conta fechando: quanto mais você sabe, menor a margem.

## Evoluir rende mais em moedas
A porcentagem média é a mesma, mas o aporte máximo cresce com a era ⚠️:

| Era | Maior aporte | Se acertar | Se errar | Média por oferta |
|---|---|---|---|---|
| 2 Boletim | 50.000 (pequeno) | +14.000 | −15.000 | +4.000 |
| 3 Telégrafo | 200.000 (médio) | +30.000 | −60.000 | +16.000 |
| 4 Pregão | 1.000.000 (grande) | +100.000 | −300.000 | +80.000 |

Os aportes menores continuam disponíveis nas eras mais altas, com a porcentagem da era do jogador.

## Dificuldade (opção de receita da partida)
A perda no erro muda com a receita (decisão D14). Para a média continuar igual entre as eras dentro de cada dificuldade, o ganho é recalculado ⚠️:

| Receita | Alvo | Perda | Ganho na Era 2 | Ganho na Era 3 | Ganho na Era 4 |
|---|---|---|---|---|---|
| Farta | +10% | −20% | +26% | +15% | +12% |
| Média | +8% | −30% | +28% | +15% | +10% |
| Escassa | +6% | −40% | +31% | +14% | +8% |

- Partida mais difícil: média menor e tombo maior quando erra.
- ⚠️ A opção escolhida dizia "o ganho no acerto não muda". Com o ganho fixo, a média deixaria de ser igual entre as eras fora da receita média (na escassa, a Era 2 renderia cerca de +4% e a Era 4, cerca de +7,5%). Por isso o ganho varia um pouco por dificuldade. Se preferir o ganho fixo, é só trocar esta tabela.

## A curva
```
ganho no acerto ▲
        │ ●  Era 2 — arriscado, paga mais quando acerta
        │      ●  Era 3
        │           ●  Era 4 — seguro, paga menos quando acerta
        └──────────────────────► certeza
```
A **média** é igual; o que muda é a **variância** e o tamanho do aporte.

## Limites do modelo
- A tabela trata dois desfechos (acertou ou errou). No jogo há um terceiro: fechar numa fase neutra (Calmaria, Recuperação), que paga só o retorno base. A fórmula final precisa das três probabilidades; calibrar depois de fixar as durações do ciclo.
- XML não faz conta: cada célula vira um valor fixo por tamanho de aporte, gerado por script. → [[Ofertas da Bolsa]]

## Como a previsão "erra"
- Na Era 1, erro = a primeira Euforia sai noutro setor (D38).
- Na Era 2, erro = fase diferente da anunciada.
- Na Era 3+, erro = fase certa com setor errado ou duração diferente. Errar "pouco" é mais crível.

## Ligações
- [[Regras Anti-Tédio]] (regra 6)
- [[Rivais na Bolsa#Dificuldade da partida]]
- [[Questões Técnicas em Aberto#Aleatoriedade e multiplayer]]
