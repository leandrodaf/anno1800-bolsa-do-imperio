---
tipo: sistema
status: ideia
tags: [sistema, vanilla, ações]
---

# 🥧 Ações de Ilhas

← [[00 - Home]] · [[Sistemas Vanilla Reaproveitados]]

## Como funciona no jogo base
- Ao lado do nome da ilha, no topo da tela, uma **pizza** permite comprar fatias da ilha de outro jogador.
- Custo em **dinheiro + influência**, que depende do tamanho e do desenvolvimento da ilha.
- Cada fatia = **6% do saldo financeiro** da ilha. As 5 juntas = 30%.
- Quem tem todas pode **comprar a ilha** (destrói os prédios, exceto o porto).
- O dono pode recomprar as fatias.

## O problema
É um sistema escondido e "cego": não há informação para decidir se uma ilha vai crescer ou encolher. Jogadores usam como renda passiva e esquecem.

## O que o mod adiciona (sem mexer na pizza)
| Era | Informação nova sobre ações |
|---|---|
| [[Era 2 - Boletim Comercial\|2]] | O jornal comenta quando uma ilha rival "prospera" ou "definha" |
| [[Era 3 - Telégrafo\|3]] | O tooltip da Bolsa lista suas ações e o retorno de cada uma |
| [[Era 4 - Pregão\|4]] | Aviso quando um rival começa a comprar fatias das *suas* ilhas |

E o [[Ciclo de Mercado]] pode influenciar o retorno das ações ⚠️ (só se o valor de 6% for editável → [[Questões Técnicas em Aberto#Pizza de ações editável]]).

> 💡 **Atualização 2026-12-17:** o valor é editável, mas fixo durante a partida; o ciclo não consegue mexer nele. Fica só a informação nova da tabela acima. O jogo base já publica artigos de compra e venda de ações.

> 💡 **Na v0.2 ([[Plano da v0.2]]):** a Era 3 e a Era 4 mostram no tooltip da Bolsa o total de dividendos recebidos e pagos (`[Money ShareIncome]`, `[Money ShareLoosings]`). São totais; a lista ação por ação não entrou. O aviso da Era 4 fica com o jogo base, que já noticia compras de fatias. O comentário da Era 2 não entrou: `ShareTraded` é um evento interno do jogo, não um contador que um gatilho leia.

## Por que isso é bom
Dá **propósito** a uma mecânica que já existe, em vez de criar uma paralela. Pilar 1 de [[Pilares de Design]].
