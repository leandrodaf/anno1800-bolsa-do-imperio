---
tipo: conteúdo
status: ideia
tags: [conteúdo, jornal, texto]
---

# 📰 Manchetes de Jornal

← [[Fluxo da Informação]] · [[Eventos de Mercado]]

Rascunhos de texto no tom do jogo (a *Anno Chronicle*). O tom fica mais preciso a cada era.

## Era 1 — Boatos
Na v1.1 (D38), um boato por setor: "Conversa no cais: os trilhos são a próxima corrida do ouro", "Boato no porto: o minério vai valer ouro" e "Marinheiros juram que o café vai valer ouro". Textos em `mod/tools/textos_v03.py` (`TEXTOS_BOATOS`).

> **"Marinheiros juram que o café vai valer ouro"**
> Nas tavernas do cais só se fala nisso. Se é verdade, ninguém sabe.

> **"Mau agouro nos escritórios da cidade"**
> Comerciantes andam nervosos. Algo vem por aí — ou talvez seja só o tempo.

## Era 2 — Boletim Comercial
> **BOLETIM COMERCIAL — "Ferrovias em alta, dizem os corretores"**
> O Escritório de Corretagem espera forte procura por títulos ferroviários nas próximas semanas.

> **BOLETIM COMERCIAL — "Prudência recomendada no setor bancário"**

## Era 3 — Telégrafo
> **TELEGRAMA URGENTE — "Euforia dos trilhos confirmada em três praças"**
> Duração estimada: curta. Confiança do escritório: alta.

## Era 4 — Pregão
> **EDIÇÃO EXTRA — "PÂNICO NO PREGÃO: Casa Fairweather fecha as portas"**
> A fila em frente aos bancos dobra a esquina. Investidores exigem respostas.

> **"Fim da tempestade: mercado volta à calmaria"**

## Regras de texto
- Uma manchete por **virada** de fase, nunca por edição normal. Ver [[Regras Anti-Tédio]].
- Cada virada de fase tem uma **notificação lateral** (uma linha, na hora) e um **artigo de registro** no jornal normal (decisão D29). O artigo pode sair depois que a fase acabou, e a mesma edição pode trazer duas viradas: escrever no passado.
- Só a **entrada no Pânico** ganha **edição especial**, com o tom mais alto.
- Texto fixo por fase: o texto dinâmico mostra sempre o valor de agora, inclusive em edição arquivada (testado).
- A edição especial tem espaço para mais de um artigo: a previsão, o resultado dos rivais ([[Rivais na Bolsa]]) e o efeito leve da fase ([[Ciclo de Mercado#Fases]]). Nas demais viradas, a previsão vai na notificação.
- Texto base em inglês, com versão PT-BR escrita junto (decisão D17).
- Nomes de empresas e pessoas: sempre fictícios. Ver [[Personagens]].
