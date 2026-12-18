---
tipo: sistema
status: rascunho
proposta_em: 2026-12-17
decidida_em: 2026-12-17
tags: [sistema, rivais, ia, dificuldade, multiplayer]
depende_de: ["[[Ofertas da Bolsa]]", "[[Ciclo de Mercado]]"]
---

# 🎩 Rivais na Bolsa

← [[00 - Home]] · [[Ofertas da Bolsa]] · [[Propostas para as Lacunas]]

> ✅ **Decisão D8 (2026-12-17):** na v1 os rivais de IA entram **só no texto** (camada 1). → [[Registro de Decisões]]
> ✅ **Decisão D14 (2026-12-17):** a dificuldade entra pela opção de receita da partida.
> ✅ **Decisão D21 (2026-12-17):** a IA não ganha nem perde dinheiro pela Bolsa; depois da v1, a competição vem pela oferta disputada.
> ⚠️ Baseado em leitura do jogo e de mods; nada foi testado em jogo.

## Pergunta
Os outros jogadores da partida (rivais de IA e outros humanos) também investem? O mod fica justo nos modos fácil, médio e difícil? E como dar ao jogador a sensação de que está competindo?

## Resposta curta
- **Humanos em multiplayer:** sim. Cada empresa humana tem a sua Bolsa e abre as suas ofertas. Em multiplayer todos precisam ter o mod.
- **Rivais de IA:** não conseguem usar a Bolsa como um jogador. A IA só constrói dois monumentos (Instituto de Pesquisa e hangar de dirigíveis) e não há sinal de que ela abra eventos de monumento. Mas dá para **simular** que ela investe, porque os gatilhos do jogo também rodam para a IA.
- **Dificuldade:** o jogo deixa consultar as opções de dificuldade da partida e já separa os rivais em três níveis. Dá para escalar os dois lados.

## O que o jogo oferece
→ [[Achados nos Arquivos do Jogo#11. Rivais de IA e dificuldade]] · [[Mods Open Source de Referência#Rivais de IA]]

| Peça | O que faz | Uso aqui |
|---|---|---|
| Gatilhos rodam para a IA por padrão (`UsedBySecondParties` = 1) | Cada rival avalia o gatilho como se fosse o dono | Cuidado: desligar em todo gatilho do mod |
| Orçamento de ações da IA (teto de 200.000) e decisão de compra a cada 25–60 min | A IA compra fatias de ilhas em ritmo fixo | Nenhum: por isso a IA não recebe dinheiro (D21) |
| Três níveis de rival (fácil, médio, difícil) | 11 personagens em 3 modelos | Qualidade do rival como investidor |
| `ConditionIsParticipantInGame` | Diz quais rivais estão na partida | Só falar de quem existe |
| `ConditionCorporationDifficulty` | Lê as opções de dificuldade (receita, capital inicial…) | Escalar o risco do jogador |
| Lua lê contadores de outro participante (inclusive dinheiro) | Mods já usam | Ranking de investidores ⚠️ |

## As camadas

### Camada 1: presença (v1, decidida)
Os rivais aparecem **como investidores no texto**, sem mexer no dinheiro de ninguém.
- A cada fechamento de fase, um sorteio por rival presente decide se ele "ganhou" ou "perdeu".
- O resultado sai na notificação do Sr. Whitcombe e no jornal: *"Beryl O'Mara dobrou a aposta em ferrovias. Gasparov perdeu uma fortuna no gasoduto."*
- A partir da [[Era 3 - Telégrafo]], o tooltip mostra em que setor cada rival está ⚠️.
- Cada rival tem um jeito de investir (tabela abaixo), o que dá personalidade e pistas.

Custo: baixo. Roda tudo do lado do jogador. Risco de desequilíbrio: nenhum.

A escrever para a v1 ⚠️:
- frases de ganho e de perda por rival (11 rivais) e por setor → [[Manchetes de Jornal]];
- a chance de cada rival "acertar", pela tabela de níveis abaixo;
- o que fazer com um rival derrotado (ver "Novas questões" em [[Questões Técnicas em Aberto]]).

### Camada 2: oferta disputada (depois da v1, decidida)
> 🛠️ **Montada para a v1.2 (D39, 18/12/2026), ainda sem teste no jogo.** O desenho final simplificou o abaixo: com rival vivo, **sempre um setor disputado por ciclo**, com chances iguais; −2% e +1% do aporte (média zero). Detalhes em [[Plano da v1.2]].

> ✅ **Decisão D21 (2026-12-17):** a competição vem pelas ofertas do jogador, não pelo caixa da IA.

- A cada ciclo, um sorteio marca **um setor como disputado**. A chance cresce com o número e o nível dos rivais na partida.
- Oferta que fecha num setor disputado paga um pouco menos; num setor livre, um pouco mais. Exemplo ⚠️: −20% e +10% sobre o ganho, calibrados para a média não mudar.
- **A informação vale dinheiro:** na Era 2 o jogador só descobre depois, pelo jornal. Na Era 3 o telégrafo avisa durante a oferta. Na Era 4 o pregão mostra antes de abrir.
- O jornal explica com os personagens: *"O'Mara e Gasparov disputam as ferrovias."*
- Roda tudo do lado do jogador. Custo: uma coluna a mais nos gatilhos de bônus (com três setores, de 108 para 216).
- Extra opcional: ganhar num setor disputado custa um pouco de reputação com o rival que perdeu ⚠️.
- **Investidor do ciclo:** quem teve o melhor resultado no ciclo ganha destaque no jornal.
- Em multiplayer, os mesmos avisos valeriam para humanos.

### Descartado: dinheiro de verdade para a IA
A ideia era o rival ganhar e perder moedas reais e, com isso, comprar mais fatias de ilhas. Saiu pela decisão D21:
- a IA não depende de dinheiro como o jogador: tem orçamentos com teto (ações até 200.000) e, segundo o Serp, "não pode falir";
- o ritmo de compra de fatias é fixo no perfil de cada rival;
- não há exemplo de crédito ou débito de moedas para a IA no jogo nem em mods.

Detalhes em [[Sugestões para as Pendências#P12. Rivais de IA com dinheiro de verdade]].

## Rivais como investidores ⚠️ rascunho
| Nível | Rivais | Chance de acerto | Aporte | Estilo |
|---|---|---|---|---|
| Fácil | Bente Jorgensen, Princesa Qing, Willie Wibblesock | 55% | pequeno | cauteloso, entra tarde |
| Médio | George Smith, Beryl O'Mara, Artur Gasparov, Carl von Malching, Hugo Mercier | 65% | médio | segue o jornal |
| Difícil | Alonso Graves, Vicente Silva, Lady Margaret Hunt | 85% | grande | antecipa, aposta alto |

O nível de cada rival vem do próprio jogo (modelos fácil, médio e difícil da IA). O estilo é sugestão de escrita.

## Dificuldade da partida
Duas alavancas separadas:

1. **Os rivais:** o jogador já escolhe o nível dos rivais ao montar a partida. Com a tabela acima, rival difícil investe melhor. Não precisa de opção nova.
2. **O risco do jogador:** usar a opção **Receita** da partida (farta, média, escassa), que é a que diz o quanto o dinheiro aperta.

| Receita da partida | Perda quando erra ⚠️ | Média por oferta ⚠️ | Efeito |
|---|---|---|---|
| Farta | −20% | +10% | Errar dói pouco |
| Média | −30% | +8% | Padrão |
| Escassa | −40% | +6% | Errar dói mais |

O ganho no acerto é recalculado em cada dificuldade para a média seguir igual entre as eras. Tabela completa em [[Precisão da Previsão#Dificuldade (opção de receita da partida)]].

## Para o mod não ficar "roubado"
- **Teto de renda:** uma oferta por vez e três tamanhos fixos de aporte. O ganho médio da Bolsa precisa ficar abaixo de uma fração da renda normal da fase do jogo ⚠️ (calibrar em jogo; ponto de partida: 10%).
- **Mesma régua para todos:** rivais não recebem dinheiro pela Bolsa (decisão D21).
- **Nada de vantagem escondida:** o que o rival fez aparece no jornal.
- **Opcional de verdade:** sem Bolsa construída, nenhum rival muda.

## Cuidado técnico que vale para o mod inteiro
Todo gatilho do mod precisa declarar `UsedBySecondParties` = 0, a não ser os feitos de propósito para a IA. O padrão do jogo é 1: sem isso, **cada rival rodaria o seu próprio ciclo de mercado** e receberia os débitos e créditos.

## Passa nos pilares?
- [x] Reaproveita (gatilhos, jornal, pizza de ações)
- [x] Fiel ao século XIX (magnatas disputando ferrovias e minas)
- [x] Mexe com informação (saber onde os rivais estão)
- [x] Opcional e silencioso (só liga com a Bolsa construída)
- [x] Cara de DLC (usa os personagens do jogo)

## Riscos e testes
| # | Dúvida | Se der errado… |
|---|---|---|
| T12 | O tooltip consegue mostrar dados de outro participante? Testado em 17/12/2026: **só o nome**. Setor e posição de cada rival ficam em marcas e contadores do próprio jogador, que o tooltip e o jornal leem | Ranking e setor dos rivais só no jornal |

Os testes T9, T10 e T11 eram da ideia de dar dinheiro à IA e saíram com a decisão D21.

→ [[Questões Técnicas em Aberto#Testes no jogo]]

## Multiplayer entre humanos
> ⏸️ Multiplayer e co-op estão despriorizados em 2026-12-17, a pedido do Leandro. O que segue é só registro do que já se sabe. → [[Registro de Decisões]]

- Cada humano investe na própria Bolsa. A regra é igual para todos, então não há vantagem.
- Segue aberta a questão da fase única entre empresas rivais ([[Questões Técnicas em Aberto#Aleatoriedade e multiplayer]]). Se cada um sortear a sua fase, a competição entre humanos fica injusta por sorte, não por informação.
- Em co-op (mesma empresa), a Bolsa e as ofertas são compartilhadas.

## Ligações
- [[Ações de Ilhas]] · [[Personagens]] · [[Manchetes de Jornal]] · [[Precisão da Previsão]]
