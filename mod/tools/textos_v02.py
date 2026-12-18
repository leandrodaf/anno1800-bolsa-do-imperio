"""Textos da v0.2 do Imperial Exchange (Bolsa do Império). Inglês é a base (D17); PT-BR escrito junto.

As chaves da v0.1 vêm primeiro, na mesma ordem; as novas vêm depois. A ordem define os GUIDs.
Marcadores trocados pelo gerador: {FASE}, {FAIXA}, {MIN} (só nos títulos do painel).
"""
TEXTOS = {
    'predio.nome': {
        "en": 'Brokerage Office',
        "pt": 'Escritório de Corretagem',
    },
    'predio.descricao': {
        "en": 'Where gentlemen trade in tomorrow. The Brokerage Office reads the Commercial Bulletin and opens offers in railway shares. Mr. Whitcombe advises prudence; he rarely advises anything else.',
        "pt": 'Onde cavalheiros negociam o amanhã. O Escritório de Corretagem lê o Boletim Comercial e abre ofertas de títulos ferroviários. O Sr. Whitcombe recomenda prudência; raramente recomenda outra coisa.',
    },
    'predio.abrir_ofertas': {
        "en": 'Open Offers',
        "pt": 'Abrir ofertas',
    },
    'setor.ferrovias.nome': {
        "en": 'Railways',
        "pt": 'Ferrovias',
    },
    'setor.ferrovias.descricao': {
        "en": 'Iron rails, iron nerves. Railway shares climb quickly in Railway Fever and fall even quicker in a Panic.',
        "pt": 'Trilhos de ferro, nervos de aço. Os títulos ferroviários sobem depressa na Euforia das Ferrovias e caem mais depressa ainda no Pânico.',
    },
    'setor.ferrovias.retorno': {
        "en": 'Capital returned',
        "pt": 'Retorno do capital',
    },
    'oferta.linha_costeira.nome': {
        "en": 'Coastal Branch Line',
        "pt": 'Linha Férrea Costeira',
    },
    'oferta.linha_costeira.tamanho': {
        "en": 'Small',
        "pt": 'Pequena',
    },
    'oferta.linha_costeira.descricao': {
        "en": 'A modest line linking the coastal towns to the harbour. Subscribe 50,000 coins; the shares settle in about 30 minutes. Return: 54,000 to 58,000, depending on the preparation. Railway Fever pays more; a Panic, rather less.',
        "pt": 'Uma linha modesta ligando as vilas do litoral ao porto. Subscreva 50.000 moedas; as ações são liquidadas em cerca de 30 minutos. Retorno: de 54.000 a 58.000, conforme a preparação. A Euforia das Ferrovias paga mais; o Pânico, bem menos.',
    },
    'oferta.linha_costeira.escolha': {
        "en": 'Choose your subscription. The small issue: 50,000 coins, settled in about 30 minutes. Timber, bricks and steel beams improve the return.',
        "pt": 'Escolha sua subscrição. A emissão pequena: 50.000 moedas, liquidadas em cerca de 30 minutos. Madeira, tijolos e vigas de aço melhoram o retorno.',
    },
    'oferta.linha_costeira.andamento': {
        "en": 'Surveyors are on the coast and your 50,000 coins are in the ground. What the shares fetch depends on the market on the day the books close.',
        "pt": 'Os agrimensores estão no litoral e suas 50.000 moedas já viraram trilho. Quanto as ações valem depende do mercado no dia em que os livros fecharem.',
    },
    'oferta.linha_costeira.resultado': {
        "en": 'The books are closed. Pick your return below. The Railway Fever bonus or the Panic loss is settled separately, in the closing notice.',
        "pt": 'Os livros estão fechados. Escolha o seu retorno abaixo. O bônus da Euforia ou a perda do Pânico é acertado à parte, no aviso de fechamento.',
    },
    'oferta.linha_costeira.retorno': {
        "en": 'Base return: 54,000',
        "pt": 'Retorno base: 54.000',
    },
    'premio.base.nome': {
        "en": 'Capital and Dividend',
        "pt": 'Capital com dividendo',
    },
    'aviso.titulo': {
        "en": 'Commercial Bulletin',
        "pt": 'Boletim Comercial',
    },
    'aviso.calmaria': {
        "en": 'The market has gone quiet; offers pay their base return. Mr. Whitcombe expects Railway Fever next, though he would not stake his hat on it.',
        "pt": 'O mercado sossegou; as ofertas pagam o retorno base. O Sr. Whitcombe espera a Euforia das Ferrovias em seguida, mas não apostaria o chapéu nisso.',
    },
    'aviso.euforia.prev_panico': {
        "en": 'Railway Fever! Shares are climbing. Mr. Whitcombe forecasts a Panic to follow: enthusiasm, he notes, is not a business plan.',
        "pt": 'Euforia das Ferrovias! Os títulos sobem. O Sr. Whitcombe prevê Pânico em seguida: entusiasmo, lembra ele, não é plano de negócios.',
    },
    'aviso.euforia.prev_calmaria': {
        "en": 'Railway Fever! Shares are climbing. Mr. Whitcombe forecasts a gentle return to Calm. For once, he sounds almost cheerful.',
        "pt": 'Euforia das Ferrovias! Os títulos sobem. O Sr. Whitcombe prevê uma volta tranquila à Calmaria. Desta vez, soa quase animado.',
    },
    'aviso.panico': {
        "en": 'Panic on the exchange! Railway shares are falling. Mr. Whitcombe expects Calm to follow, once everyone has finished shouting.',
        "pt": 'Pânico na bolsa! Os títulos ferroviários despencam. O Sr. Whitcombe espera a Calmaria em seguida, assim que todos pararem de gritar.',
    },
    'artigo.calmaria.manchete': {
        "en": 'Storm passes: markets return to calm',
        "pt": 'Passa a tempestade: o mercado se acalma',
    },
    'artigo.calmaria.texto': {
        "en": 'Trading settled into an orderly calm this week. Brokers reported steady business and few surprises. At the Brokerage Office, Mr. Ambrose Whitcombe called a dull market “the best sort, and the rarest.”',
        "pt": 'Os negócios voltaram a uma calma ordeira nesta semana. Os corretores relataram movimento firme e poucas surpresas. No Escritório de Corretagem, o Sr. Ambrose Whitcombe chamou o mercado monótono de “o melhor tipo, e o mais raro”.',
    },
    'artigo.euforia.manchete': {
        "en": 'Railway fever grips the exchange',
        "pt": 'Febre ferroviária toma conta da bolsa',
    },
    'artigo.euforia.texto': {
        "en": 'Railway shares climbed sharply as investors rushed to subscribe to new lines. Queues formed outside the Brokerage Office before opening. Mr. Whitcombe reminded them that rails run in two directions.',
        "pt": 'Os títulos ferroviários subiram com força enquanto investidores corriam para subscrever novas linhas. Formaram-se filas diante do Escritório de Corretagem antes da abertura. O Sr. Whitcombe lembrou que trilhos correm nos dois sentidos.',
    },
    'artigo.panico.manchete': {
        "en": 'Railway shares collapse in panic',
        "pt": 'Títulos ferroviários desabam no pânico',
    },
    'artigo.panico.texto': {
        "en": 'The railway boom ended abruptly as sellers flooded the exchange. Shares lost a third of their value in a single afternoon. Several subscribers were seen leaving the Brokerage Office without their hats.',
        "pt": 'A euforia das ferrovias acabou de repente quando os vendedores inundaram a bolsa. Os títulos perderam um terço do valor numa só tarde. Vários subscritores foram vistos saindo do Escritório de Corretagem sem o chapéu.',
    },
    'especial.panico.manchete': {
        "en": 'PANIC! THE RAILWAY BUBBLE BURSTS',
        "pt": 'PÂNICO! ESTOURA A BOLHA DOS TRILHOS',
    },
    'especial.panico.texto': {
        "en": 'Ruin on the exchange! Railway shares are in free fall and every broker in town is selling. Crowds besiege the Brokerage Office. Mr. Whitcombe, pale but composed: “I did say rails run in two directions.”',
        "pt": 'Ruína na bolsa! Os títulos ferroviários estão em queda livre e todo corretor da cidade está vendendo. Multidões cercam o Escritório de Corretagem. O Sr. Whitcombe, pálido mas sereno: “Eu avisei que trilhos correm nos dois sentidos.”',
    },
    'especial.fairweather.manchete': {
        "en": 'HOUSE OF FAIRWEATHER CLOSES ITS DOORS',
        "pt": 'CASA FAIRWEATHER FECHA AS PORTAS',
    },
    'especial.fairweather.texto': {
        "en": 'The bank of Lord Fairweather, darling of the railway boom, has suspended all payments. The queue of depositors outside stretches round the corner. His Lordship could not be reached; his carriage was seen heading for the coast.',
        "pt": 'O banco de Lorde Fairweather, queridinho da euforia das ferrovias, suspendeu todos os pagamentos. A fila de depositantes à porta dobra a esquina. Sua Senhoria não foi encontrada; sua carruagem foi vista rumo ao litoral.',
    },
    'fechamento.titulo': {
        "en": 'Offer Settled',
        "pt": 'Oferta liquidada',
    },
    'fechamento.euforia': {
        "en": 'The Coastal Branch Line closed in Railway Fever: 10,000 extra coins paid. Collect your return at the Brokerage Office. Mr. Whitcombe suggests you not get used to it.',
        "pt": 'A Linha Férrea Costeira fechou na Euforia das Ferrovias: 10.000 moedas extras pagas. Retire o retorno no Escritório de Corretagem. O Sr. Whitcombe pede que não se acostume.',
    },
    'fechamento.panico': {
        "en": 'The Coastal Branch Line closed in the Panic: 19,000 coins lost. Collect what is left at the Exchange. Mr. Whitcombe offers his condolences and a chair.',
        "pt": 'A Linha Férrea Costeira fechou no Pânico: 19.000 moedas perdidas. Retire o que sobrou na Bolsa. O Sr. Whitcombe oferece os pêsames e uma cadeira.',
    },
    'fechamento.calmaria': {
        "en": 'The Coastal Branch Line closed in Calm: no bonus, no loss. Collect your return at the Exchange. Dull, says Mr. Whitcombe, and entirely satisfactory.',
        "pt": 'A Linha Férrea Costeira fechou na Calmaria: sem bônus nem perda. Retire o retorno na Bolsa. Monótono, diz o Sr. Whitcombe, e plenamente satisfatório.',
    },
    'mod.descricao': {
        "en": 'Adds a stock exchange to Anno 1800. Build the Brokerage Office with Artisans, upgrade it to the Telegraph Room and the Trading Floor, and open railway offers in a market that swings between Calm, Railway Fever and Panic. Entirely optional: ignore it and the game plays as before.',
        "pt": 'Acrescenta uma bolsa de valores ao Anno 1800. Construa o Escritório de Corretagem com Artesãos, melhore-o até a Sala do Telégrafo e o Pregão, e abra ofertas ferroviárias num mercado que oscila entre Calmaria, Euforia das Ferrovias e Pânico. Totalmente opcional: ignore-a e o jogo segue como antes.',
    },
    # ---- Novas na v0.2 ----
    'predio2.nome': {
        "en": 'Telegraph Room',
        "pt": 'Sala do Telégrafo',
    },
    'predio3.nome': {
        "en": 'Trading Floor',
        "pt": 'Pregão',
    },
    'predio2.descricao': {
        "en": 'Wires to every exchange in the Empire, and Miss Clementine Arkwright at the key. Mr. Whitcombe distrusts any news that travels faster than a horse.',
        "pt": 'Fios para todas as bolsas do Império, e a Srta. Clementine Arkwright ao telégrafo. O Sr. Whitcombe desconfia de qualquer notícia que corra mais que um cavalo.',
    },
    'predio3.descricao': {
        "en": 'Marble, brass and a ticker tape that never stops. On the Trading Floor everyone knows the price, which is precisely why it pays so little.',
        "pt": 'Mármore, latão e uma fita de cotações que não para nunca. No Pregão todos sabem o preço, e é justamente por isso que ele rende tão pouco.',
    },
    'oferta.transcontinental.nome': {
        "en": 'Transcontinental Railway',
        "pt": 'Ferrovia Transcontinental',
    },
    'oferta.transcontinental.descricao': {
        "en": 'Rails from coast to coast, and a great deal of capital in between. Subscribe 200,000 coins. Return: 216,000 to 232,000, depending on the preparation. Railway Fever pays more; a Panic, a great deal less.',
        "pt": 'Trilhos de costa a costa, e muito capital no meio do caminho. Subscreva 200.000 moedas. Retorno: de 216.000 a 232.000, conforme a preparação. A Euforia das Ferrovias paga mais; o Pânico, muito menos.',
    },
    'oferta.transcontinental.escolha': {
        "en": 'Choose your subscription. The medium issue: 200,000 coins. Timber, bricks, steel beams and coal improve the return.',
        "pt": 'Escolha sua subscrição. A emissão média: 200.000 moedas. Madeira, tijolos, vigas de aço e carvão melhoram o retorno.',
    },
    'oferta.transcontinental.andamento': {
        "en": 'Your 200,000 coins are laying track across the continent. What the shares fetch depends on the market on the day the books close.',
        "pt": 'Suas 200.000 moedas estão assentando trilhos continente afora. Quanto as ações valem depende do mercado no dia em que os livros fecharem.',
    },
    'oferta.transcontinental.resultado': {
        "en": 'The books are closed. Pick your return below. The Railway Fever bonus or the Panic loss is settled separately, in the closing notice.',
        "pt": 'Os livros estão fechados. Escolha o seu retorno abaixo. O bônus da Euforia ou a perda do Pânico é acertado à parte, no aviso de fechamento.',
    },
    'oferta.transcontinental.retorno': {
        "en": 'Base return: 216,000',
        "pt": 'Retorno base: 216.000',
    },
    'oferta.transcontinental.tamanho': {
        "en": 'Medium',
        "pt": 'Média',
    },
    'oferta.grande_tronco.nome': {
        "en": 'Imperial Grand Trunk',
        "pt": 'Grande Tronco Imperial',
    },
    'oferta.grande_tronco.descricao': {
        "en": 'The trunk line of the Empire, with branches everywhere and a director on every board. Subscribe 1,000,000 coins. Return: 1,080,000 to 1,160,000, depending on the preparation. Railway Fever adds a little; a Panic takes a great deal.',
        "pt": 'A linha-tronco do Império, com ramais por toda parte e um diretor em cada conselho. Subscreva 1.000.000 de moedas. Retorno: de 1.080.000 a 1.160.000, conforme a preparação. A Euforia das Ferrovias acrescenta pouco; o Pânico leva muito.',
    },
    'oferta.grande_tronco.escolha': {
        "en": 'Choose your subscription. The large issue: 1,000,000 coins. Timber, bricks, steel beams, coal and steam engines improve the return.',
        "pt": 'Escolha sua subscrição. A emissão grande: 1.000.000 de moedas. Madeira, tijolos, vigas de aço, carvão e motores a vapor melhoram o retorno.',
    },
    'oferta.grande_tronco.andamento': {
        "en": 'A million coins are on the move, and half the steel in the Empire with them. What the shares fetch depends on the market on the day the books close.',
        "pt": 'Um milhão de moedas está em movimento, e metade do aço do Império vai junto. Quanto as ações valem depende do mercado no dia em que os livros fecharem.',
    },
    'oferta.grande_tronco.resultado': {
        "en": 'The books are closed. Pick your return below. The Railway Fever bonus or the Panic loss is settled separately, in the closing notice.',
        "pt": 'Os livros estão fechados. Escolha o seu retorno abaixo. O bônus da Euforia ou a perda do Pânico é acertado à parte, no aviso de fechamento.',
    },
    'oferta.grande_tronco.retorno': {
        "en": 'Base return: 1,080,000',
        "pt": 'Retorno base: 1.080.000',
    },
    'oferta.grande_tronco.tamanho': {
        "en": 'Large',
        "pt": 'Grande',
    },
    'ui.escolha_setor': {
        "en": 'Choose a sector.',
        "pt": 'Escolha o setor.',
    },
    'ui.escolha_tamanho': {
        "en": 'Choose the size of your subscription.',
        "pt": 'Escolha o tamanho da subscrição.',
    },
    'ui.atratividade': {
        "en": 'Market Confidence',
        "pt": 'Confiança do mercado',
    },
    'ui.maior_retorno': {
        "en": 'Highest Return',
        "pt": 'Maior retorno',
    },
    'ui.conclusao': {
        "en": 'The books are closed and your return is ready to collect.',
        "pt": 'Os livros estão fechados e o seu retorno está pronto para ser retirado.',
    },
    'buff.euforia.nome': {
        "en": 'Orders for Iron',
        "pt": 'Encomendas de ferro',
    },
    'buff.euforia.descricao': {
        "en": 'Railway Fever: every new line wants iron. +5% productivity for furnaces, steelworks, charcoal kilns, and coal and iron mines, for up to 10 minutes.',
        "pt": 'Euforia das Ferrovias: toda linha nova quer ferro. +5% de produtividade em siderúrgicas, fábricas de vigas, carvoarias e minas de carvão e de ferro, por até 10 minutos.',
    },
    'buff.panico.nome': {
        "en": 'Frayed Nerves',
        "pt": 'Nervos abalados',
    },
    'buff.panico.descricao': {
        "en": 'Panic on the exchange: the Investors read the papers before breakfast. Investor satisfaction drops by 5, for up to 10 minutes.',
        "pt": 'Pânico na bolsa: os Investidores leram o jornal antes do café. A satisfação dos Investidores cai 5 pontos, por até 10 minutos.',
    },
    'fechamento.linha_costeira.euforia.e3': {
        "en": 'The Coastal Branch Line closed in Railway Fever: 3,500 extra coins paid. Collect your return at the Telegraph Room. When everyone gets the same telegram, Mr. Whitcombe observes, nobody profits much from it.',
        "pt": 'A Linha Férrea Costeira fechou na Euforia das Ferrovias: 3.500 moedas extras pagas. Retire o retorno na Sala do Telégrafo. Quando todos recebem o mesmo telegrama, observa o Sr. Whitcombe, ninguém lucra muito com ele.',
    },
    'fechamento.linha_costeira.euforia.e4': {
        "en": 'The Coastal Branch Line closed in Railway Fever: 1,000 extra coins paid. Collect your return on the Trading Floor. A thousand coins, says Mr. Whitcombe: enough for a decent hat.',
        "pt": 'A Linha Férrea Costeira fechou na Euforia das Ferrovias: 1.000 moedas extras pagas. Retire o retorno no Pregão. Mil moedas, diz o Sr. Whitcombe: dá para um chapéu decente.',
    },
    'fechamento.transcontinental.euforia.e3': {
        "en": 'The Transcontinental Railway closed in Railway Fever: 14,000 extra coins paid. Collect your return at the Telegraph Room. Miss Arkwright wired the news before the bell had stopped ringing.',
        "pt": 'A Ferrovia Transcontinental fechou na Euforia das Ferrovias: 14.000 moedas extras pagas. Retire o retorno na Sala do Telégrafo. A Srta. Arkwright telegrafou a notícia antes de o sino parar de tocar.',
    },
    'fechamento.transcontinental.euforia.e4': {
        "en": 'The Transcontinental Railway closed in Railway Fever: 4,000 extra coins paid. Collect your return on the Trading Floor. Mr. Whitcombe calls it a modest triumph, the only kind he trusts.',
        "pt": 'A Ferrovia Transcontinental fechou na Euforia das Ferrovias: 4.000 moedas extras pagas. Retire o retorno no Pregão. O Sr. Whitcombe chama isso de triunfo modesto, o único tipo em que confia.',
    },
    'fechamento.transcontinental.panico': {
        "en": 'The Transcontinental Railway closed in the Panic: 76,000 coins lost. Collect what is left at the Exchange. Mr. Whitcombe has sent for two chairs.',
        "pt": 'A Ferrovia Transcontinental fechou no Pânico: 76.000 moedas perdidas. Retire o que sobrou na Bolsa. O Sr. Whitcombe já mandou buscar duas cadeiras.',
    },
    'fechamento.transcontinental.calmaria': {
        "en": 'The Transcontinental Railway closed in Calm: no bonus, no loss. Collect your return at the Exchange. A whole continent crossed without incident; Mr. Whitcombe finds it almost suspicious.',
        "pt": 'A Ferrovia Transcontinental fechou na Calmaria: sem bônus nem perda. Retire o retorno na Bolsa. Um continente inteiro atravessado sem incidentes; o Sr. Whitcombe acha isso quase suspeito.',
    },
    'fechamento.grande_tronco.euforia.e4': {
        "en": 'The Imperial Grand Trunk closed in Railway Fever: 20,000 extra coins paid. Collect your return on the Trading Floor. On a million, Mr. Whitcombe notes, that is small change; he will take it all the same.',
        "pt": 'O Grande Tronco Imperial fechou na Euforia das Ferrovias: 20.000 moedas extras pagas. Retire o retorno no Pregão. Sobre um milhão, observa o Sr. Whitcombe, é troco miúdo; ainda assim, ele aceita.',
    },
    'fechamento.grande_tronco.panico': {
        "en": 'The Imperial Grand Trunk closed in the Panic: 380,000 coins lost. Collect what is left on the Trading Floor. Mr. Whitcombe has drawn the blinds and asked not to be disturbed.',
        "pt": 'O Grande Tronco Imperial fechou no Pânico: 380.000 moedas perdidas. Retire o que sobrou no Pregão. O Sr. Whitcombe fechou as persianas e pediu para não ser incomodado.',
    },
    'fechamento.grande_tronco.calmaria': {
        "en": 'The Imperial Grand Trunk closed in Calm: no bonus, no loss. Collect your return on the Trading Floor. A million in, a little more out, says Mr. Whitcombe, and not one new grey hair.',
        "pt": 'O Grande Tronco Imperial fechou na Calmaria: sem bônus nem perda. Retire o retorno no Pregão. Entrou um milhão, saiu um pouco mais, diz o Sr. Whitcombe, e nem um cabelo branco a mais.',
    },
    'painel.titulo.f1': {
        "en": 'Market: {FASE}',
        "pt": 'Mercado: {FASE}',
    },
    'painel.titulo.f2': {
        "en": 'Market: {FASE} ({FAIXA})',
        "pt": 'Mercado: {FASE} ({FAIXA})',
    },
    'painel.titulo.f3': {
        "en": 'Market: {FASE}, {MIN} min left',
        "pt": 'Mercado: {FASE}, faltam {MIN} min',
    },
    'fase.nenhuma': {
        "en": 'Closed',
        "pt": 'Fechado',
    },
    'fase.calmaria': {
        "en": 'Calm',
        "pt": 'Calmaria',
    },
    'fase.euforia': {
        "en": 'Railway Fever',
        "pt": 'Euforia das Ferrovias',
    },
    'fase.panico': {
        "en": 'Panic',
        "pt": 'Pânico',
    },
    'faixa.curta': {
        "en": 'short',
        "pt": 'curta',
    },
    'faixa.media': {
        "en": 'medium',
        "pt": 'média',
    },
    'faixa.longa': {
        "en": 'long',
        "pt": 'longa',
    },
    'tip.mercado': {
        "en": 'Market',
        "pt": 'Mercado',
    },
    'tip.dica_f1': {
        "en": 'Forecasts arrive with the Commercial Bulletin, in your notifications.',
        "pt": 'As previsões chegam pelo Boletim Comercial, nas notificações.',
    },
    'tip.tempo': {
        "en": 'Time remaining',
        "pt": 'Duração restante',
    },
    'tip.previsao': {
        "en": 'Next phase forecast',
        "pt": 'Próxima fase prevista',
    },
    'tip.confianca': {
        "en": 'Forecast confidence',
        "pt": 'Confiança da previsão',
    },
    'tip.acoes_recebe': {
        "en": 'Share dividends received',
        "pt": 'Dividendos de ações recebidos',
    },
    'tip.acoes_paga': {
        "en": 'Dividends paid to shareholders',
        "pt": 'Dividendos pagos a sócios',
    },
    'aviso.libera.f2': {
        "en": 'The Telegraph Room can now be built: upgrade your Brokerage Office. Miss Arkwright is already waiting at the key.',
        "pt": 'A Sala do Telégrafo já pode ser construída: melhore o Escritório de Corretagem. A Srta. Arkwright já espera a postos.',
    },
    'aviso.libera.f3': {
        "en": 'The Trading Floor can now be built: upgrade your Telegraph Room. Mr. Whitcombe has ordered the marble, under protest.',
        "pt": 'O Pregão já pode ser construído: melhore a Sala do Telégrafo. O Sr. Whitcombe encomendou o mármore, sob protesto.',
    },
    'aviso.era3': {
        "en": 'The Telegraph Room is open. Forecasts are now right 85% of the time, and the Transcontinental Railway is on offer. Miss Arkwright promises news within the hour.',
        "pt": 'A Sala do Telégrafo está aberta. As previsões agora acertam 85% das vezes, e a Ferrovia Transcontinental já está em oferta. A Srta. Arkwright promete notícias em menos de uma hora.',
    },
    'aviso.era4': {
        "en": 'The Trading Floor is open. Forecasts are now right 95% of the time, and the Imperial Grand Trunk is on offer. Now everyone knows everything, sighs Mr. Whitcombe; margins will be thin.',
        "pt": 'O Pregão está aberto. As previsões agora acertam 95% das vezes, e o Grande Tronco Imperial já está em oferta. Agora todo mundo sabe de tudo, suspira o Sr. Whitcombe: as margens vão encolher.',
    },
}
