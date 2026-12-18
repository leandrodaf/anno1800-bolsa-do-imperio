---
tipo: referência
status: vivo
data: 2026-12-17
tags: [referência, modding, boas-práticas]
---

# ✅ Boas Práticas de Modding

← [[00 - Home]] · [[Ferramentas de Modding]] · [[Mods Open Source de Referência]]

O que fazer e o que não fazer num mod de Anno 1800, tirado da documentação da comunidade e de mods reais. Levantado em 17/12/2026.

> ⚠️ **Procedência.** Duas das fontes são resumos feitos com ajuda de IA sobre as notas do Serp: o guia de gatilhos (`Trigger_Guide.md`) e a pasta `Documentation` do repositório *SharedMods-for-Modders*. Valem como hipótese forte. O que é de gatilho precisa ser confirmado no jogo.

Fontes: `anno-mods/modding-guide` (MG), `Serpens66/Anno-1800-SharedMods-for-Modders-/Documentation` (SD), e os mods em [[Mods Open Source de Referência]].

## Estrutura do mod
- **Pasta:** `[Categoria] Nome (Autor)`. Dentro: `modinfo.json`, `banner.jpg`, `data/config/export/main/asset/assets.xml`, `data/config/gui/texts_<idioma>.xml`.
- **Arquivos próprios** (gráficos, ícones) vão em `data/<autor>/<recurso>/`. Todos os mods dividem a mesma raiz: dois arquivos com o mesmo caminho colidem.
- **`modinfo.json` em JSON estrito.** JSON inválido derruba o jogo ao iniciar. O erro clássico é `ModDependencies` como texto em vez de lista.
- **`ModID` único e estável.** Renomear a pasta não muda o ModID.
- **`Version`** com três números (`1.0.0`).
- **`LoadAfterIds`** define a ordem de carga; **`ModDependencies`** só declara o que é exigido.

## GUIDs
- **Testes:** 2.001.000.000 a 2.001.009.999, sem registro. Nunca publicar com esses números.
- **Publicação:** reservar uma faixa em `anno-mods/GuidRanges` (por pull request ou pedindo no Discord de modding), dentro de 1.337.471.142 a 2.147.483.647.
- Textos também usam GUID único.
- **Nunca:** copiar GUID de tutorial ou de outro autor; usar GUID do jogo para um asset novo; reaproveitar o GUID de um gatilho já distribuído; mudar o GUID de um asset depois de publicado.

## ModOps (as operações do `assets.xml`)
- **Apontar pelo GUID:** `<ModOp Type="..." GUID="123" Path="/Values/...">`. Evitar caminhos com `//`, que varrem o arquivo inteiro.
- **Menor mudança possível.** `merge` ou `replace` da folha; nunca `replace` do asset ou da lista inteira.
- **Não remover** entradas que podem ser âncora de outro mod.
- **Item de lista pela chave** (`Item[Product='...']`), nunca pela posição.
- **Lista que pode não existir:** primeiro `merge` do contêiner vazio, depois `add` dos itens.
- **`Condition="#ModID"`** só diz que o outro mod está ativo. Para usar os dados dele, acrescentar `LoadAfterIds`.
- **`AllowNoMatch`** só quando a ausência é esperada; não usar para calar avisos.
- Assets novos entram com `addNextSibling` numa âncora do jogo do mesmo tipo.

## Moldes e herança
- **Campo que o molde não tem derruba o jogo** (desde a atualização 16): ao carregar, construir ou selecionar. Conferir cada asset contra o molde em `templates.xml`.
- **Listas:** preencher um item substitui a lista herdada inteira.
- **Cópia com poucas diferenças:** `BaseAssetGUID`, inserida logo abaixo do asset de origem.
- Molde novo leva prefixo do autor.

## Gatilhos
- **Declarar sempre** `AutoRegisterTrigger` e `UsedBySecondParties`. O molde vem com 1 e 1; `<TriggerSetup />` vazio não desliga nada. No nosso mod, `UsedBySecondParties` = 0 em todos. → [[Rivais na Bolsa]]
- **O gatilho é gravado no save quando é registrado.** Mudar o XML depois não muda o gatilho de uma partida em andamento. Testar gatilho em **partida nova**.
- **Gatilho salvo continua disparando depois que o mod é removido.** Proteção: uma marca própria que nunca é ligada, checada com condição negada.
- **"A e B ao mesmo tempo" não existe pronto.** Condições irmãs lembram que já foram cumpridas. O jeito é aninhar: A, depois B, com a ação em B. Mesmo assim, B pode ser cumprida depois que A deixou de valer.
- **Rearme:** bloco `ResetTrigger` com um intervalo de verdade. Condição principal e rearme verdadeiros na hora repetem sem parar.
- `ConditionEvent` só ouve o que acontece depois do registro; `ConditionUnlocked` olha o estado atual.
- GUID que não existe em `ConditionUnlocked` conta como **ligado**.
- `ConditionTimer` usa milissegundos.

## Compatibilidade
- **Partida em andamento:** mods reais dizem que adicionar funciona. Remover é arriscado por causa dos gatilhos gravados.
- **Multiplayer:** dessincronizam as condições de interface (fim de vídeo, notificação fechada, estado de tela) e o sorteio de objeto por conjunto. O resto do XML costuma funcionar.
- **DLC que o jogador não tem:** proteger com `Locked/DLCDependency`. Não condicionar um destravamento a prédio ou população de DLC sem alternativa.
- **Modo criativo:** conteúdo travado fica escondido; dar um destravamento com `ConditionIsCreativeMode`.

## Scripts (Lua)
- Não há documentação oficial. **Usar XML sempre que der.**
- Um script chamado por gatilho roda em **todos os jogadores humanos**: em co-op, 100 moedas viram 200.
- Variável de script não vai para o save.
- Ler um valor logo depois de escrevê-lo devolve o valor antigo.

## Textos
- Arquivos `texts_<idioma>.xml`, com `add` em `/TextExport/Texts`. São 11 idiomas; **não existe português**.
- Quem não traduz repete o inglês nos outros arquivos.
- **Achado local:** o mod de tradução PT-BR do Leandro funciona substituindo o arquivo de inglês, com o jogo configurado em inglês. O pacote PT-BR do nosso mod (D17) terá de seguir o mesmo caminho ⚠️.

## Fluxo de teste
1. Instalar em `Documents/Anno 1800/mods` (no Linux, dentro do prefixo do Proton).
2. Abrir o jogo e ler `log/mod-loader.log`: ordem de carga, caminhos sem resultado, erros de leitura.
3. Testar em partida nova. Desativar depois com `-` na frente do nome da pasta.
- Há um mod de console (Shift+F1) com comandos de teste, como dar moedas. Uso dos comandos de velocidade: não documentado.
- Ferramentas de validação fora do jogo (`annomod`, `xmltest`): suporte a Linux não confirmado.

## Aprendido na sonda A (testado no jogo)
- **Evento de monumento precisa de `MonumentVariations`.** Sem ele não há erro nem aviso: a oferta só não começa. Ao criar um asset de um tipo novo, comparar campo a campo com um exemplo do jogo, mesmo os que parecem só visuais.
- **Gatilho dispara uma vez por partida.** Para valer de novo, declarar `ResetTrigger` (um `AutoCreateTrigger` com condição própria, por exemplo `ConditionTimer`).
- **Não contar com `Locked` para esconder um evento de monumento:** o painel ignora. Para variar as ofertas, variar a lista de categorias de cada prédio.
- **O `GUIType` do prédio decide a tela:** `MonumentEvent` abre as ofertas, `Monument` abre a obra. Um prédio não mostra as duas.

## Aprendido nas sondas B e C (testado no jogo)
- **Não registrar um gatilho que lê um contador na mesma lista de ações que soma esse contador.** Ele lê o valor antigo e dispara na hora. Armar com alguns segundos de atraso, por um gatilho intermediário com temporizador.
- **Contador (produto global oculto) para em 100.000.** Guardar moedas em milhares.
- **Tique repetitivo:** `ConditionTimer` no gatilho e um `ResetTrigger` sempre verdadeiro. Sobrevive a salvar e carregar.
- **Gatilho novo com registro automático entra em save antigo** ao carregar. Gatilho já registrado não muda de código.
- **Texto dinâmico não funciona em todo lugar.** Funciona em tooltip, no nome do prédio no painel e no jornal. Não funciona no rótulo de acesso aos eventos nem na tela de eventos de monumento.
- **Tooltip:** conferir no log do carregador se o ponto de encaixe casou. Um caminho copiado de outro mod não casou nesta versão do jogo.
- **`ActionForceNewspaper` com o tipo `SpecialEdition` abre a tela mesmo com `OpenNewspaperUI` = 0.** Sem nenhuma opção, a ação é a das missões de fotografia e não publica nada.
- **Notícia sem interromper:** `ActionQueueNewspaperArticle` com um `NewspaperArticle` comum põe o artigo na edição normal seguinte. Artigo de edição especial não entra por esse caminho.
- **Notícia ligada a uma marca ou a um prédio:** acrescentar um item ao `UnlockNewsTracker` (140093, `UnlockAsset` + `Article`) ou ao `ObjectBuildNewsTracker` (140099, `Object` + `Article` + `TriggerFilter`). O artigo sai sozinho, e de novo a cada destravamento. A condição do próprio artigo não publica nada.
- **Prioridade do artigo:** declarar os seis campos de `NewsPriority`. O molde limita a 200 quem só declara `StartValue`.
- **Aviso sem interromper:** `ActionNotification` com `SideNotification` (ícone, título, texto). Fica na lista de notificações.
- **Texto dinâmico mostra sempre o valor de agora**, inclusive em notificação antiga e em edição arquivada do jornal. Para registrar o que aconteceu, usar texto fixo.
- **Para testar o jornal normal em minutos:** trocar `MinNewspaperInterval` e `MaxNewspaperInterval` do asset 140066 e ter moradores na ilha.
- **Da API de texto, de outro participante só vem o nome.** Pontuação, marcas e contadores são do participante atual.
- **Herdar de um evento do jogo com `BaseAssetGUID` não bastou** para ele aparecer no painel. Declarar o evento inteiro.
- **Mods não desligam conquistas.** Gatilho de teste que dá moedas pode liberar conquista de verdade: usar valores pequenos.
- **O jogo salva sozinho ao sair para a tela de título,** e o cartão "Continuar" passa a apontar para a partida de teste.
- **No Linux, o `upc.exe` fica aberto depois de fechar o jogo** e a Steam diz que ele ainda está rodando. Encerrar o processo antes de abrir de novo.

## Aprendido no protótipo v0.1 (testado no jogo)
- **Rearme de gatilho:** `ResetTrigger` com temporizador conta a partir do fim do gatilho, subgatilhos incluídos. Para voltar a armar logo depois, usar dois gatilhos que se registram um ao outro (`ActionRegisterTrigger`).
- **`ConditionUnlockedList` serve de condição de gatilho:** dispara quando todas as marcas da lista estão ligadas. É o jeito de juntar duas condições de marca.
- **`ConditionMonumentEventActive` não aceita negação.** O fim de uma oferta se acha pela espera depois de "em andamento".
- **Prêmio de evento de monumento precisa ser retirado pelo jogador** na tela do prédio ("Evento concluído"). A preparação começa com 100 de atratividade.
- **O molde `Monument` traz a descrição da Feira Mundial** (`Standard/InfoDescription` = 100027). Todo prédio novo de monumento declara a sua.
- **Pacote de textos condicional:** submod com `Group Condition="#id-do-outro-mod"`. O submod liga junto com o mod pai; `ModDependencies` com mod ausente só gera aviso, não impede o carregamento.
- **Mudar a lógica de um gatilho que já está num save:** dar um GUID novo. O gatilho novo entra sozinho; o antigo guarda o estado velho.
- **Prédios de um mod removido somem do mapa** e o save carrega normalmente, com o aviso de mods diferentes.

## Aprendido no protótipo v0.2 (testado no jogo)
- **Gatilho com subgatilho: ações no subgatilho.** As `TriggerActions` do gatilho principal não rodaram de forma confiável quando o gatilho tem `SubTriggers`; as do subgatilho rodaram sempre. Gatilho sem subgatilho roda as suas normalmente.
- **Painel de monumento mostra o nome do prédio, não o `MonumentHeadline`.** Para texto dinâmico no painel, usar `BuildingCategoryName` (a linha de baixo do título).
- **`EventUITexts` dentro de `<Monument>`** troca os textos da tela de ofertas só no nosso prédio.
- **Melhoria de fase:** selecionar o prédio e apertar U. Sem materiais, a obra leva 5 minutos; no fim, "Pronto para finalizar" e U de novo.
- **Teste por scripts:** uma ferramenta de construção que ficou ativa transforma o clique seguinte em construção, e um jornal aberto tampa a tela. Soltar a ferramenta com o clique direito e fechar o jornal antes de seguir.

## Aprendido no protótipo v0.3 (testado no jogo)
- **Oferta de monumento precisa de mais de uma faixa de prêmio.** Com uma faixa só, a oferta conclui sem mostrar recompensa e trava o prédio. Para um retorno fixo, repita o mesmo prêmio nas quatro faixas.
- **Oferta sem mercadorias funciona:** `<PreparationGoods />` vazio pula a preparação e deixa a confiança no máximo.
- **O save guarda o prêmio de uma oferta concluída.** Trocar o asset do prêmio depois pode fazer o jogo pagar o valor antigo e o novo.
- **Notificação guardada no save aponta para o GUID do texto.** Se o texto mudar de GUID numa versão nova, a notificação antiga fica em branco na lista.
- **Começar um sistema num save antigo:** gatilho com uma marca que o save já tem como condição e um contador "já comecei" no subgatilho. Assim ele começa uma vez só, em partida nova ou antiga.
- **Contador com fase e setor juntos** (1–3, 4–6, 7–9) mostra textos compostos ("Euforia da Mineração") com um só mapa de valor, e cada virada vira uma soma fixa.

## Aprendido na v1.0 (testado no jogo)
- **O save guarda o gatilho inteiro, com as ações.** Mudar as ações de um gatilho (outro valor, outro ícone de notificação) não chega a um save que já tem esse gatilho. Para mudar o comportamento, use GUIDs novos e aposente os antigos. Mudanças em assets que não são gatilho (textos, telas, tooltip, ícones de categoria) valem na hora.
- **Todo asset que aparece com ícone precisa de `IconFilename`:** prédio (menu e painel), categorias e ofertas (cartões) e os textos de recompensa ("Retorno do capital"). Sem ele aparece um quadro vazio ou escuro.
- **Linha de tooltip tipo 4 sempre reserva o ícone.** Sem `<Icon><IconGUID>`, fica um quadrado escuro. Um asset `Icon` próprio (molde `Icon`, só `IconFilename`) serve.
- **Telas do monumento:** `SizeSelectionBackground`, `BackgroundRunning`, `BackgroundPreparation` (com transparência à direita) e `BackgroundReward` (retirada do prêmio; o padrão é a imagem da Feira Mundial, 1412x772).
- **Variação do monumento:** durante uma oferta o jogo usa a variação 1 (`VariationIndex` 1); fora dela, a 0.
- **Imagens próprias:** o XML aponta para `.png`; o arquivo é `_0.dds` (e `_1`, `_2` com metade e um quarto do tamanho). DXT5 com mipmaps funciona; as do jogo são BC7.
- **Recompensa de monumento (`MonumentEventReward`) não entrega item.** Item direto em `RewardAssets`, por `RewardPool` próprio e até um pool do jogo base: a retirada mostra só as moedas (ou fica vazia) e nada chega ao entreposto. Moedas e produtos `Meta` chegam. Para dar item, pague um produto `Meta` e troque-o por gatilho (D36).
- **`ActionAddGoodsToItemContainer` fora de missão precisa de sessão no filtro.** Com `ObjectGUID` 130117 (entrepostos do Velho Mundo) e `CheckParticipantID`, mas sem `ObjectSession`, o gatilho rodou (o aviso saiu) e o item não chegou; com `<ObjectSession>180023</ObjectSession>` chegou. Segundo o Serpens66, a quantidade é dividida entre os alvos, sem duplicar.
- **Item novo precisa de `<Locked><DefaultLockedState>0</DefaultLockedState></Locked>`:** o padrão do molde é travado, e os especialistas que o jogo dá por sistema vêm destravados.
- **Peças de outro modelo num `.cfg` próprio:** dá para somar `MODEL`, `FILE` (outro `.cfg` inteiro, como um guindaste) e `PROPCONTAINER` ao `.cfg` de um prédio sem tocar nos `.rdm` dele. O material do `MODEL` precisa ser copiado do `.cfg` de origem, e a caixa de visibilidade (`Center`, `Extent`, `Radius`) tem de crescer para as peças de fora não sumirem na borda da tela. Painel rente à parede some dentro dela: afaste-o uns décimos.
- **Notificação com retrato de personagem** (`CharacterNotification`) exige um asset de perfil, e todo perfil do jogo tem um `ParticipantID` de lista fechada. O ícone de uma notificação lateral (`IconAsset`) aceita qualquer asset com `IconFilename`.

## O que não achamos
- O que aparece na tela quando falta o texto de um idioma.
- O efeito de `DLCDependencies` com o jogo rodando.

## Aplicado no projeto
A sonda A segue estas regras: GUIDs de teste, gatilhos com `UsedBySecondParties` = 0, apontamento por GUID, campos conferidos contra os moldes do jogo. Rodou em 17/12/2026. → [[Questões Técnicas em Aberto#Sondas]]
