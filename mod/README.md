# Imperial Exchange (Bolsa do Império): o mod

Código do mod de verdade. O desenho está no vault (`../vault/`); os mods de teste descartáveis ficam em `../sondas/`.

## Como gerar
```bash
python3 mod/tools/gera_mod.py
```
Sai em `mod/build/[Gameplay] Imperial Exchange (Bolsa do Imperio)/`, com o pacote de textos em português numa subpasta.

Versão de teste, com tempos curtos e o prédio liberado desde o início, no menu dos Fazendeiros:
```bash
python3 mod/tools/gera_mod.py --rapido --saida mod/build-rapido
```

Conferir antes de levar ao jogo:
```bash
python3 mod/tools/valida_mod.py "mod/build/[Gameplay] Imperial Exchange (Bolsa do Imperio)" --faixa 2001300000 2001309999
```

## Arquivos
| Arquivo | O que é |
|---|---|
| `tools/gera_mod.py` | Gera o mod inteiro (v1.0) e copia as artes, o modelo da Bourse e os créditos. Todos os números de rascunho (⚠️) estão no bloco `NUMEROS`; a versão rápida, no bloco `RAPIDO` |
| `tools/textos_v03.py` | Textos em inglês (base) e português, por chave (D17). Valores de dinheiro entram por marcadores (`{APORTE}`, `{VALOR}`...) que o gerador preenche com os números da versão |
| `tools/rivais.py` | Módulo dos rivais (D8): presença, falas na virada de fase e textos, chamado pelo gerador |
| `tools/valida_mod.py` | Validador estático: XML, faixa e unicidade de GUIDs, referências, textos e regras do projeto |
| `tools/arte.py` | Converte as artes de `arte/fontes/` (PNG gerados no estilo do jogo) para `arte/dds/` (DDS em três tamanhos): recorte, fundo verde para transparência, sépia da obra planejada, símbolos das notificações. `--previa pasta` grava PNGs para conferir |
| `tools/andaime.py` | Monta o prédio em obra das Fases 1 e 2 (D35): lê os `.cfg` da Bourse e grava cópias com andaimes, guindastes e material de obra do jogo base em `arte/andaime/`. O modelo do jje1000 não muda. Rodar de novo só se mudar a posição das peças |
| `tools/capa.py` | Capa do mod.io (1920x1080) a partir de `arte/fontes/capa_modio.png`, com o título desenhado em fonte de verdade. Saída em `publicacao/` |
| `arte/andaime/` | Saída do `andaime.py`: os quatro `.cfg` de obra (com e sem a cúpula dourada) e cópias dos `.ifo` e `.fc` com o nome novo |
| `arte/bourse/` | Modelo 3D da "Bourse – Stock Exchange", do jje1000, copiado sem alteração, com o `LEIA-ME.md` da autorização (D18, D23) |
| `publicacao/` | Página do mod.io (inglês e português), resumo, tags, créditos (o gerador copia para o mod), problemas conhecidos, capa e galeria |
| `tools/gera_mod_v02.py`, `tools/textos_v02.py` | A v0.2 como foi testada, para consulta. Não são mais usados |
| `tools/gera_mod_v01.py`, `tools/textos_v01.py` | A v0.1 como foi testada, para consulta. Não são mais usados |

## O que a v1.0 acrescenta
- Dificuldade pela receita da partida (farta, média, escassa) na perda do Pânico e no bônus da Euforia (D14).
- Modelo da Bourse nas três fases, com cúpula dourada durante uma oferta (D33).
- Artes próprias: telas das ofertas, retirada do retorno, jornal, obra, ícones do prédio, dos setores e dos efeitos, retrato do Sr. Whitcombe e símbolos nas notificações (D33, D34).
- Prédio em obra nas Fases 1 e 2: andaimes, guindastes e material de obra do jogo base em volta da Bourse (D35, `tools/andaime.py`).
- Seis especialistas temáticos nas faixas de confiança 300 (incomum) e 400 (raro) das ofertas de setor (D36). A faixa paga o dinheiro e uma carta invisível; um gatilho troca a carta pelo especialista num entreposto do Velho Mundo e avisa pelo Boletim. A recompensa da oferta não entrega itens sozinha (testado).
- Pagamentos em GUIDs novos (G(1400)–G(1498)); G(1260)–G(1358) aposentados.
- Para gerar as artes de novo: `python3 mod/tools/arte.py`, depois `gera_mod.py`.

## O que a v0.3 tem
- **Três setores** (D24, D25), cada um com pequena, média e grande: Ferrovias (Linha Férrea Costeira, Ferrovia Transcontinental, Grande Tronco Imperial), Mineração (Carvoarias do Norte, Garimpo do Novo Mundo, Consolidada Mineira Imperial) e Plantações (Casa Exportadora de Café, Sindicato da Borracha, Truste das Plantações). Cada fase da Bolsa mostra os tamanhos da sua era (D27).
- **Euforia setorial** (D32): na entrada da Calmaria o jogo sorteia o setor da próxima Euforia, e o Boletim o anuncia com a precisão da era. O Pânico seguinte atinge o mesmo setor. Só o setor da fase ganha bônus ou leva perda; os outros fecham no retorno base. O painel mostra a fase com o setor ("Euforia da Mineração") e o tooltip mostra a próxima Euforia prevista.
- **Títulos do Tesouro**: quarta categoria, sem mercadorias, retorno fixo (+4%) nas quatro faixas e sem fechamento pelo ciclo.
- **Efeito leve por setor**: +5% de produtividade nas indústrias do setor em alta (Mineração: minas; Plantações: fazendas do Novo Mundo).
- **Números nos textos** saem do gerador: a versão rápida cita os valores dela.
- **Início à prova de save antigo:** o ciclo começa pela marca de era, uma vez só. Estado do ciclo com GUIDs novos (os da v0.2 estão aposentados; ver o mapa da faixa no gerador).

## O que a v0.2 tinha
- **Três fases da Bolsa** (D28), por melhoria (ferramenta Melhorar ou atalho U com o prédio selecionado): Escritório de Corretagem → Sala do Telégrafo (liberada com Engenheiros e uma usina a óleo; obra com vigas, janelas e mão de obra de Artesãos) → Pregão (liberado com Investidores; obra com concreto, janelas e mão de obra de Engenheiros). Visual provisório: etapas do Tribunal.
- **Ofertas por fase** (D27): Pequena (50.000) no Escritório; mais a Média (200.000) na Sala do Telégrafo; mais a Grande (1.000.000) no Pregão. O bônus da Euforia encolhe a cada era, porque a informação melhora; a perda do Pânico não.
- **Previsão por era:** acerta 65% no Escritório, 85% na Sala do Telégrafo, 95% no Pregão.
- **Painel:** a linha de baixo do título mostra a fase do mercado (com a faixa de duração na era 3 e os minutos na era 4). O tooltip do menu de construção mostra mercado, duração, previsão, confiança e dividendos de ações de ilhas.
- **Textos próprios na tela de ofertas** (`EventUITexts`) e ícone de jornal nas notificações.
- **Efeito leve das fases** (D11): +5% de produtividade na indústria pesada e nas minas durante a Euforia; −5 de satisfação dos Investidores durante o Pânico. Ainda não verificado no jogo.
- **Rivais** (D8): falas dos rivais presentes na partida a cada virada para Euforia ou Pânico.

## O que a v0.1 tinha
- **Escritório de Corretagem** (Fase 1 da Bolsa): monumento com a tela de ofertas, liberado com o primeiro Artesão, no menu dos Artesãos.
- **Ciclo de mercado:** Calmaria → Euforia das Ferrovias → Pânico (40%) ou Calmaria. Duração sorteada por fase.
- **Boletim:** notificação lateral a cada virada, com previsão que acerta 65%; artigo no jornal normal pelo rastreador de marca; edição especial só na entrada no Pânico (D29).
- **Uma oferta:** Linha Férrea Costeira (pequena), aporte de 50.000. Fecha com 54.000 a 58.000 conforme a preparação, mais 10.000 na Euforia ou menos 19.000 no Pânico.

## Teste da v0.3 no jogo (17/12/2026, versão rápida)
- Partida "Sonda Bolsa 6", que vinha da v0.2 com o Pregão pronto: o ciclo novo começou sozinho ao carregar.
- **Passou:** quatro categorias na tela de ofertas, cada uma com o seu fundo; mercadorias de cada setor; Tesouro sem mercadorias (abre direto, sem preparação, e paga o retorno fixo uma vez: +10.400); aviso do setor na Calmaria e linha "Próxima Euforia prevista" no tooltip (três previsões, três acertos); "Euforia das Plantações" e "Pânico nas Ferrovias" no painel e nos avisos; edição especial do Pânico das Ferrovias; fechamento com bônus no setor em alta (+200), perda no Pânico do setor (−3.800) e retorno base com outro setor agitado (sem ajuste); troca de setor de uma Calmaria para outra; falas dos rivais neutras; log sem erros.
- **Corrigido:** o Tesouro com uma faixa de prêmio só concluía sem mostrar recompensa e travava o prédio. Agora usa o mesmo prêmio nas quatro faixas. O prêmio da oferta travada foi pago depois da correção, além do novo (efeito só desse save).
- **Versão rápida com valores menores** (aportes de 5.000, 10.000 e 15.000), na proporção da versão normal, porque a partida de teste não tem dinheiro.
- **Não verificado:** o efeito leve (ainda sem Trabalhadores, Investidores ou fazendas na ilha de teste) e a versão normal.
- Notificações da v0.2 guardadas no save aparecem em branco na lista: os textos mudaram de GUID. As novas aparecem com texto.
- Captura: `teste-v03-setores.jpg`. Detalhes no vault: Questões Técnicas em Aberto, seção "Protótipo v0.3 no jogo".

## Teste da v0.2 no jogo (17/12/2026, versão rápida)
- **Passou:** as duas melhorias e as três fases, cada uma com as suas ofertas; ciclo e fechamento continuando depois da melhoria; textos próprios na tela de ofertas; fase do mercado no painel e no tooltip, com a previsão de cada era; fechamento no Pânico (−7.600 na Média; era a pendência da v0.1), na Euforia (era 4: +400, +600, +1.000) e na Calmaria; nenhum pagamento em dobro; falas dos rivais; edição especial do Pânico.
- **Retirado:** o "capital aplicado" no tooltip. As ações do gatilho principal de um gatilho com subgatilho não rodaram de forma confiável. Toda ação fica no subgatilho.
- **Não verificado:** o efeito leve (a ilha de teste não tem Trabalhadores nem Investidores; o alvo de teste da versão rápida ficou sem mão de obra) e a versão normal.
- Na versão rápida, os textos de fechamento citavam os valores da versão normal (resolvido na v0.3).
- Captura: `teste-v02-pregao.jpg`. Detalhes no vault: Questões Técnicas em Aberto, seção "Protótipo v0.2 no jogo".

## Teste da v0.1 no jogo (17/12/2026, versão rápida)
- **Passou:** prédio, custo, ciclo nas três fases, notificações com previsão, artigos no jornal, edição especial no Pânico, pacote em português, fechamento na Calmaria (sem ajuste) e na Euforia (+10.000), retirada do retorno base (54.000) na tela do prédio.
- **Corrigido:** o rearme por tempo do gatilho de fechamento deixava passar a oferta seguinte. Agora `T_OFERTA` (G(76)) e `T_REARMA` (G(75)) se registram um ao outro. G(71) não deve ser reusado: é o gatilho antigo, que fica nos saves de teste.
- **Não observado:** fechamento no Pânico (−19.000).
- **Pendente:** textos fixos da Feira Mundial na tela de ofertas e ícone da notificação.
- Detalhes no vault: Questões Técnicas em Aberto, seção "Protótipo v0.1 no jogo".

Para levar ao jogo, copiar a pasta gerada por cima da instalada com `cp -rT` (sem apagar antes). Na versão rápida, Euforia e Pânico duram mais que a oferta, para dar tempo de abrir uma oferta dentro da fase.

## GUIDs
Faixa 2.001.300.000–2.001.309.999, livre na lista anno-mods/GuidRanges em 17/12/2026. Reserva pedida em 17/12/2026 pelo pull request anno-mods/GuidRanges#179 (https://github.com/anno-mods/GuidRanges/pull/179), aguardando aceite.
