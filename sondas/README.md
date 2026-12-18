# Sondas: mods de teste descartáveis

Mods pequenos para responder, dentro do jogo, o que a leitura dos arquivos não resolve.
Não são o mod de verdade. Usam a faixa de GUIDs de testes pessoais (2.001.000.000 a 2.001.009.999) e **nunca devem ser publicados**.

| Sonda | Pasta | Responde | Situação |
|---|---|---|---|
| A. Monumento e ofertas | `[Teste] Bolsa - Sonda A/` | T1, T2, T4, T13, a trava de ofertas e as decisões D27 e D28 | **rodou em 17/12/2026**, em três rodadas |
| B. Ciclo | `[Teste] Bolsa - Sonda B/` | T3, T7 | **rodou em 17/12/2026** |
| C. Jornal e tooltip | `[Teste] Bolsa - Sonda C/` | T5, T6, T12 | **rodou em 17/12/2026**, em duas rodadas |

Os arquivos são gerados por scripts. Para mudar algo, edite o script e rode de novo:

```bash
python3 sondas/tools/gera_sonda_a.py
```

```bash
python3 sondas/tools/gera_sondas_bc.py
```

A sonda C lê as marcas e os contadores da sonda B: as duas precisam estar ativas juntas.

## Cuidados antes de instalar

- **Use uma partida nova, só para o teste.** Um gatilho fica gravado no save no momento em que é registrado e continua lá mesmo depois que o mod é removido.
- Não salve por cima de uma partida que você queira manter. O jogo salva sozinho ao sair para a tela de título.
- Enquanto a sonda estiver ativa, a Feira Mundial de qualquer partida ganha as categorias de teste.
- **Mods não desligam as conquistas do Ubisoft Connect.** Um gatilho que paga muito pode liberar uma conquista de verdade (aconteceu com "Gold Digger", 100.000 moedas). A versão atual paga valores pequenos.
- Ao terminar, desative: apague a pasta ou ponha `-` na frente do nome dela.
- **Salvar pelo menu grava na nuvem do Ubisoft Connect.** O save manual do teste de 17/12/2026 ("Sonda Bolsa 6 T3") ocupou um dos dez espaços de nuvem da conta.
- Na tela de nova partida, todos os DLCs aparecem com cadeado: nesta conta não dá para testar conteúdo de DLC.

## Instalar

Para a sonda A; para as outras, troque a letra nos dois caminhos.

```bash
cp -rT "/home/leandro/dev/anno1800-bolsa-do-imperio/sondas/[Teste] Bolsa - Sonda A" "$HOME/.local/share/Steam/steamapps/compatdata/916440/pfx/drive_c/users/steamuser/Documents/Anno 1800/mods/[Teste] Bolsa - Sonda A"
```

Depois de abrir o jogo, confira o log do carregador de mods. Ele deve listar a sonda e não mostrar avisos para ela:

```bash
grep -n -i "sonda\|warn\|error" "$HOME/.local/share/Steam/steamapps/compatdata/916440/pfx/drive_c/users/steamuser/Documents/Anno 1800/log/mod-loader.log"
```

## O que a sonda A tem (versão 0.6.0)

Todos usam o visual do Tribunal da campanha e custam 1.000 moedas. No menu de construção dos Camponeses ficam S4 e os quatro P1; os outros continuam declarados, fora do menu.

| Prédio | O que testa |
|---|---|
| S4 | Prédio final construído direto do menu, molde `Monument` |
| S5 | O mesmo, molde `MonumentColony` |
| S6 | O mesmo, com eletricidade declarada como zero e ajustes copiados de um mod publicado |
| S7 | O mesmo, com eletricidade obrigatória |
| X1 → X2 → X3 | Duas fases de obra e um prédio final com ofertas |
| Y1 → Y2 | Fase em obra que já declara ofertas; a fase final começa travada e um gatilho a destrava com 1 minuto |
| U1 | Usina de teste (não chegou a alimentar a S7: pede petróleo) |
| P1a → P2 | Fase pronta, com ofertas e tela de ofertas, que tem uma fase seguinte |
| P1b → P2 | A mesma fase, com a tela de obra |
| P1c → P2T | Fase pronta com ofertas cuja fase seguinte fica travada até os 10 minutos |
| P1d → P2 | Fase com obra (madeira e mão de obra) e tela de ofertas |

| Categoria | Ofertas |
|---|---|
| Sonda: Ferrovias | A (10 de madeira como produto direto, prêmio em itens do jogo), B (sem mão de obra, sem mercadoria, prêmio em moedas), C (10 de madeira por meio de um pool), D (quarta da lista) |
| Sonda: campo a campo | S (só o campo de som), V (só `MonumentVariations`), R (só texto de requisito e imagem de fundo) |
| Sonda: travas | T1 (sempre travada), T2 (travada até 1 minuto de jogo), T3 (normal) |
| Sonda: era 1 (uma oferta) | P pequena. Só os prédios P1 têm esta categoria |
| Sonda: era 2 (duas ofertas) | A mesma P pequena da era 1 e M média. Só os prédios P2 têm esta categoria |

| Gatilho | Quando | Efeito |
|---|---|---|
| G0 | 1 minuto de jogo | +7.000 e liga a "marca" (o que no mod será a fase do mercado) |
| G1 | oferta B em andamento | +1.100 |
| G2 | 30 s depois de a oferta B entrar em andamento | +2.200 |
| G3 | oferta B em andamento e marca ligada | +4.400 |
| G4 | oferta A em andamento e marca ligada | −550 |
| G6 | oferta C em andamento | +2.000, uma vez só por partida |
| G7 | oferta T3 em andamento | +3.300, e volta a valer 70 s depois |
| G8 | 10 minutos de jogo | +1.500 e destrava P2T e Y2 |
| G9 | oferta P em andamento | +1.300, e volta a valer 130 s depois |

## Resultado da primeira rodada (17/12/2026)

Jogo 18.4.1412158, quatro partidas novas no modo livre (semente 9019), uma para cada versão da sonda, da 0.1.0 à 0.4.0. As versões 0.1.0 a 0.3.0 pagavam valores maiores nos gatilhos; os números abaixo são os que foram vistos no saldo.

### Funcionou
- **Carga:** as quatro versões carregaram sem aviso e o jogo não travou em nenhum momento.
- **Prédio próprio com ofertas:** S4, S5 e X3 mostram o botão "Abrir ofertas" e abrem o painel de eventos da Feira Mundial com as nossas categorias. Dá para ter mais de um na mesma ilha.
- **Custo em moedas:** debitado ao confirmar a oferta.
- **Prêmio em moedas (T1):** entrou no saldo ao confirmar o prêmio: 6.000 e 9.000, conforme a faixa.
- **Mão de obra zero (T13):** a oferta B roda sem exigir trabalhadores.
- **Gatilhos (T4):** oferta em andamento (+100.000 na hora), espera de 30 s depois dela (+200.000), oferta em andamento com a marca ligada (+400.000), débito (−50.000), temporizador solto (+7.000 com 1 minuto).
- **Rearme:** com `ResetTrigger` de 70 s, o gatilho pagou +3.300 na primeira e na segunda rodada da mesma oferta.
- **Fases de obra:** X1 → X2 → X3 usa a tela de monumento do jogo ("Fase 2/3", requisitos, "Iniciar fase", "Concluir fase").

### Não funcionou, ou funciona diferente do esperado
- **Sem `MonumentVariations` a oferta nunca começa.** Fica em "Tempo de preparação" com o relógio parado. Foi o que travou todas as ofertas da versão 0.1.0. Dos campos testados em separado, só esse faz diferença.
- **A trava (`Locked`) não segura uma oferta.** A T1, marcada como sempre travada, apareceu liberada e rodou até o fim.
- **O painel mostra só três ofertas por categoria.** A quarta (D) nunca aparece.
- **Uma fase em obra não dá acesso às ofertas (T2).** A Y1 declara ofertas, mas o painel só mostra a obra.
- **O gatilho de "oferta ativa" só vale com a oferta em andamento,** não durante a preparação. E dispara uma vez só por partida, a não ser que tenha rearme.
- **Oferta herdada de um evento do jogo** (`BaseAssetGUID` 17006) não apareceu no painel. Causa não investigada.

### Comportamentos que valem para o desenho
- **Trava por mão de obra:** uma oferta que exige 10 trabalhadores aparece com cadeado ("pré-requisito de desbloqueio 3/10") até a ilha ter esse tanto. A mão de obra não é descontada da barra.
- **Sem mercadoria declarada, não há preparação:** a oferta entra em andamento na hora.
- **Mercadoria é entregue por carroça.** O estoque é debitado quando a carroça sai do armazém. Num prédio perto do armazém, os 10 de madeira chegaram em uns 25 s, a preparação terminou antes do prazo e a oferta rodou na faixa máxima (400/400). Num prédio longe, a carroça não chegou em 60 s: a madeira saiu do estoque e a oferta rodou na faixa 100/400.
- **Quantidades de 1 a 5** aparecem como "0/0" e não contam. Com 10 funcionou; o jogo usa de 25 a 100.
- **Prêmio:** cinco baús (0, 100, 200, 300, 400); o jogador escolhe um dos liberados. O prêmio espera ser recolhido e o prédio não aceita outra oferta antes disso.
- **Cancelar** durante a preparação volta à lista, sem devolver o custo.
- **Eletricidade:** a S7 mostra "Falta eletricidade", mas a oferta começou e o relógio andou mesmo assim.

## Resultado da segunda rodada (17/12/2026): P20 e P21

Versão 0.5.0, partida nova "Sonda Bolsa 5".

### Funcionou
- **Cada prédio mostra só as categorias que declara.** O P1a mostrou só "era 1"; depois de virar P2, só "era 2".
- **Categoria com uma ou com duas ofertas** aparece normalmente, com um ou dois cartões.
- **Uma fase que tem fase seguinte hospeda ofertas,** desde que o prédio use a tela de ofertas (`GUIType` `MonumentEvent`) e não tenha obra pendente. A oferta rodou até o fim no P1a.
- **A passagem de fase funciona com a tela de ofertas.** Com o prédio selecionado, o atalho de melhoria (U) inicia a fase. Ela leva 5 minutos, que é o padrão do jogo quando não há materiais declarados, e precisa de estrada até um armazém. No fim aparece "Pronto para finalizar"; U de novo troca o prédio pela fase seguinte.
- **A oferta passa junto para a fase seguinte.** Uma oferta encerrada, com o prêmio ainda a recolher, continuou lá. Uma oferta em andamento na hora da troca continuou correndo e fechou normalmente.
- **Com a tela de obra (P1b)** a mesma fase mostra "Fase 2/2", o requisito de 5 minutos e os botões "Iniciar fase" e "Concluir fase", sem acesso às ofertas.

### Atenção
- **A tela de ofertas não tem botão de melhoria.** Nesta rodada a fase só foi iniciada e finalizada pelo atalho U. A terceira rodada mostrou que a ferramenta "Melhorar" da barra também serve.
- **Sem estrada, a oferta rodou, mas a faixa ficou em 300 de 400.** Com estrada, 400. Visto uma vez.
- Nesta versão há menos ícones no menu e a barra de construção fica em outra posição: os ícones de teste começam mais à direita.

O que ficou sem teste nesta rodada foi respondido na terceira.

## Resultado da terceira rodada (17/12/2026): o que faltava da sonda A

Versão 0.6.0, partida nova "Sonda Bolsa 6", junto com as sondas B e C.

### Funcionou
- **Fase seguinte travada segura a melhoria.** Com o P2T travado, a melhoria do P1c não começa: o prédio fica em "Construção pausada" e as ofertas rodam normalmente. Quando o gatilho destravou, saiu o aviso "Novos edifícios foram desbloqueados" e a melhoria começou (o prédio saiu de "Construção pausada"). Não esperei essa fase terminar.
- **Obra com materiais na tela de ofertas (P1d).** O prédio nasce pausado, com "Abrir ofertas". Ao iniciar a melhoria ele pede a mão de obra declarada ("Mão de obra crítica", 0/5); com casas na ilha a fase terminou e o prédio virou P2. Não medi quanta madeira ele consumiu.
- **A melhoria tem botão.** A ferramenta "Melhorar" da barra de construção, ao lado de "Demolir", pinta o prédio de verde e inicia a fase com um clique. O texto dela diz "melhore seus edifícios para o próximo nível, finalize projetos". O atalho U faz o mesmo no prédio selecionado. Quando a fase fica pronta, sai o aviso "Uma fase da construção de ... foi concluída".
- **Salvar e carregar com oferta em andamento.** Salvei com duas ofertas correndo, fechei o jogo, abri e carreguei: as duas fecharam normalmente, com o prêmio à espera.
- **A mesma oferta em duas categorias.** A oferta P aparece na categoria da era 1 e na da era 2.
- **A mesma oferta em dois prédios.** As duas correm. O gatilho "oferta em andamento" pagou só na primeira; a segunda começou dentro do tempo de rearme e não pagou.

### Não foi testado
- Prédio com eletricidade ligada de verdade.
- Multiplayer: despriorizado em 2026-12-17, a pedido do Leandro.

## Resultado das sondas B e C (17/12/2026)

Versões 0.1.0 e 0.2.0, na mesma partida. Tempos comprimidos: um tique de 10 segundos faz o papel de um minuto do ciclo.

### Sonda B: ciclo
- **T3 passou.** Depois de salvar, fechar o jogo e carregar, as marcas de fase, os contadores e o tique repetitivo seguiram de onde estavam. Um temporizador de 10 minutos, salvo aos 8 e pouco, disparou na hora certa depois do carregamento: o tempo decorrido fica no save.
- **T7: o teto de 100.000 existe.** O contador recebeu 60.000, mais 60.000 e mais 900.000 e parou em 100.000. O gatilho "contador a partir de 110.000" nunca disparou.
- **As peças do ciclo funcionam:** tique repetitivo (`ConditionTimer` com `ResetTrigger` sempre verdadeiro), contador em produto global oculto, condição "contador em zero" (`ConditionPlayerCounter` `GoodsInStock`), sorteio de chance fixa, travar e destravar marcas e um gatilho registrando outro.
- **Defeito encontrado e corrigido.** Um gatilho registrado no mesmo instante em que o contador é somado ainda lê o valor antigo. No primeiro ciclo isso fez cada fim de fase trocar de fase três vezes seguidas. No segundo ciclo, o gatilho de fim de fase só é armado 12 segundos depois da troca, por um gatilho intermediário com temporizador: passou a trocar uma fase por vez, com uma marca ligada de cada vez.
- **Gatilhos novos entram em save antigo.** O segundo ciclo foi acrescentado ao mod depois do save e começou a rodar ao carregar.

### Sonda C: jornal e tooltip
- **T6 passou.** Um bloco nosso em `data/infotips/export.bin.xml` aparece no tooltip do menu de construção, só para o nosso prédio. Ele lê contador, mostra linhas conforme a marca ligada e troca número por texto com um mapa de valores.
- **Onde o texto dinâmico funciona:** nesse tooltip, no título do painel do prédio (o nome dele) e na manchete e na linha fina do jornal, ao vivo.
- **Onde não funciona:** no rótulo do botão "Abrir ofertas" e em toda a tela de ofertas (título, nome e descrição da categoria, textos dos cartões). Ali a expressão aparece crua.
- **T5: a forma prevista falhou.** Com `OpenNewspaperUI` = 0 e tipo `SpecialEdition`, a edição abriu a tela do mesmo jeito. Sem nenhuma das duas opções, o gatilho rodou e nada abriu, mas também não saiu aviso e não achei onde reabrir a edição: não sei se ela chegou a existir.
- A edição de controle (`OpenNewspaperUI` = 1) pagou o valor do gatilho, mas não a vi abrir: eu estava com um painel aberto e apertei Escape nessa hora. Inconclusivo.
- **T12: só o nome.** O tooltip leu o nome de outros participantes (`ParticipantName` e `Profile CompanyName`). A pontuação de outro participante veio vazia; a do jogador funciona. Os números de participante que eu supus estavam errados (o 24 era a Madame Kahina).
- O ponto de encaixe usado pelo mod de biogás (texto 100006) não existe nesta versão do jogo. Casaram três outros; ficou o do topo do tooltip.

O que ficou sem teste aqui (tooltip sobre o prédio no mapa e jornal sem tela) foi respondido na quarta rodada.

## Resultado da quarta rodada (17/12/2026): jornal sem tela e tooltip no mapa

Sonda C nas versões 0.3.0 e 0.4.0, partida nova "Sonda Bolsa 7". Para o teste caber em minutos, a sonda encurta o intervalo do jornal normal para 2 a 2,5 minutos (no jogo são 30 a 90).

### Funcionou
- **Notificação lateral** (`ActionNotification` com `SideNotification`): não interrompe, soma no sino e fica na lista de notificações. O texto dela lê marcas e contadores.
- **Artigo nosso no jornal normal.** Um asset `NewspaperArticle` comum, posto na fila por `ActionQueueNewspaperArticle`, saiu como manchete da edição normal seguinte (edição 10 da partida). Captura em `sondas/edicao-10-artigo-da-sonda.jpg`.
- **O jornal normal não interrompe.** O Editor aparece num cartão no canto superior direito; quem ignora tem a edição publicada sozinha. Todas as edições ficam na aba "Arquivos" do jornal.

### Não funcionou
- **Artigo de edição especial fora da edição especial.** Forçado sem opções ou posto na fila, o artigo `NewspaperSpecialEditionArticle` não apareceu em nenhuma das sete edições seguintes. No jogo, a forma sem opções só é usada nas missões de fotografia.
- **Tooltip sobre o prédio no mapa: o jogo não tem.** Passar o mouse sobre o nosso prédio ou sobre o porto só realça o contorno.

### Atenção
- **O texto dinâmico é sempre o de agora.** Na notificação antiga e na edição arquivada, os números continuam mudando. Uma notícia que precisa ficar como foi publicada tem de usar texto fixo.
- Sem moradores na ilha, as edições 1 a 6 foram para o arquivo sem eu ver nenhum cartão do Editor. Com moradores, o cartão apareceu em toda edição.
- O artigo normal mostra o selo do efeito dele (no teste, felicidade +0).

### Resolvido na versão 0.5.0: artigo que entra sozinho
No jogo, a condição do próprio artigo não publica nada: quem empurra os artigos são os **rastreadores de notícia**. Dois deles aceitam itens nossos por ModOp:
- **Rastreador de marca** (`UnlockNewsTracker`, asset 140093): par "marca destravada → artigo". Os três artigos de fase do ciclo de teste saíram em cinco edições seguidas (15 a 19), e a mesma fase voltou a sair cada vez que a marca foi destravada de novo. Funcionou num save criado antes de o item existir. Captura em `sondas/edicao-19-artigos-por-marca.jpg`.
- **Rastreador de obra** (`ObjectBuildNewsTracker`, asset 140099): par "prédio construído → artigo". O artigo do prédio S4 saiu na edição seguinte à construção.

Detalhes que valem para o mod:
- Declarar a prioridade inteira (`StartValue`, `LossOnPublish`, `RecoveryByInterval`, `GainByNotPublished`, `Minimum`, `Maximum`). O molde do jogo limita a 200 quem só declara o valor inicial; os artigos de preenchimento valem 0.
- Uma edição leva três artigos. No teste, com fases de menos de um minuto, a mesma edição trouxe duas fases; a posição na página varia (uma vez a manchete foi um artigo de preenchimento).
- O que não funciona: registrar o gatilho do artigo por `ActionRegisterTrigger`, ou dar ao artigo uma condição de marca com registro automático.

## Rodar o jogo pelo terminal

Os scripts em `tools/jogo/` controlam a janela do Anno 1800 numa sessão X11 (`xdotool`, `wmctrl`, ImageMagick). O jogo precisa estar na frente: ele minimiza quando perde o foco. Os scripts supõem a área de jogo de 1720 px centralizada na janela. Se a janela vier com outra largura (aconteceu: 3440 px com o jogo encostado à esquerda), `export SONDA_OFF=0` acerta o deslocamento. Se o jogo ocupar a janela inteira, `export SONDA_W=3440` (a largura da área de jogo; o deslocamento passa a ser 0). No menu principal a área pode ter outra largura (2560 px): conferir com uma captura antes de clicar. Para ler texto pequeno (tooltip) com OCR, capturar em 100% (`shot nome 100`): a 30% o `tesseract` não lê.

| Script | Uso |
|---|---|
| `shot NOME [ESCALA%]` | captura a área de jogo em `$SONDA_SHOTS/NOME.jpg` (padrão 60%) |
| `ic X Y [X Y ...]` | clica em coordenadas da captura a 60% |
| `idrag X1 Y1 X2 Y2` | arrasta (traçar estrada) |
| `im X Y` | leva o mouse sem clicar, para abrir um tooltip |
| `gk key TECLA` / `gk type TEXTO` | teclado |
| `watch N INTERVALO NOME` | N recortes do saldo com a hora, empilhados numa imagem |

Depois de fechar o jogo, o `upc.exe` do Ubisoft Connect costuma ficar aberto e a Steam passa a dizer que o jogo já está rodando. Encerre esse processo antes de abrir de novo.

Cuidado aprendido na terceira rodada:
- **Escape sem ferramenta ativa abre o menu de pausa**, e os cliques seguintes caem nele. Para tirar a seleção de um prédio, clique com o botão direito num ponto vazio (`ic r IX IY`).

## Se algo der errado

- **O jogo fecha ao carregar ou ao clicar no prédio:** anote em que momento. Desde a atualização 16, um campo que o molde do asset não tem derruba o jogo.
- **O prédio não aparece no menu:** veja o log do carregador de mods.
- **A oferta fica parada em "Tempo de preparação":** falta `MonumentVariations` no evento.
- **Nada acontece no saldo:** anote assim mesmo. "Não disparou" é uma resposta.
