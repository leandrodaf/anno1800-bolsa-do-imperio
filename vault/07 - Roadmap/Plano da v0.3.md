---
tipo: plano
status: testado na versão rápida
tags: [roadmap, v0.3]
---

# Plano da v0.3: catálogo completo

Escrito em 17/12/2026, depois do teste da v0.2. A v0.3 é a [[Roadmap#Fase 4 — Catálogo completo (v0.3)|Fase 4 do Roadmap]]. O código continua em `mod/`, na mesma faixa de GUIDs.

## O que entra
| Pacote | O quê |
|---|---|
| A. Três setores | Ferrovias, Mineração e Plantações (D24), cada um com pequena, média e grande (D15). Nomes do [[Catálogo de Empreendimentos]] (D25) |
| B. Euforia setorial | Cada ciclo sorteia o setor da próxima Euforia. O Pânico que vem depois atinge o mesmo setor |
| C. Previsão do setor | Na entrada da Calmaria, o Boletim anuncia o setor da próxima Euforia, com a precisão da era (65, 85 e 95%) |
| D. Pagamento por setor | Oferta do setor em alta ganha o bônus. Oferta do setor em pânico leva a perda. As dos outros setores pagam só o retorno base |
| E. Títulos do Tesouro | Quarta categoria: retorno baixo e fixo, sem mercadorias, que o ciclo não afeta |
| F. Textos | Inglês e português. Números das notificações saem do gerador, então a versão rápida cita os valores dela |

Fica para depois: fases Bolha e Recuperação, evento de queda próprio da Mineração e setores com risco diferente. Na v0.3 os três setores têm os mesmos números ⚠️.

## Como o jogador sente
- Na Calmaria chega o aviso: "O Sr. Whitcombe aposta na Mineração para a próxima Euforia". Quem confia abre uma oferta de mineração antes da alta.
- Na Euforia, só o setor em alta paga bônus. Ofertas de outros setores fecham no retorno base.
- No Pânico, só o setor que estourou perde. Espalhar o capital entre setores, ou ir para o Tesouro, protege.
- Quanto melhor a era da Bolsa, mais o aviso acerta (D9, D10).

## Mercadorias pedidas (jogo base)
| Setor | Pequena | + Média | + Grande |
|---|---|---|---|
| Ferrovias | madeira, tijolos, vigas de aço | carvão | motores a vapor |
| Mineração | madeira, roupas de trabalho, tijolos | dinamite | motores a vapor |
| Plantações | madeira, velas de navio, roupas de trabalho | rum | motores a vapor |
| Títulos do Tesouro | nenhuma | nenhuma | nenhuma |

As "velas" do Catálogo são as velas de navio (sailcloth, jogo base), não as velas de cera de Enbesa.

## Efeito leve por setor (D11)
| Euforia de | Produtividade +5% em |
|---|---|
| Ferrovias | vigas, aço, carvão vegetal, minas de carvão e de ferro (como na v0.2) |
| Mineração | minas de carvão, ferro, zinco, cobre e ouro |
| Plantações | fazendas do Novo Mundo: cana, tabaco, algodão, cacau, borracha, café, banana e milho |

O Pânico mantém o efeito da v0.2 (satisfação dos Investidores −5) em qualquer setor.

## Como é montado
- **Código da fase:** o contador de fase passa a guardar fase e setor juntos. 1 a 3 são a Calmaria (com o setor sorteado para a próxima Euforia), 4 a 6 a Euforia e 7 a 9 o Pânico, na ordem Ferrovias, Mineração, Plantações. Toda virada vira uma soma fixa (+3, +3, −3, −6). Só a troca de setor na Calmaria depende do setor anterior; ela fica num gatilho por setor.
- **Marcas de setor:** uma marca diz o setor do ciclo; outras dizem "Euforia de X", "Pânico de X" e "o mercado agitou outro setor que não X". Os pagamentos leem essas marcas. Uma marca que demora alguns segundos só atrasa o pagamento, porque a marca de fechamento espera.
- **Pedidos:** como na previsão da v0.2, o gatilho geral da virada liga um pedido, e um gatilho permanente por setor responde com o aviso, o efeito leve e o artigo do setor.
- **Início à prova de save antigo:** o ciclo começa quando qualquer marca de era liga, uma vez só (um contador de início confere). Assim, um save com a Bolsa já melhorada também começa o ciclo.
- **GUIDs novos para o estado do ciclo:** contadores, marcas e gatilhos do ciclo e do fechamento ganham GUIDs novos. Os da v0.2 ficam aposentados, para que um save da v0.2 não misture as duas lógicas. Prédios, ofertas de Ferrovias, prêmios e marcas de era mantêm os GUIDs.

## Testes no jogo (versão rápida)
1. O save "Sonda Bolsa 6" carrega com a v0.3 e o ciclo começa (início à prova de save antigo).
2. A tela de ofertas mostra quatro categorias no Pregão, cada uma com os tamanhos certos.
3. A oferta do Tesouro, sem mercadorias, abre e fecha com o retorno fixo.
4. O aviso do setor na Calmaria e o título "Euforia da Mineração" (ou outro setor) no painel.
5. Fechamento no setor em alta (bônus), em outro setor (sem bônus) e no Pânico do setor (perda).
6. Log do mod-loader sem erros.

## Estado em 17/12/2026
Construída e testada na versão rápida → [[Questões Técnicas em Aberto#Protótipo v0.3 no jogo]]
| Pacote | Estado |
|---|---|
| A. Três setores | ✅ Quatro categorias no Pregão, nove ofertas com as mercadorias certas |
| B. Euforia setorial | ✅ Setor sorteado e trocado entre ciclos; Pânico no mesmo setor; painel, avisos e edição especial por setor |
| C. Previsão do setor | ✅ Aviso na Calmaria e linha no tooltip; três acertos em três |
| D. Pagamento por setor | ✅ Bônus no setor em alta, perda no Pânico do setor, retorno base fora do setor |
| E. Títulos do Tesouro | ✅ Depois de corrigir: quatro faixas com o mesmo prêmio (com uma só, travava o prédio) |
| F. Textos | ✅ Inglês e português; números saem do gerador |
| Efeito leve por setor | Montado; não verificado no jogo |
| Versão normal | Não testada no jogo |
