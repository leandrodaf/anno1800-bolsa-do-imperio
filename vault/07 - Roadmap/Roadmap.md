---
tipo: roadmap
status: rascunho
tags: [roadmap]
---

# 🛣️ Roadmap

← [[00 - Home]]

## Fase 0 — Ideação
- [x] Pesquisa de lacunas no mod.io → [[Pesquisa no mod.io]]
- [x] Mapear sistemas vanilla → [[Sistemas Vanilla Reaproveitados]]
- [x] Visão e pilares → [[Visão do Mod]], [[Pilares de Design]]
- [x] Revisão do vault e propostas para as lacunas → [[Propostas para as Lacunas]]
- [x] Decidir como o jogador investe (D7) → [[Ofertas da Bolsa]]
- [x] Fechar as lacunas de design (D8–D19) → [[Registro de Decisões]]
- [x] Revisar a estrutura de [[Precisão da Previsão]] (números ainda são rascunho)
- [x] Fechar P12 e P15–P17 (D21–D24) → [[Registro de Decisões]]
- [x] Nomes do catálogo (D25) → [[Catálogo de Empreendimentos]]
- [x] Liberar os mods de sonda (D26) e montar a sonda A → [[Questões Técnicas em Aberto#Sondas]]
- [ ] Completar [[Eventos de Mercado]] (falta o evento de queda da Mineração) e os textos das ofertas

## Fase 1 — Investigação técnica
- [x] Extrair `assets.xml` → [[Achados nos Arquivos do Jogo]]
- [x] Estudar mods open source → [[Mods Open Source de Referência]]
- [x] Responder por leitura as 7 [[Questões Técnicas em Aberto]] (5 respondidas, 2 parciais)
- [x] Rodar a sonda A no jogo (T1, T2, T4, T13) e anotar o resultado → [[Questões Técnicas em Aberto#Resultado da sonda A]]
- [x] Decidir P20 (tamanho por era) e P21 (passagem de fase da Bolsa): D27 e D28 → [[Registro de Decisões]]
- [x] Testar o que ficou de fora da D28: melhoria pela barra de construção, fase seguinte travada, custo em materiais → [[Questões Técnicas em Aberto#Resultado da sonda A]]
- [x] Montar e rodar a sonda B (ciclo: T3, T7) e a sonda C (jornal e tooltip: T5, T6, T12) → [[Questões Técnicas em Aberto#Resultado das sondas B e C]]
- [x] Jornal sem interromper: testado. A edição especial sempre abre a tela; notificação lateral e artigo no jornal normal não interrompem; o artigo sai sozinho pelo rastreador de marca → [[Questões Técnicas em Aberto#Resultado das sondas B e C]]
- [x] Decidir como avisar a virada de fase: D29 (notificação lateral + artigo no jornal normal; edição especial só na entrada no Pânico) → [[Registro de Decisões]]
- [ ] Reservar faixa de GUIDs (GuidRanges): 2.001.300.000–2.001.309.999, pedida em 17/12/2026 no [pull request 179](https://github.com/anno-mods/GuidRanges/pull/179), aguardando aceite

## Fase 2 — Protótipo mínimo (v0.1)
Código em `mod/` (gerador, textos e validador). Testado no jogo em 17/12/2026 → [[Questões Técnicas em Aberto#Protótipo v0.1 no jogo]]
- [x] Bolsa Fase 1 (Escritório de Corretagem)
- [x] [[Ciclo de Mercado]] com 3 fases (Calmaria, Euforia, Pânico)
- [x] Boletim por notificação lateral a cada virada de fase, com artigo de registro no jornal normal e edição especial no Pânico ([[Era 2 - Boletim Comercial]])
- [x] Uma oferta de ponta a ponta: um setor, um tamanho, bônus e perda pelo ciclo ([[Ofertas da Bolsa]]). Fechamento na Calmaria e na Euforia testados; no Pânico, testado na v0.2
- [x] Textos da Feira Mundial que sobram na tela de ofertas e ícone da notificação (resolvidos na v0.2)

## Fase 3 — Informação completa (v0.2)
Pacotes, sondas e ordem → [[Plano da v0.2]]. Testada na versão rápida em 17/12/2026 → [[Questões Técnicas em Aberto#Protótipo v0.2 no jogo]]
- [x] Fases 2 e 3 da Bolsa, com visual provisório do Tribunal
- [ ] Modelo da Bourse na Fase 3 (decisão D18): depende dos arquivos dela no projeto
- [ ] Efeito leve das fases para quem só construiu a Bolsa (decisão D11): montado, não verificado no jogo
- [x] Tooltip-painel (sem "capital aplicado", D31)
- [x] Integração com [[Ações de Ilhas]]: dividendos no tooltip; compra de fatias fica com o aviso do jogo base
- [x] Rivais de IA como investidores no jornal e nas notificações (D8) → [[Rivais na Bolsa]]
- [ ] Teste da versão normal no jogo

## Fase 4 — Catálogo completo (v0.3)
Pacotes e testes → [[Plano da v0.3]]. Testada na versão rápida em 17/12/2026 → [[Questões Técnicas em Aberto#Protótipo v0.3 no jogo]]
- [x] Os três setores da v1 (Ferrovias, Mineração, Plantações) em todos os tamanhos → [[Catálogo de Empreendimentos]]
- [x] Carteira automática ("Títulos do Tesouro"), como categoria de retorno fixo (D32)
- [x] Euforia setorial, com o setor da próxima Euforia previsto pelo Boletim (D32)
- [ ] Efeito leve por setor e versão normal: montados, não verificados no jogo

## Fase 5 — Lançamento (v1.0)
**← estamos aqui.** Pacotes e o que fica fora → [[Plano da v1.0]]
- [ ] Dificuldade pela receita da partida (decisão D14)
- [ ] Textos em inglês (base) e pacote PT-BR (decisão D17); alemão se houver tradutor
- [ ] Crédito ao jje1000 pelo modelo da Bourse: página, arquivo de créditos e descrição do prédio (decisão D18)
- [ ] Compatibilidade (Bourse, New Horizons)
- [ ] Página com o inglês na frente e seção em português; título "Imperial Exchange (Bolsa do Império)" (decisões D19 e D20)
- [ ] Publicar no mod.io, como mod para um jogador (decisão D16)

## Depois da v1
- [x] **v1.1 (publicada em 18/12/2026):** Boatos da Era 1 (D38) e efeito leve verificado → [[Plano da v1.1]]
- ⏸️ Multiplayer e co-op: despriorizados em 2026-12-17, a pedido do Leandro. Sem trabalho nem teste até segunda ordem → [[Registro de Decisões]]
- [ ] **v1.2 (montada, aguarda teste):** oferta disputada pelos rivais (D21, D39) → [[Plano da v1.2]]
- [ ] Setores de Energia e Navegação; variantes de DLC
- [ ] [[Empreendimentos#Extra futuro: expedições|Empreendimentos via expedições]]
