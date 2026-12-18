---
tipo: plano
status: montada (aguarda teste no jogo)
tags: [roadmap, v1.2]
---

# Plano da v1.2: oferta disputada

Escrito em 18/12/2026, depois da [[Plano da v1.1|v1.1]]. O Leandro escolheu a oferta disputada como a próxima melhoria e pediu: todo o código agora, sem abrir o jogo; testes e validações no fim, só com a permissão dele.

## O que entra
| Pacote | Conteúdo |
|---|---|
| A. Oferta disputada (D21, D39) | Um setor disputado por ciclo; a oferta aberta nele paga menos, nos outros paga mais; a informação melhora com a era |
| B. Versão 1.2.0 | Validador, teste no jogo, notas da versão, tag `v1.2.0` (o Action publica, D37) |

## Para o jogador
- Com pelo menos um rival de IA vivo na partida, a cada ciclo as casas rivais se amontoam **num setor**: ferrovias, mineração ou plantações, com chances iguais.
- Uma oferta **aberta** num setor disputado paga **2% do aporte a menos** no fechamento. Aberta num setor livre, **1% a mais**. Na média, nada muda (um setor disputado em três: −2 × 1/3 + 1 × 2/3 = 0). Quem sabe onde está a disputa ganha.
- O acerto vem num aviso à parte, depois do aviso de fechamento de sempre. O Tesouro fica de fora.
- **Quanto se sabe, por era:**
  - **Era 2 (Escritório):** só pelo jornal, que sai atrasado ("Magnatas brigam pelas ferrovias").
  - **Era 3 (Telégrafo):** um telegrama logo depois de abrir a oferta, se o setor dela estiver disputado.
  - **Era 4 (Pregão):** o aviso sai no sorteio, antes de abrir; o tooltip mostra o setor disputado e os rivais vivos. O telegrama também vale.
- Sem rivais de IA, ou com todos derrotados, não há disputa nem acerto.

| Tamanho | Disputada | Livre |
|---|---|---|
| Pequena (50.000) | −1.000 | +500 |
| Média (200.000) | −4.000 | +2.000 |
| Grande (1.000.000) | −20.000 | +10.000 |

Comparação: o bônus da Euforia no Pregão é de 2% (receita média). No fim de jogo, saber da disputa vale tanto quanto acertar a Euforia.

## Por que assim (D39)
- A D21 previa "chance que cresce com o número e o nível dos rivais". Trocado por **sempre um setor, se houver rival**: a média fica exata e não é preciso somar níveis. O número e o nível dos rivais continuam aparecendo nas falas (camada 1).
- O ajuste em aviso à parte evita dobrar os 99 gatilhos de pagamento (seriam 198): são 18 gatilhos de acerto.
- A disputa é **guardada na abertura** da oferta. Assim o aviso do Pregão vale até o fechamento, mesmo que o ciclo vire no meio da oferta.
- O setor disputado é sorteado sem olhar a previsão da Euforia. No Pregão, a Euforia prevista pode cair num setor disputado: aí o jogador escolhe entre o bônus de 2% e a perda de 2%.
- Não entrou a reputação com o rival (extra opcional da D21): nenhum teste cobre a ação, e a disputa já funciona sem ela.

## Como é montado (`disputa()` em `gera_mod.py`, contagem em `rivais.py`)
- **Rivais vivos:** um gatilho novo por rival espera a marca de presença (camada 1) e soma 1 num contador; quando o rival é derrotado, outro tira 1. Num save da v1.1, a marca de presença já está ligada e o gatilho novo conta no primeiro carregamento. Um par de gatilhos liga e desliga a marca "há rival" pelo contador; ao desligar, apaga a disputa.
- **Sorteio:** toda entrada na Calmaria (e o início do ciclo) liga o pedido; com rival, ele sorteia o setor disputado e liga as marcas "livre" dos outros dois. Sem rival, o pedido espera.
- **Pregão:** o pedido de aviso fica ligado até haver Era 4. Quem chega ao Pregão recebe o aviso do ciclo em curso.
- **Abertura:** um gatilho por oferta detecta a oferta em andamento e pede a foto da disputa; é rearmado junto com a detecção do fechamento, 5 s depois dele. A resposta liga "abriu disputada" ou "abriu livre"; nas Eras 3 e 4, a disputada manda o telegrama.
- **Fechamento:** a detecção do fechamento liga, junto com a marca de sempre, uma marca de passagem do acerto. O acerto lê "abriu disputada" ou "abriu livre", paga e avisa. Sem foto (nenhum rival), a marca fica ligada até a próxima abertura, que a apaga antes de pedir a foto.
- **Jornal:** um artigo por setor, pelo rastreador de marca, quando o setor fica disputado. Imagem: a da Euforia do setor.
- **Tooltip (Era 4):** setor disputado e uma linha por rival vivo, com o nome lido do perfil.

GUIDs novos: 3000–3012 (contador, marcas, artigos), 3020–3059 (marcas por oferta), 3060–3167 (gatilhos; 3070–3095 em `rivais.py`), 3200–3222 (textos; 3220–3222 só na versão rápida). Nenhum GUID nem texto da 1.1 mudou (comparação dos dois builds). 151 assets novos: 82 gatilhos, 45 marcas, 20 textos, 3 artigos, 1 contador.

**Versão rápida:** um aviso "Versão de teste: setor disputado sorteado (setor)" a cada sorteio. Aporte pequeno: −100/+50, −200/+100, −300/+150.

## Testes (18/12/2026, partidas "Sonda Bolsa 12" e "Sonda Bolsa 13", versão rápida)
- [x] Validador (`valida_mod.py`) no build normal e no rápido: 0 erros, 0 avisos
- [x] Sandbox com rivais (Wibblesock, O'Mara, Qing), versão rápida: aviso de teste do sorteio a cada Calmaria
- [x] Oferta aberta no setor disputado: acerto negativo no fechamento (Plantações P, −100); num setor livre, positivo (Mineração P, +50). Saldos conferidos
- [x] Era 3: telegrama depois de abrir a oferta no setor disputado; acerto "Oferta disputada" no fechamento
- [x] Era 4: aviso do Pregão no sorteio ("O quadro do Pregão mostra as casas rivais despejando dinheiro na mineração…"); tooltip com "Setor disputado: Mineração" e os três rivais, com ícones
- [ ] Artigo "Magnatas brigam…" no jornal (não apareceu nos ciclos vistos; a edição especial do Pânico apareceu)
- [x] Partida sem rivais (modo criativo): sorteio da Calmaria sem aviso de disputa; oferta paga o retorno base, sem acerto. O modo criativo não cobra o aporte e conclui o evento na hora
- [ ] Save da 1.1 com rivais: a contagem pega no primeiro carregamento e a disputa começa na Calmaria seguinte
- [x] Aviso de boas-vindas ao construir o Escritório (com e sem rivais)
- [x] Melhorias: Escritório → Sala do Telégrafo → Pregão, sem obra

**Achado da entrega de mercadorias:** na versão rápida (preparação de 30 s) as carroças não chegam a tempo: a madeira sai do armazém e a entrega fica em 0. Com um build de teste de 300 s (a preparação da versão normal), 10 de madeira entraram em cerca de 80 s (10/30, confiança 100 → 133). A entrega funciona; o limite é só o tempo da versão rápida. É preciso estrada ligando o prédio ao armazém: sem ela, o rótulo é "Nenhum armazém ao alcance".

## Riscos
- **Gatilho de abertura:** se a detecção da oferta em andamento não for rearmada a tempo, a oferta seguinte sai sem foto e sem acerto (neutro, não quebra nada).
- **Ícone do rival no tooltip:** o GUID do perfil foi usado como ícone; se não funcionar, troca-se por um ícone do jogo.
- **Dois avisos no fechamento:** o de sempre e o do acerto. Se incomodar, dá para juntar dobrando os gatilhos de pagamento.
