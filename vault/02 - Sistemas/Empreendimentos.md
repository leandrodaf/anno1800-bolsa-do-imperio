---
tipo: sistema
status: rascunho
atualizado: 2026-12-17
tags: [sistema, ofertas, risco]
---

# 🚂 Empreendimentos

← [[00 - Home]] · [[Bolsa do Império (Prédio Central)]]

> ✅ **Decisão D7 (2026-12-17):** o empreendimento é aberto como **oferta na Bolsa**, pelo painel de eventos de monumento, e não mais como expedição. A mecânica está em [[Ofertas da Bolsa]]; esta nota guarda o lado de ficção e conteúdo. → [[Registro de Decisões]]

## Ideia
O **investimento de risco ativo**. O jogador financia uma empreitada (ferrovia, mina, gasoduto), aplica o capital por um prazo e colhe o resultado conforme o mercado estiver quando ela fechar.

## Base vanilla
Os eventos de monumento (as exposições da Feira Mundial): interface pronta, custo em moedas, mercadorias opcionais, prazo e prêmio por faixa.
→ [[Ofertas da Bolsa]] · [[Sistemas Vanilla Reaproveitados]]

## Fluxo
1. Na [[Bolsa do Império (Prédio Central)|Bolsa]], escolher o setor e o empreendimento ([[Catálogo de Empreendimentos]]).
2. Pagar o **aporte** em moedas. Ele fica preso até o fechamento.
3. Opcional: entregar as **mercadorias pedidas** (aço, carvão, ferramentas) para subir a faixa de retorno.
4. Esperar o prazo. Nada a fazer no meio do caminho.
5. Resultado: retorno base, mais bônus se fechar numa Euforia do setor, menos perda se fechar num Pânico.

## Ligação com o ciclo
O [[Ciclo de Mercado]] decide o desfecho:
- Empreendimento ferroviário fechando durante a **Euforia das Ferrovias** → bônus.
- Fechando durante o **Pânico** → perda de parte do aporte.
- Em fase neutra → só o retorno base.

Quem decide bem é quem previu a fase do **fechamento**, não a da abertura. É aí que a informação vale. → [[Precisão da Previsão]]

## Ligação com as eras
- O painel do monumento mostra o tempo restante da oferta em qualquer era.
- O que muda com as eras é o quanto o jogador sabe sobre a **fase que vai pegar o fechamento**: boato vago, boletim, telégrafo, pregão. → [[Fluxo da Informação]]
- Eras mais altas destravam setores e aportes maiores.

## Riscos técnicos
Os quatro testes estão em [[Ofertas da Bolsa#Riscos e testes]].

---

## Extra futuro: expedições
A ideia original era usar a tela de expedições. Ela continua boa como **conteúdo extra depois da v1**, para empreendimentos "com história":
- jornada de "escolha seu caminho", com moral (vira "confiança dos acionistas");
- atributos (Diplomacia, Artesanato, Força…) que especialistas e itens já dão;
- recompensas em itens.

Por que saiu da v1: expedição nova exige slot e marcador no mapa-múndi, o jogo só tem 5 categorias fixas, não existe custo em moedas e é preciso um navio.
→ [[Mods Open Source de Referência#Expedições]] · [[Questões Técnicas em Aberto#Expedições customizadas]]
