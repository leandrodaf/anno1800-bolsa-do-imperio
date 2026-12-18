---
tipo: plano
status: testado na versão rápida
tags: [roadmap, v0.2]
---

# Plano da v0.2: informação completa

Escrito em 17/12/2026, depois do teste da v0.1 no jogo. A v0.2 é a [[Roadmap#Fase 3 — Informação completa (v0.2)|Fase 3 do Roadmap]]. O código continua em `mod/` (gerador, textos e validador), na mesma faixa de GUIDs.

## Estado em 17/12/2026
Construída e testada na versão rápida → [[Questões Técnicas em Aberto#Protótipo v0.2 no jogo]]
| Pacote | Estado |
|---|---|
| A. Fases 2 e 3 | ✅ Melhorias, ofertas por fase e ciclo depois da melhoria. Visual ainda é o do Tribunal (modelo da Bourse pendente) |
| B. Tooltip-painel | ✅ Fase no painel (linha de baixo do título) e no tooltip, com previsão e confiança. Sem "capital aplicado" (D31) |
| C. Efeito leve | Montado com buff por gatilho (`ActionBuff`); não verificado no jogo |
| D. Rivais no texto | ✅ Falas na virada para Euforia e Pânico |
| E. Ações de Ilhas | Dividendos no tooltip das eras 3 e 4. A compra de fatias já é avisada pelo jogo base. O comentário da Era 2 não entrou |
| Sobras da v0.1 | ✅ Fechamento no Pânico, textos da Feira, ícone. Falta: versão normal no jogo; GUIDs aguardando o aceite |

## Antes de começar: o que sobrava da v0.1
| Item | Como fechar |
|---|---|
| Fechamento no Pânico (−19.000) não observado | Na versão rápida, abrir a oferta logo depois da edição especial do Pânico e esperar o fechamento |
| Versão normal não testada no jogo | Partida de teste com Artesãos: o Escritório deve aparecer no menu dos Artesãos só depois do primeiro morador |
| Textos fixos da Feira Mundial na tela de ofertas | Sonda: achar os GUIDs desses textos e ver se dá para trocá-los só no nosso prédio. Se não der, escrever textos neutros que sirvam aos dois |
| Ícone da notificação (hoje um campo de flores) e imagem do artigo | Escolher ícone e imagem do jogo base com tema de comércio ou ferrovia |
| Segundo artigo da edição especial | Conferir na tela se ele aparece; se não, juntar os dois num só |
| Faixa de GUIDs pedida, ainda não aceita | [Pull request 179](https://github.com/anno-mods/GuidRanges/pull/179) aberto em 17/12/2026; acompanhar o aceite |

## Pacotes da v0.2
Cada pacote pode ser feito por um agente em paralelo, depois das sondas que ele pede. O gerador ganha um módulo por pacote.

### A. Fases 2 e 3 da Bolsa
- **Sala do Telégrafo** (Engenheiros + eletricidade) e **Pregão** (Investidores), como melhorias do Escritório (D28). Cada fase declara a sua categoria de oferta (D27): Fase 2 com a oferta média e Fase 3 com a grande, ainda só de Ferrovias.
- Visual: etapas 2 e 3 do Tribunal (D22) como provisório. O modelo da Bourse (D18, D23) entra quando os arquivos dela estiverem no projeto. O download no Nexus é do Leandro.
- Já testado nas sondas: travar a fase seguinte até a era certa, cobrar materiais e mão de obra na passagem, e manter a oferta em andamento durante a melhoria.
- Novo a testar: o ciclo e o fechamento continuam funcionando quando o prédio muda de fase (o gatilho de início lê "Escritório construído"; a fase nova é outro GUID).

### B. Tooltip-painel
- Fase do mercado no **título do painel** do prédio e no **tooltip do menu de construção** (testado na sonda C).
- Tempo restante pelo contador de minutos (`C_MIN`), com faixa "curta, média, longa".
- A partir da Fase 2: previsão e confiança no tooltip, com a precisão de cada era ([[Precisão da Previsão]]).
- ~~Capital aplicado em milhares~~: retirado no teste (D31).

### C. Efeito leve das fases (D11)
- Para quem tem a Bolsa e não abriu oferta: um efeito pequeno e temporário em cada fase ([[Sugestões para as Pendências]]: procura maior na Euforia, satisfação dos Investidores menor no Pânico, por volta de 5% ⚠️).
- **Sonda antes:** um artigo que sai pelo rastreador de marca pode carregar o efeito de jornal do jogo? Se não, testar um buff aplicado por gatilho.

### D. Rivais no texto (D8)
- Um sorteio de resultado por rival a cada fechamento de fase, sem dinheiro de verdade.
- Nome do rival pela API de texto (testado: só o nome vem do jogo). Setor e posição de cada rival ficam em marcas e contadores do jogador.
- Vai no artigo de registro da virada e no segundo artigo da edição especial do Pânico ([[Rivais na Bolsa]]).

### E. Ações de Ilhas com informação
- Era 2: o jornal comenta quando uma ilha rival prospera ou definha.
- Era 3: o tooltip da Bolsa lista as suas ações e o retorno.
- Era 4: aviso quando um rival compra fatias das suas ilhas.
- **Sonda antes:** o contador `ShareTraded` (sem exemplo de uso no jogo) e o que a API de texto lê sobre ações. Se a sonda falhar, este pacote fica para depois da v0.2. → [[Ações de Ilhas]]

## Ordem
1. Fechar o que sobra da v0.1 e rodar as sondas de C, E e dos textos da Feira, juntas num mod de teste.
2. Pacotes A e B em paralelo (não dependem de sonda).
3. Pacotes C, D e E conforme o resultado das sondas.
4. Validar sem o jogo (`valida_mod.py`) e testar no jogo na versão rápida, depois na normal.

## Ligações
- [[Roadmap]] · [[Registro de Decisões]] · [[Questões Técnicas em Aberto#Protótipo v0.1 no jogo]] · [[Questões Técnicas em Aberto#Protótipo v0.2 no jogo]]
- [[Bolsa do Império (Prédio Central)]] · [[Ciclo de Mercado]] · [[Ofertas da Bolsa]]
