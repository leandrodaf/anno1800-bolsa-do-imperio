---
tipo: sistema
status: rascunho
tags: [sistema, informação, ux, núcleo]
---

# 📡 Fluxo da Informação

← [[00 - Home]] · Mapa: [[Mapa - Fluxo da Informação.canvas|fluxo da informação]]

> **Este é o coração do mod.** O jogador não pergunta "quanto vou ganhar?", pergunta **"o que eu sei?"**.

## Pergunta central
Como o jogador descobre se um investimento está bom — em cada época — **sem tela nova e sem virar tarefa**?

## Os 5 canais (todos vanilla)
| Canal | O que carrega | Quando aparece | Frequência |
|---|---|---|---|
| 📰 **Jornal** | Boatos, Boletim Comercial, manchetes de pânico | Artigo de registro na edição normal seguinte a cada virada; edição especial só na entrada no Pânico | Baixa |
| 🖱️ **Tooltip da Bolsa** | Fase atual, próxima fase, confiança, retorno | Quando o jogador quiser olhar | Sob demanda |
| 🔔 **Notificação** | "O mercado virou" com a fase nova e o setor, "Empreendimento concluído" | A cada virada de fase e nos momentos-chave | Baixa |
| 🥧 **Pizza de ações** | Retorno das ações de ilhas | Ao abrir a pizza (já existe) | Sob demanda |
| 💼 **Painel da Bolsa** | Ofertas disponíveis, aporte, prazo restante | Ao abrir o prédio ([[Ofertas da Bolsa]]) | Sob demanda |

> ✅ **Decisão D29 (2026-12-17), que revisa a D13:** a virada de fase é avisada por **notificação lateral**, na hora, e registrada por um **artigo no jornal normal**. A **edição especial** fica só para a **entrada no Pânico**.
> 🧪 Testado na sonda C: a edição especial sempre abre a tela; a notificação e o artigo comum não interrompem. O jornal normal sai a cada 30–120 min, então o artigo é registro do que houve, não aviso. O texto dinâmico mostra sempre o valor de agora: cada fase tem a sua notificação e o seu artigo, com texto fixo. O artigo sai sozinho quando a marca da fase é destravada (rastreador de marca do jogo, testado). → [[Questões Técnicas em Aberto#Resultado das sondas B e C]]

E um canal **indireto**: o resultado real (moedas, itens) que aparece no saldo e no inventário.

## A escada das eras
| Era | Camada | Fonte histórica | Canal principal | Precisão |
|---|---|---|---|---|
| [[Era 1 - Boatos\|1]] | Fazendeiros / Operários | Conversa no porto, cartas, navios | Jornal (boato vago) | baixa |
| [[Era 2 - Boletim Comercial\|2]] | Artesãos | Jornais com página comercial | Jornal (boletim) | média |
| [[Era 3 - Telégrafo\|3]] | Engenheiros | Telégrafo | Tooltip | alta |
| [[Era 4 - Pregão\|4]] | Investidores | Ticker (fita de cotações) | Tooltip contínuo | muito alta |
| [[Era 5 - Análise\|5]] | Estudiosos | Pesquisa / estatística | Item de especialista | bônus |

Valores em [[Precisão da Previsão]].

## A regra de ouro
> **Quanto mais você sabe, menor a margem.**

Historicamente, quando o telégrafo deixou os preços iguais em todo lugar, muitas bolsas regionais sumiram: a vantagem de quem sabia antes acabou. No mod:
- Era 1: muita incerteza, **retornos altos** quando acerta.
- Era 4: quase certeza, **retornos baixos e estáveis**.

Isso **equilibra o fim de jogo sozinho** e evita o dinheiro infinito.
→ [[História - Informação Financeira no Século XIX]]

## Três perguntas que o jogador consegue responder
1. **"O mercado vai bem?"** → fase atual (jornal na Era 1–2, tooltip na Era 3+)
2. **"O que vem depois?"** → previsão + confiança
3. **"Meu dinheiro está rendendo?"** → retorno no tooltip / saldo / itens recebidos

## Ligações
- [[Bolsa do Império (Prédio Central)]]
- [[Ciclo de Mercado]]
- [[Regras Anti-Tédio]]
- [[Manchetes de Jornal]]
