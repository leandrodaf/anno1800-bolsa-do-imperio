"""Textos da v0.3 do Imperial Exchange (Bolsa do Império). Inglês é a base (D17); PT-BR escrito junto.

Parte da v0.2: as chaves que ficaram vêm primeiro, na mesma ordem; as novas da v0.3 vêm depois.
Três setores (Ferrovias, Mineração, Plantações) e os Títulos do Tesouro.
Marcadores trocados pelo gerador:
  {FASE}, {FAIXA}, {MIN}            títulos do painel
  {APORTE}, {RET_MIN}, {RET_MAX}    descrições das ofertas (números formatados por língua)
  {RETORNO}                         oferta.retorno
  {VALOR}, {NO_PREDIO}              avisos de fechamento
"""
TEXTOS = {
    'predio.nome': {
        "en": 'Brokerage Office',
        "pt": 'Escritório de Corretagem',
    },
    'predio.descricao': {
        "en": 'Where gentlemen trade in tomorrow. The Brokerage Office reads the Commercial Bulletin and opens offers in railways, mines and plantations, as well as Treasury Bonds. Mr. Whitcombe advises prudence; he rarely advises anything else. Building model: "Bourse – Stock Exchange" by jje1000.',
        "pt": 'Onde cavalheiros negociam o amanhã. O Escritório de Corretagem lê o Boletim Comercial e abre ofertas de ferrovias, minas e plantações, além de títulos do Tesouro. O Sr. Whitcombe recomenda prudência; raramente recomenda outra coisa. Modelo do prédio: "Bourse – Stock Exchange", de jje1000.',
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
        "en": 'Iron rails, iron nerves. Railway shares climb quickly in a Railway Boom and fall even quicker in a Railway Panic.',
        "pt": 'Trilhos de ferro, nervos de aço. Os títulos ferroviários sobem depressa na Euforia das Ferrovias e caem mais depressa ainda no Pânico.',
    },
    'oferta.linha_costeira.nome': {
        "en": 'Coastal Branch Line',
        "pt": 'Linha Férrea Costeira',
    },
    'oferta.linha_costeira.descricao': {
        "en": 'A modest line linking the coastal towns to the harbour. Subscribe {APORTE} coins; the shares settle in about half an hour. Return: {RET_MIN} to {RET_MAX}, depending on the preparation. A Railway Boom pays more; a Railway Panic, rather less.',
        "pt": 'Uma linha modesta ligando as vilas do litoral ao porto. Subscreva {APORTE} moedas; as ações são liquidadas em cerca de meia hora. Retorno: de {RET_MIN} a {RET_MAX}, conforme a preparação. A Euforia das Ferrovias paga mais; o Pânico nas Ferrovias, bem menos.',
    },
    'oferta.linha_costeira.escolha': {
        "en": 'Choose your subscription. The small issue: {APORTE} coins. Timber, bricks and steel beams improve the return.',
        "pt": 'Escolha sua subscrição. A emissão pequena: {APORTE} moedas. Madeira, tijolos e vigas de aço melhoram o retorno.',
    },
    'oferta.linha_costeira.andamento': {
        "en": 'Surveyors are on the coast and your {APORTE} coins are in the ground. What the shares fetch depends on the market on the day the books close.',
        "pt": 'Os agrimensores estão no litoral e suas {APORTE} moedas já viraram trilho. Quanto as ações valem depende do mercado no dia em que os livros fecharem.',
    },
    'oferta.linha_costeira.resultado': {
        "en": 'The books are closed. Pick your return below. The Boom bonus or the Panic loss is settled separately, in the closing notice.',
        "pt": 'Os livros estão fechados. Escolha o seu retorno abaixo. O bônus da Euforia ou a perda do Pânico é acertado à parte, no aviso de fechamento.',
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
        "en": 'The market has gone quiet; offers pay their base return. Mr. Whitcombe means to enjoy it while it lasts.',
        "pt": 'O mercado sossegou; as ofertas pagam o retorno base. O Sr. Whitcombe pretende aproveitar enquanto dura.',
    },
    'aviso.euforia.prev_panico': {
        "en": 'Mr. Whitcombe forecasts a Panic in the same quarter to follow: enthusiasm, he notes, is not a business plan.',
        "pt": 'O Sr. Whitcombe prevê Pânico no mesmo setor em seguida: entusiasmo, lembra ele, não é plano de negócios.',
    },
    'aviso.euforia.prev_calmaria': {
        "en": 'Mr. Whitcombe forecasts a gentle return to Calm. For once, he sounds almost cheerful.',
        "pt": 'O Sr. Whitcombe prevê uma volta tranquila à Calmaria. Desta vez, soa quase animado.',
    },
    'artigo.calmaria.manchete': {
        "en": 'Storm passes: markets return to calm',
        "pt": 'Passa a tempestade: o mercado se acalma',
    },
    'artigo.calmaria.texto': {
        "en": 'Trading settled into an orderly calm this week. Brokers reported steady business and few surprises. At the Brokerage Office, Mr. Ambrose Whitcombe called a dull market “the best sort, and the rarest.”',
        "pt": 'Os negócios voltaram a uma calma ordeira nesta semana. Os corretores relataram movimento firme e poucas surpresas. No Escritório de Corretagem, o Sr. Ambrose Whitcombe chamou o mercado monótono de “o melhor tipo, e o mais raro”.',
    },
    'especial.fairweather.manchete': {
        "en": 'HOUSE OF FAIRWEATHER CLOSES ITS DOORS',
        "pt": 'CASA FAIRWEATHER FECHA AS PORTAS',
    },
    'especial.fairweather.texto': {
        "en": 'The bank of Lord Fairweather, darling of the last boom, has suspended all payments. The queue of depositors outside stretches round the corner. His Lordship could not be reached; his carriage was seen heading for the coast.',
        "pt": 'O banco de Lorde Fairweather, queridinho da última euforia, suspendeu todos os pagamentos. A fila de depositantes à porta dobra a esquina. Sua Senhoria não foi encontrada; sua carruagem foi vista rumo ao litoral.',
    },
    'fechamento.titulo': {
        "en": 'Offer Settled',
        "pt": 'Oferta liquidada',
    },
    'mod.descricao': {
        "en": 'Adds a stock exchange to Anno 1800. Build the Brokerage Office with Artisans, upgrade it to the Telegraph Room and the Trading Floor, and invest in railways, mining and plantations in a market that swings between Calm, Boom and Panic. Mr. Whitcombe forecasts which sector will boom next, and Treasury Bonds pay little but never flinch. Entirely optional: ignore it and the game plays as before.',
        "pt": 'Acrescenta uma bolsa de valores ao Anno 1800. Construa o Escritório de Corretagem com Artesãos, melhore-o até a Sala do Telégrafo e o Pregão, e invista em ferrovias, mineração e plantações num mercado que oscila entre Calmaria, Euforia e Pânico. O Sr. Whitcombe prevê qual setor entra em Euforia, e os títulos do Tesouro rendem pouco mas nunca tremem. Totalmente opcional: ignore-a e o jogo segue como antes.',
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
        "en": 'Wires to every exchange in the Empire, and Miss Clementine Arkwright at the key. Mr. Whitcombe distrusts any news that travels faster than a horse. Building model: "Bourse – Stock Exchange" by jje1000.',
        "pt": 'Fios para todas as bolsas do Império, e a Srta. Clementine Arkwright ao telégrafo. O Sr. Whitcombe desconfia de qualquer notícia que corra mais que um cavalo. Modelo do prédio: "Bourse – Stock Exchange", de jje1000.',
    },
    'predio3.descricao': {
        "en": 'Marble, brass and a ticker tape that never stops. On the Trading Floor everyone knows the price, which is precisely why it pays so little. Building model: "Bourse – Stock Exchange" by jje1000.',
        "pt": 'Mármore, latão e uma fita de cotações que não para nunca. No Pregão todos sabem o preço, e é justamente por isso que ele rende tão pouco. Modelo do prédio: "Bourse – Stock Exchange", de jje1000.',
    },
    'oferta.transcontinental.nome': {
        "en": 'Transcontinental Railway',
        "pt": 'Ferrovia Transcontinental',
    },
    'oferta.transcontinental.descricao': {
        "en": 'Rails from coast to coast, and a great deal of capital in between. Subscribe {APORTE} coins. Return: {RET_MIN} to {RET_MAX}, depending on the preparation. A Railway Boom pays more; a Railway Panic, a great deal less.',
        "pt": 'Trilhos de costa a costa, e muito capital no meio do caminho. Subscreva {APORTE} moedas. Retorno: de {RET_MIN} a {RET_MAX}, conforme a preparação. A Euforia das Ferrovias paga mais; o Pânico nas Ferrovias, muito menos.',
    },
    'oferta.transcontinental.escolha': {
        "en": 'Choose your subscription. The medium issue: {APORTE} coins. Timber, bricks, steel beams and coal improve the return.',
        "pt": 'Escolha sua subscrição. A emissão média: {APORTE} moedas. Madeira, tijolos, vigas de aço e carvão melhoram o retorno.',
    },
    'oferta.transcontinental.andamento': {
        "en": 'Your {APORTE} coins are laying track across the continent. What the shares fetch depends on the market on the day the books close.',
        "pt": 'Suas {APORTE} moedas estão assentando trilhos continente afora. Quanto as ações valem depende do mercado no dia em que os livros fecharem.',
    },
    'oferta.transcontinental.resultado': {
        "en": 'The books are closed. Pick your return below. The Boom bonus or the Panic loss is settled separately, in the closing notice.',
        "pt": 'Os livros estão fechados. Escolha o seu retorno abaixo. O bônus da Euforia ou a perda do Pânico é acertado à parte, no aviso de fechamento.',
    },
    'oferta.grande_tronco.nome': {
        "en": 'Imperial Grand Trunk',
        "pt": 'Grande Tronco Imperial',
    },
    'oferta.grande_tronco.descricao': {
        "en": 'The trunk line of the Empire, with branches everywhere and a director on every board. Subscribe {APORTE} coins. Return: {RET_MIN} to {RET_MAX}, depending on the preparation. A Railway Boom adds a little; a Railway Panic takes a great deal.',
        "pt": 'A linha-tronco do Império, com ramais por toda parte e um diretor em cada conselho. Subscreva {APORTE} moedas. Retorno: de {RET_MIN} a {RET_MAX}, conforme a preparação. A Euforia das Ferrovias acrescenta pouco; o Pânico nas Ferrovias leva muito.',
    },
    'oferta.grande_tronco.escolha': {
        "en": 'Choose your subscription. The large issue: {APORTE} coins. Timber, bricks, steel beams, coal and steam engines improve the return.',
        "pt": 'Escolha sua subscrição. A emissão grande: {APORTE} moedas. Madeira, tijolos, vigas de aço, carvão e motores a vapor melhoram o retorno.',
    },
    'oferta.grande_tronco.andamento': {
        "en": 'Your {APORTE} coins are on the move, and half the steel in the Empire with them. What the shares fetch depends on the market on the day the books close.',
        "pt": 'Suas {APORTE} moedas estão em movimento, e metade do aço do Império vai junto. Quanto as ações valem depende do mercado no dia em que os livros fecharem.',
    },
    'oferta.grande_tronco.resultado': {
        "en": 'The books are closed. Pick your return below. The Boom bonus or the Panic loss is settled separately, in the closing notice.',
        "pt": 'Os livros estão fechados. Escolha o seu retorno abaixo. O bônus da Euforia ou a perda do Pânico é acertado à parte, no aviso de fechamento.',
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
    'buff.panico.nome': {
        "en": 'Frayed Nerves',
        "pt": 'Nervos abalados',
    },
    'buff.panico.descricao': {
        "en": 'Panic on the exchange: the Investors read the papers before breakfast. Investor satisfaction drops by 5, for up to 10 minutes.',
        "pt": 'Pânico na bolsa: os Investidores leram o jornal antes do café. A satisfação dos Investidores cai 5 pontos, por até 10 minutos.',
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
        "en": 'Boom',
        "pt": 'Euforia',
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
        "en": 'The Telegraph Room is open. Forecasts are now right 85% of the time, and medium offers are open in every sector. Miss Arkwright promises news within the hour.',
        "pt": 'A Sala do Telégrafo está aberta. As previsões agora acertam 85% das vezes, e as ofertas médias de todos os setores já estão abertas. A Srta. Arkwright promete notícias em menos de uma hora.',
    },
    'aviso.era4': {
        "en": 'The Trading Floor is open. Forecasts are now right 95% of the time, and large offers are open in every sector. Now everyone knows everything, sighs Mr. Whitcombe; margins will be thin.',
        "pt": 'O Pregão está aberto. As previsões agora acertam 95% das vezes, e as ofertas grandes de todos os setores já estão abertas. Agora todo mundo sabe de tudo, suspira o Sr. Whitcombe: as margens vão encolher.',
    },
    # ---- Novas na v0.3 ----
    'setor.retorno': {
        "en": 'Capital returned',
        "pt": 'Retorno do capital',
    },
    'setor.mineracao.nome': {
        "en": 'Mining',
        "pt": 'Mineração',
    },
    'setor.mineracao.descricao': {
        "en": 'Coal, iron and the occasional rumour of gold. Mining shares glitter in a Mining Boom and go straight down the shaft in a Panic.',
        "pt": 'Carvão, ferro e, de vez em quando, um boato de ouro. Os títulos de mineração reluzem na Euforia da Mineração e despencam poço abaixo no Pânico.',
    },
    'setor.plantacoes.nome': {
        "en": 'Plantations',
        "pt": 'Plantações',
    },
    'setor.plantacoes.descricao': {
        "en": 'Coffee, rubber and cane from the New World. Plantation shares flourish in a Plantation Boom and wither in a Panic.',
        "pt": 'Café, borracha e cana do Novo Mundo. Os títulos das plantações florescem na Euforia das Plantações e murcham no Pânico.',
    },
    'setor.tesouro.nome': {
        "en": 'Treasury Bonds',
        "pt": 'Títulos do Tesouro',
    },
    'setor.tesouro.descricao': {
        "en": 'The Empire borrows; you lend. A low, fixed return, no goods required, and not the slightest interest in Booms or Panics.',
        "pt": 'O Império toma emprestado; você empresta. Retorno baixo e fixo, sem mercadorias, e nenhum interesse por Euforias ou Pânicos.',
    },
    'oferta.tamanho.P': {
        "en": 'Small',
        "pt": 'Pequena',
    },
    'oferta.tamanho.M': {
        "en": 'Medium',
        "pt": 'Média',
    },
    'oferta.tamanho.G': {
        "en": 'Large',
        "pt": 'Grande',
    },
    'oferta.retorno': {
        "en": 'Base return: {RETORNO}',
        "pt": 'Retorno base: {RETORNO}',
    },
    'oferta.carvoarias_norte.nome': {
        "en": 'Northern Collieries',
        "pt": 'Carvoarias do Norte',
    },
    'oferta.carvoarias_norte.descricao': {
        "en": 'A string of coal pits in the northern hills, short of everything but coal. Subscribe {APORTE} coins. Return: {RET_MIN} to {RET_MAX}, depending on the preparation. A Mining Boom pays more; a Mining Panic, rather less.',
        "pt": 'Uma fileira de poços de carvão nas colinas do norte, onde falta tudo menos carvão. Subscreva {APORTE} moedas. Retorno: de {RET_MIN} a {RET_MAX}, conforme a preparação. A Euforia da Mineração paga mais; o Pânico na Mineração, bem menos.',
    },
    'oferta.carvoarias_norte.escolha': {
        "en": 'Choose your subscription. The small issue: {APORTE} coins. Timber, work clothes and bricks improve the return.',
        "pt": 'Escolha sua subscrição. A emissão pequena: {APORTE} moedas. Madeira, roupas de trabalho e tijolos melhoram o retorno.',
    },
    'oferta.carvoarias_norte.andamento': {
        "en": 'The shafts are sunk and your {APORTE} coins have gone down them. What the shares fetch depends on the market on the day the books close.',
        "pt": 'Os poços estão abertos e suas {APORTE} moedas desceram por eles. Quanto as ações valem depende do mercado no dia em que os livros fecharem.',
    },
    'oferta.carvoarias_norte.resultado': {
        "en": 'The books are closed. Pick your return below. The Boom bonus or the Panic loss is settled separately, in the closing notice.',
        "pt": 'Os livros estão fechados. Escolha o seu retorno abaixo. O bônus da Euforia ou a perda do Pânico é acertado à parte, no aviso de fechamento.',
    },
    'oferta.garimpo_novo_mundo.nome': {
        "en": 'New World Goldfields',
        "pt": 'Garimpo do Novo Mundo',
    },
    'oferta.garimpo_novo_mundo.descricao': {
        "en": 'Gold in the rivers of the New World, or so the prospectus swears. Subscribe {APORTE} coins. Return: {RET_MIN} to {RET_MAX}, depending on the preparation. A Mining Boom pays more; a Mining Panic, a great deal less.',
        "pt": 'Ouro nos rios do Novo Mundo, ou assim jura o prospecto. Subscreva {APORTE} moedas. Retorno: de {RET_MIN} a {RET_MAX}, conforme a preparação. A Euforia da Mineração paga mais; o Pânico na Mineração, muito menos.',
    },
    'oferta.garimpo_novo_mundo.escolha': {
        "en": 'Choose your subscription. The medium issue: {APORTE} coins. Timber, work clothes, bricks and dynamite improve the return.',
        "pt": 'Escolha sua subscrição. A emissão média: {APORTE} moedas. Madeira, roupas de trabalho, tijolos e dinamite melhoram o retorno.',
    },
    'oferta.garimpo_novo_mundo.andamento': {
        "en": 'Your {APORTE} coins are panning the rivers of the New World. What the shares fetch depends on the market on the day the books close.',
        "pt": 'Suas {APORTE} moedas estão bateando os rios do Novo Mundo. Quanto as ações valem depende do mercado no dia em que os livros fecharem.',
    },
    'oferta.garimpo_novo_mundo.resultado': {
        "en": 'The books are closed. Pick your return below. The Boom bonus or the Panic loss is settled separately, in the closing notice.',
        "pt": 'Os livros estão fechados. Escolha o seu retorno abaixo. O bônus da Euforia ou a perda do Pânico é acertado à parte, no aviso de fechamento.',
    },
    'oferta.consolidada_mineira.nome': {
        "en": 'Imperial Consolidated Mines',
        "pt": 'Consolidada Mineira Imperial',
    },
    'oferta.consolidada_mineira.descricao': {
        "en": 'Every pit, shaft and seam worth owning, under one board and one very large seal. Subscribe {APORTE} coins. Return: {RET_MIN} to {RET_MAX}, depending on the preparation. A Mining Boom adds a little; a Mining Panic takes a great deal.',
        "pt": 'Todo poço, galeria e veio que vale a pena ter, sob um só conselho e um carimbo enorme. Subscreva {APORTE} moedas. Retorno: de {RET_MIN} a {RET_MAX}, conforme a preparação. A Euforia da Mineração acrescenta pouco; o Pânico na Mineração leva muito.',
    },
    'oferta.consolidada_mineira.escolha': {
        "en": 'Choose your subscription. The large issue: {APORTE} coins. Timber, work clothes, bricks, dynamite and steam engines improve the return.',
        "pt": 'Escolha sua subscrição. A emissão grande: {APORTE} moedas. Madeira, roupas de trabalho, tijolos, dinamite e motores a vapor melhoram o retorno.',
    },
    'oferta.consolidada_mineira.andamento': {
        "en": 'Your {APORTE} coins have gone underground, and the pumps run day and night. What the shares fetch depends on the market on the day the books close.',
        "pt": 'Suas {APORTE} moedas desceram à terra, e as bombas trabalham dia e noite. Quanto as ações valem depende do mercado no dia em que os livros fecharem.',
    },
    'oferta.consolidada_mineira.resultado': {
        "en": 'The books are closed. Pick your return below. The Boom bonus or the Panic loss is settled separately, in the closing notice.',
        "pt": 'Os livros estão fechados. Escolha o seu retorno abaixo. O bônus da Euforia ou a perda do Pânico é acertado à parte, no aviso de fechamento.',
    },
    'oferta.casa_cafe.nome': {
        "en": 'Coffee Export House',
        "pt": 'Casa Exportadora de Café',
    },
    'oferta.casa_cafe.descricao': {
        "en": 'A trading house shipping New World coffee to every breakfast table in the Old. Subscribe {APORTE} coins. Return: {RET_MIN} to {RET_MAX}, depending on the preparation. A Plantation Boom pays more; a Plantation Panic, rather less.',
        "pt": 'Uma casa comercial que leva o café do Novo Mundo a toda mesa de desjejum do Velho. Subscreva {APORTE} moedas. Retorno: de {RET_MIN} a {RET_MAX}, conforme a preparação. A Euforia das Plantações paga mais; o Pânico nas Plantações, bem menos.',
    },
    'oferta.casa_cafe.escolha': {
        "en": 'Choose your subscription. The small issue: {APORTE} coins. Timber, sailcloth and work clothes improve the return.',
        "pt": 'Escolha sua subscrição. A emissão pequena: {APORTE} moedas. Madeira, velas de navio e roupas de trabalho melhoram o retorno.',
    },
    'oferta.casa_cafe.andamento': {
        "en": 'The first sacks are on the quay and your {APORTE} coins are in them. What the shares fetch depends on the market on the day the books close.',
        "pt": 'As primeiras sacas estão no cais e suas {APORTE} moedas vão dentro delas. Quanto as ações valem depende do mercado no dia em que os livros fecharem.',
    },
    'oferta.casa_cafe.resultado': {
        "en": 'The books are closed. Pick your return below. The Boom bonus or the Panic loss is settled separately, in the closing notice.',
        "pt": 'Os livros estão fechados. Escolha o seu retorno abaixo. O bônus da Euforia ou a perda do Pânico é acertado à parte, no aviso de fechamento.',
    },
    'oferta.sindicato_borracha.nome': {
        "en": 'Rubber Syndicate',
        "pt": 'Sindicato da Borracha',
    },
    'oferta.sindicato_borracha.descricao': {
        "en": 'Rubber from the New World, wanted by every factory that has heard of the bicycle. Subscribe {APORTE} coins. Return: {RET_MIN} to {RET_MAX}, depending on the preparation. A Plantation Boom pays more; a Plantation Panic, a great deal less.',
        "pt": 'Borracha do Novo Mundo, cobiçada por toda fábrica que já ouviu falar de bicicleta. Subscreva {APORTE} moedas. Retorno: de {RET_MIN} a {RET_MAX}, conforme a preparação. A Euforia das Plantações paga mais; o Pânico nas Plantações, muito menos.',
    },
    'oferta.sindicato_borracha.escolha': {
        "en": 'Choose your subscription. The medium issue: {APORTE} coins. Timber, sailcloth, work clothes and rum improve the return.',
        "pt": 'Escolha sua subscrição. A emissão média: {APORTE} moedas. Madeira, velas de navio, roupas de trabalho e rum melhoram o retorno.',
    },
    'oferta.sindicato_borracha.andamento': {
        "en": 'Your {APORTE} coins are being tapped, drop by drop, from the trees of the New World. What the shares fetch depends on the market on the day the books close.',
        "pt": 'Suas {APORTE} moedas estão sendo sangradas, gota a gota, das seringueiras do Novo Mundo. Quanto as ações valem depende do mercado no dia em que os livros fecharem.',
    },
    'oferta.sindicato_borracha.resultado': {
        "en": 'The books are closed. Pick your return below. The Boom bonus or the Panic loss is settled separately, in the closing notice.',
        "pt": 'Os livros estão fechados. Escolha o seu retorno abaixo. O bônus da Euforia ou a perda do Pânico é acertado à parte, no aviso de fechamento.',
    },
    'oferta.truste_plantacoes.nome': {
        "en": 'Plantation Trust',
        "pt": 'Truste das Plantações',
    },
    'oferta.truste_plantacoes.descricao': {
        "en": 'Cane, coffee, cocoa and rubber, bought up field by field until the map ran out. Subscribe {APORTE} coins. Return: {RET_MIN} to {RET_MAX}, depending on the preparation. A Plantation Boom adds a little; a Plantation Panic takes a great deal.',
        "pt": 'Cana, café, cacau e borracha, comprados lavoura a lavoura até o mapa acabar. Subscreva {APORTE} moedas. Retorno: de {RET_MIN} a {RET_MAX}, conforme a preparação. A Euforia das Plantações acrescenta pouco; o Pânico nas Plantações leva muito.',
    },
    'oferta.truste_plantacoes.escolha': {
        "en": 'Choose your subscription. The large issue: {APORTE} coins. Timber, sailcloth, work clothes, rum and steam engines improve the return.',
        "pt": 'Escolha sua subscrição. A emissão grande: {APORTE} moedas. Madeira, velas de navio, roupas de trabalho, rum e motores a vapor melhoram o retorno.',
    },
    'oferta.truste_plantacoes.andamento': {
        "en": 'Your {APORTE} coins are spread over half the New World, and the mills work through the night. What the shares fetch depends on the market on the day the books close.',
        "pt": 'Suas {APORTE} moedas estão espalhadas por meio Novo Mundo, e os engenhos trabalham noite adentro. Quanto as ações valem depende do mercado no dia em que os livros fecharem.',
    },
    'oferta.truste_plantacoes.resultado': {
        "en": 'The books are closed. Pick your return below. The Boom bonus or the Panic loss is settled separately, in the closing notice.',
        "pt": 'Os livros estão fechados. Escolha o seu retorno abaixo. O bônus da Euforia ou a perda do Pânico é acertado à parte, no aviso de fechamento.',
    },
    'oferta.tesouro_p.nome': {
        "en": 'Imperial 3% Consols',
        "pt": 'Consolidados Imperiais a 3%',
    },
    'oferta.tesouro_p.descricao': {
        "en": "The Empire's own paper: dull, dependable and quite indifferent to the market. Subscribe {APORTE} coins; get back {RET_MIN}, Boom or Panic.",
        "pt": 'O papel do próprio Império: monótono, confiável e bem indiferente ao mercado. Subscreva {APORTE} moedas; receba {RET_MIN}, com Euforia ou com Pânico.',
    },
    'oferta.tesouro_p.escolha': {
        "en": 'Choose your subscription. The small issue: {APORTE} coins. No goods required: the return is fixed and low, and the market cycle does not touch it.',
        "pt": 'Escolha sua subscrição. A emissão pequena: {APORTE} moedas. Não pede mercadorias: o retorno é fixo e baixo, e o ciclo do mercado não o afeta.',
    },
    'oferta.tesouro_p.andamento': {
        "en": 'Your {APORTE} coins are resting in the Treasury vaults. Mr. Whitcombe approves; he has nothing further to add.',
        "pt": 'Suas {APORTE} moedas descansam nos cofres do Tesouro. O Sr. Whitcombe aprova; não tem mais nada a acrescentar.',
    },
    'oferta.tesouro_p.resultado': {
        "en": 'The bonds have matured. Pick your return below: the fixed return, with no bonus and no loss, exactly as promised.',
        "pt": 'Os títulos venceram. Escolha o seu retorno abaixo: o retorno fixo, sem bônus nem perda, exatamente como prometido.',
    },
    'oferta.tesouro_m.nome': {
        "en": 'Admiralty Loan',
        "pt": 'Empréstimo do Almirantado',
    },
    'oferta.tesouro_m.descricao': {
        "en": "Money for the Navy's new ironclads, repaid by a government that has never missed a payment it can remember. Subscribe {APORTE} coins; get back {RET_MIN}, Boom or Panic.",
        "pt": 'Dinheiro para os novos encouraçados da Marinha, pago por um governo que nunca atrasou um pagamento de que se lembre. Subscreva {APORTE} moedas; receba {RET_MIN}, com Euforia ou com Pânico.',
    },
    'oferta.tesouro_m.escolha': {
        "en": 'Choose your subscription. The medium issue: {APORTE} coins. No goods required: the return is fixed and low, and the market cycle does not touch it.',
        "pt": 'Escolha sua subscrição. A emissão média: {APORTE} moedas. Não pede mercadorias: o retorno é fixo e baixo, e o ciclo do mercado não o afeta.',
    },
    'oferta.tesouro_m.andamento': {
        "en": 'Your {APORTE} coins are afloat with the fleet, in the safest possible sense. Mr. Whitcombe sleeps soundly.',
        "pt": 'Suas {APORTE} moedas navegam com a esquadra, no sentido mais seguro possível. O Sr. Whitcombe dorme tranquilo.',
    },
    'oferta.tesouro_m.resultado': {
        "en": 'The bonds have matured. Pick your return below: the fixed return, with no bonus and no loss, exactly as promised.',
        "pt": 'Os títulos venceram. Escolha o seu retorno abaixo: o retorno fixo, sem bônus nem perda, exatamente como prometido.',
    },
    'oferta.tesouro_g.nome': {
        "en": 'Coronation Loan',
        "pt": 'Empréstimo da Coroação',
    },
    'oferta.tesouro_g.descricao': {
        "en": 'Raised for a coronation that cost rather more than planned, and guaranteed by the Crown itself. Subscribe {APORTE} coins; get back {RET_MIN}, Boom or Panic.',
        "pt": 'Levantado para uma coroação que custou bem mais que o previsto, e garantido pela própria Coroa. Subscreva {APORTE} moedas; receba {RET_MIN}, com Euforia ou com Pânico.',
    },
    'oferta.tesouro_g.escolha': {
        "en": 'Choose your subscription. The large issue: {APORTE} coins. No goods required: the return is fixed and low, and the market cycle does not touch it.',
        "pt": 'Escolha sua subscrição. A emissão grande: {APORTE} moedas. Não pede mercadorias: o retorno é fixo e baixo, e o ciclo do mercado não o afeta.',
    },
    'oferta.tesouro_g.andamento': {
        "en": 'Your {APORTE} coins are in the keeping of the Crown. Whatever the exchange does, Mr. Whitcombe observes, the Crown will still be there.',
        "pt": 'Suas {APORTE} moedas estão sob a guarda da Coroa. Faça a bolsa o que fizer, observa o Sr. Whitcombe, a Coroa continuará lá.',
    },
    'oferta.tesouro_g.resultado': {
        "en": 'The bonds have matured. Pick your return below: the fixed return, with no bonus and no loss, exactly as promised.',
        "pt": 'Os títulos venceram. Escolha o seu retorno abaixo: o retorno fixo, sem bônus nem perda, exatamente como prometido.',
    },
    'fechamento.linha_costeira.euforia': {
        "en": 'The Coastal Branch Line closed in the Railway Boom: {VALOR} extra coins paid. Collect your return {NO_PREDIO}. Mr. Whitcombe suggests you not get used to it.',
        "pt": 'A Linha Férrea Costeira fechou na Euforia das Ferrovias: {VALOR} moedas extras pagas. Retire o retorno {NO_PREDIO}. O Sr. Whitcombe pede que não se acostume.',
    },
    'fechamento.linha_costeira.panico': {
        "en": 'The Coastal Branch Line closed in the Railway Panic: {VALOR} coins lost. Collect what is left at the Exchange. Mr. Whitcombe offers his condolences and a chair.',
        "pt": 'A Linha Férrea Costeira fechou em pleno Pânico nas Ferrovias: {VALOR} moedas perdidas. Retire o que sobrou na Bolsa. O Sr. Whitcombe oferece os pêsames e uma cadeira.',
    },
    'fechamento.linha_costeira.calmaria': {
        "en": 'The Coastal Branch Line closed in Calm: no bonus, no loss. Collect your return at the Exchange. Dull, says Mr. Whitcombe, and entirely satisfactory.',
        "pt": 'A Linha Férrea Costeira fechou na Calmaria: sem bônus nem perda. Retire o retorno na Bolsa. Monótono, diz o Sr. Whitcombe, e plenamente satisfatório.',
    },
    'fechamento.linha_costeira.outro': {
        "en": 'The Coastal Branch Line closed while the market stirred elsewhere: no bonus, no loss; railways sat it out. Collect your return at the Exchange. Mr. Whitcombe calls that a quiet blessing.',
        "pt": 'A Linha Férrea Costeira fechou com o mercado agitado em outro setor: sem bônus nem perda; as ferrovias ficaram de fora. Retire o retorno na Bolsa. O Sr. Whitcombe chama isso de bênção discreta.',
    },
    'fechamento.transcontinental.euforia': {
        "en": 'The Transcontinental Railway closed in the Railway Boom: {VALOR} extra coins paid. Collect your return {NO_PREDIO}. Miss Arkwright wired the news before the bell had stopped ringing.',
        "pt": 'A Ferrovia Transcontinental fechou na Euforia das Ferrovias: {VALOR} moedas extras pagas. Retire o retorno {NO_PREDIO}. A Srta. Arkwright telegrafou a notícia antes de o sino parar de tocar.',
    },
    'fechamento.transcontinental.panico': {
        "en": 'The Transcontinental Railway closed in the Railway Panic: {VALOR} coins lost. Collect what is left at the Exchange. Mr. Whitcombe has sent for two chairs.',
        "pt": 'A Ferrovia Transcontinental fechou em pleno Pânico nas Ferrovias: {VALOR} moedas perdidas. Retire o que sobrou na Bolsa. O Sr. Whitcombe já mandou buscar duas cadeiras.',
    },
    'fechamento.transcontinental.calmaria': {
        "en": 'The Transcontinental Railway closed in Calm: no bonus, no loss. Collect your return at the Exchange. A whole continent crossed without incident; Mr. Whitcombe finds it almost suspicious.',
        "pt": 'A Ferrovia Transcontinental fechou na Calmaria: sem bônus nem perda. Retire o retorno na Bolsa. Um continente inteiro sem incidentes; o Sr. Whitcombe acha isso quase suspeito.',
    },
    'fechamento.transcontinental.outro': {
        "en": 'The Transcontinental Railway closed while the market stirred elsewhere: no bonus, no loss; railways sat it out. Collect your return at the Exchange. The trains, Mr. Whitcombe notes, ran on time regardless.',
        "pt": 'A Ferrovia Transcontinental fechou com o mercado agitado em outro setor: sem bônus nem perda; as ferrovias ficaram de fora. Retire o retorno na Bolsa. Os trens, nota o Sr. Whitcombe, chegaram no horário mesmo assim.',
    },
    'fechamento.grande_tronco.euforia': {
        "en": 'The Imperial Grand Trunk closed in the Railway Boom: {VALOR} extra coins paid. Collect your return {NO_PREDIO}. On a sum this size, says Mr. Whitcombe, it is small change; he will take it all the same.',
        "pt": 'O Grande Tronco Imperial fechou na Euforia das Ferrovias: {VALOR} moedas extras pagas. Retire o retorno {NO_PREDIO}. Numa soma desse tamanho, diz o Sr. Whitcombe, é troco miúdo; ainda assim, ele aceita.',
    },
    'fechamento.grande_tronco.panico': {
        "en": 'The Imperial Grand Trunk closed in the Railway Panic: {VALOR} coins lost. Collect what is left at the Exchange. Mr. Whitcombe has drawn the blinds and asked not to be disturbed.',
        "pt": 'O Grande Tronco Imperial fechou em pleno Pânico nas Ferrovias: {VALOR} moedas perdidas. Retire o que sobrou na Bolsa. O Sr. Whitcombe fechou as persianas e pediu para não ser incomodado.',
    },
    'fechamento.grande_tronco.calmaria': {
        "en": 'The Imperial Grand Trunk closed in Calm: no bonus, no loss. Collect your return at the Exchange. A fortune in, a little more out, says Mr. Whitcombe, and not one new grey hair.',
        "pt": 'O Grande Tronco Imperial fechou na Calmaria: sem bônus nem perda. Retire o retorno na Bolsa. Entrou uma fortuna, saiu um pouco mais, diz o Sr. Whitcombe, e nem um cabelo branco a mais.',
    },
    'fechamento.grande_tronco.outro': {
        "en": 'The Imperial Grand Trunk closed while the market stirred elsewhere: no bonus, no loss; railways sat it out. Collect your return at the Exchange. Mr. Whitcombe asks for nothing more.',
        "pt": 'O Grande Tronco Imperial fechou com o mercado agitado em outro setor: sem bônus nem perda; as ferrovias ficaram de fora. Retire o retorno na Bolsa. O Sr. Whitcombe não pede mais nada.',
    },
    'fechamento.carvoarias_norte.euforia': {
        "en": 'The Northern Collieries closed in the Mining Boom: {VALOR} extra coins paid. Collect your return {NO_PREDIO}. Coal, says Mr. Whitcombe, is dirty work but clean money.',
        "pt": 'As Carvoarias do Norte fecharam na Euforia da Mineração: {VALOR} moedas extras pagas. Retire o retorno {NO_PREDIO}. Carvão, diz o Sr. Whitcombe, é serviço sujo mas dinheiro limpo.',
    },
    'fechamento.carvoarias_norte.panico': {
        "en": 'The Northern Collieries closed in the Mining Panic: {VALOR} coins lost. Collect what is left at the Exchange. Mr. Whitcombe offers a handkerchief; there is soot on your cuffs.',
        "pt": 'As Carvoarias do Norte fecharam em pleno Pânico na Mineração: {VALOR} moedas perdidas. Retire o que sobrou na Bolsa. O Sr. Whitcombe oferece um lenço; há fuligem nos seus punhos.',
    },
    'fechamento.carvoarias_norte.calmaria': {
        "en": 'The Northern Collieries closed in Calm: no bonus, no loss. Collect your return at the Exchange. Steady as a coal seam, says Mr. Whitcombe, approvingly.',
        "pt": 'As Carvoarias do Norte fecharam na Calmaria: sem bônus nem perda. Retire o retorno na Bolsa. Firme como um veio de carvão, aprova o Sr. Whitcombe.',
    },
    'fechamento.carvoarias_norte.outro': {
        "en": 'The Northern Collieries closed while the market stirred elsewhere: no bonus, no loss; mining sat it out. Collect your return at the Exchange. Down the pits, says Mr. Whitcombe, nobody even noticed.',
        "pt": 'As Carvoarias do Norte fecharam com o mercado agitado em outro setor: sem bônus nem perda; a mineração ficou de fora. Retire o retorno na Bolsa. Lá no fundo do poço, diz o Sr. Whitcombe, ninguém notou.',
    },
    'fechamento.garimpo_novo_mundo.euforia': {
        "en": 'The New World Goldfields closed in the Mining Boom: {VALOR} extra coins paid. Collect your return {NO_PREDIO}. Real gold, marvels Mr. Whitcombe; he had his doubts.',
        "pt": 'O Garimpo do Novo Mundo fechou na Euforia da Mineração: {VALOR} moedas extras pagas. Retire o retorno {NO_PREDIO}. Ouro de verdade, admira-se o Sr. Whitcombe; ele tinha suas dúvidas.',
    },
    'fechamento.garimpo_novo_mundo.panico': {
        "en": "The New World Goldfields closed in the Mining Panic: {VALOR} coins lost. Collect what is left at the Exchange. Fool's gold, sighs Mr. Whitcombe, is the commonest kind.",
        "pt": 'O Garimpo do Novo Mundo fechou em pleno Pânico na Mineração: {VALOR} moedas perdidas. Retire o que sobrou na Bolsa. Ouro de tolo, suspira o Sr. Whitcombe, é o mais comum que há.',
    },
    'fechamento.garimpo_novo_mundo.calmaria': {
        "en": 'The New World Goldfields closed in Calm: no bonus, no loss. Collect your return at the Exchange. A rush without the rushing, says Mr. Whitcombe; his favourite kind.',
        "pt": 'O Garimpo do Novo Mundo fechou na Calmaria: sem bônus nem perda. Retire o retorno na Bolsa. Corrida do ouro sem correria, diz o Sr. Whitcombe; a sua favorita.',
    },
    'fechamento.garimpo_novo_mundo.outro': {
        "en": 'The New World Goldfields closed while the market stirred elsewhere: no bonus, no loss; mining sat it out. Collect your return at the Exchange. The prospectors, Mr. Whitcombe reports, kept panning regardless.',
        "pt": 'O Garimpo do Novo Mundo fechou com o mercado agitado em outro setor: sem bônus nem perda; a mineração ficou de fora. Retire o retorno na Bolsa. Os garimpeiros, conta o Sr. Whitcombe, seguiram bateando mesmo assim.',
    },
    'fechamento.consolidada_mineira.euforia': {
        "en": 'The Imperial Consolidated Mines closed in the Mining Boom: {VALOR} extra coins paid. Collect your return {NO_PREDIO}. Mr. Whitcombe calls it a modest triumph, the only kind he trusts.',
        "pt": 'A Consolidada Mineira Imperial fechou na Euforia da Mineração: {VALOR} moedas extras pagas. Retire o retorno {NO_PREDIO}. O Sr. Whitcombe chama isso de triunfo modesto, o único tipo em que confia.',
    },
    'fechamento.consolidada_mineira.panico': {
        "en": 'The Imperial Consolidated Mines closed in the Mining Panic: {VALOR} coins lost. Collect what is left at the Exchange. Mr. Whitcombe has gone down to the vaults and not come back up.',
        "pt": 'A Consolidada Mineira Imperial fechou em pleno Pânico na Mineração: {VALOR} moedas perdidas. Retire o que sobrou na Bolsa. O Sr. Whitcombe desceu aos cofres e ainda não voltou.',
    },
    'fechamento.consolidada_mineira.calmaria': {
        "en": 'The Imperial Consolidated Mines closed in Calm: no bonus, no loss. Collect your return at the Exchange. Every shaft accounted for, says Mr. Whitcombe, and every coin too.',
        "pt": 'A Consolidada Mineira Imperial fechou na Calmaria: sem bônus nem perda. Retire o retorno na Bolsa. Todos os poços em ordem, diz o Sr. Whitcombe, e todas as moedas também.',
    },
    'fechamento.consolidada_mineira.outro': {
        "en": 'The Imperial Consolidated Mines closed while the market stirred elsewhere: no bonus, no loss; mining sat it out. Collect your return at the Exchange. Mr. Whitcombe admires a company that keeps its head down.',
        "pt": 'A Consolidada Mineira Imperial fechou com o mercado agitado em outro setor: sem bônus nem perda; a mineração ficou de fora. Retire o retorno na Bolsa. O Sr. Whitcombe aprecia empresa que não chama atenção.',
    },
    'fechamento.casa_cafe.euforia': {
        "en": 'The Coffee Export House closed in the Plantation Boom: {VALOR} extra coins paid. Collect your return {NO_PREDIO}. Mr. Whitcombe, a tea drinker, is prepared to reconsider.',
        "pt": 'A Casa Exportadora de Café fechou na Euforia das Plantações: {VALOR} moedas extras pagas. Retire o retorno {NO_PREDIO}. O Sr. Whitcombe, que só bebe chá, admite rever suas opiniões.',
    },
    'fechamento.casa_cafe.panico': {
        "en": 'The Coffee Export House closed in the Plantation Panic: {VALOR} coins lost. Collect what is left at the Exchange. Mr. Whitcombe offers you a cup of tea, pointedly.',
        "pt": 'A Casa Exportadora de Café fechou em pleno Pânico nas Plantações: {VALOR} moedas perdidas. Retire o que sobrou na Bolsa. O Sr. Whitcombe oferece, não por acaso, uma xícara de chá.',
    },
    'fechamento.casa_cafe.calmaria': {
        "en": 'The Coffee Export House closed in Calm: no bonus, no loss. Collect your return at the Exchange. Steady and unexciting, says Mr. Whitcombe, unlike the coffee.',
        "pt": 'A Casa Exportadora de Café fechou na Calmaria: sem bônus nem perda. Retire o retorno na Bolsa. Firme e sem emoção, diz o Sr. Whitcombe, ao contrário do café.',
    },
    'fechamento.casa_cafe.outro': {
        "en": 'The Coffee Export House closed while the market stirred elsewhere: no bonus, no loss; plantations sat it out. Collect your return at the Exchange. The beans, Mr. Whitcombe notes, ripened all the same.',
        "pt": 'A Casa Exportadora de Café fechou com o mercado agitado em outro setor: sem bônus nem perda; as plantações ficaram de fora. Retire o retorno na Bolsa. Os grãos, nota o Sr. Whitcombe, amadureceram do mesmo jeito.',
    },
    'fechamento.sindicato_borracha.euforia': {
        "en": 'The Rubber Syndicate closed in the Plantation Boom: {VALOR} extra coins paid. Collect your return {NO_PREDIO}. Rubber stretches, says Mr. Whitcombe; let us not test how far.',
        "pt": 'O Sindicato da Borracha fechou na Euforia das Plantações: {VALOR} moedas extras pagas. Retire o retorno {NO_PREDIO}. A borracha estica, diz o Sr. Whitcombe; melhor não testar até onde.',
    },
    'fechamento.sindicato_borracha.panico': {
        "en": 'The Rubber Syndicate closed in the Plantation Panic: {VALOR} coins lost. Collect what is left at the Exchange. Rubber bounces, Mr. Whitcombe observes; rubber shares, alas, do not.',
        "pt": 'O Sindicato da Borracha fechou em pleno Pânico nas Plantações: {VALOR} moedas perdidas. Retire o que sobrou na Bolsa. A borracha quica, observa o Sr. Whitcombe; os títulos dela, infelizmente, não.',
    },
    'fechamento.sindicato_borracha.calmaria': {
        "en": 'The Rubber Syndicate closed in Calm: no bonus, no loss. Collect your return at the Exchange. Nothing stretched, nothing snapped, says Mr. Whitcombe, contentedly.',
        "pt": 'O Sindicato da Borracha fechou na Calmaria: sem bônus nem perda. Retire o retorno na Bolsa. Nada esticou, nada arrebentou, diz o Sr. Whitcombe, satisfeito.',
    },
    'fechamento.sindicato_borracha.outro': {
        "en": 'The Rubber Syndicate closed while the market stirred elsewhere: no bonus, no loss; plantations sat it out. Collect your return at the Exchange. Mr. Whitcombe finds the rubber trade restful, for once.',
        "pt": 'O Sindicato da Borracha fechou com o mercado agitado em outro setor: sem bônus nem perda; as plantações ficaram de fora. Retire o retorno na Bolsa. O Sr. Whitcombe acha o comércio da borracha repousante, para variar.',
    },
    'fechamento.truste_plantacoes.euforia': {
        "en": 'The Plantation Trust closed in the Plantation Boom: {VALOR} extra coins paid. Collect your return {NO_PREDIO}. Half the New World, says Mr. Whitcombe, and a fair slice of the profits.',
        "pt": 'O Truste das Plantações fechou na Euforia das Plantações: {VALOR} moedas extras pagas. Retire o retorno {NO_PREDIO}. Meio Novo Mundo, diz o Sr. Whitcombe, e uma boa fatia do lucro.',
    },
    'fechamento.truste_plantacoes.panico': {
        "en": 'The Plantation Trust closed in the Plantation Panic: {VALOR} coins lost. Collect what is left at the Exchange. Mr. Whitcombe has given up sugar in his tea, as a mark of respect.',
        "pt": 'O Truste das Plantações fechou em pleno Pânico nas Plantações: {VALOR} moedas perdidas. Retire o que sobrou na Bolsa. O Sr. Whitcombe cortou o açúcar do chá, em sinal de luto.',
    },
    'fechamento.truste_plantacoes.calmaria': {
        "en": 'The Plantation Trust closed in Calm: no bonus, no loss. Collect your return at the Exchange. A whole harvest without drama; Mr. Whitcombe finds it almost suspicious.',
        "pt": 'O Truste das Plantações fechou na Calmaria: sem bônus nem perda. Retire o retorno na Bolsa. Uma safra inteira sem drama; o Sr. Whitcombe acha isso quase suspeito.',
    },
    'fechamento.truste_plantacoes.outro': {
        "en": 'The Plantation Trust closed while the market stirred elsewhere: no bonus, no loss; plantations sat it out. Collect your return at the Exchange. Mr. Whitcombe recommends boredom to everyone.',
        "pt": 'O Truste das Plantações fechou com o mercado agitado em outro setor: sem bônus nem perda; as plantações ficaram de fora. Retire o retorno na Bolsa. O Sr. Whitcombe recomenda o tédio a todos.',
    },
    'fase.euforia.ferrovias': {
        "en": 'Railway Boom',
        "pt": 'Euforia das Ferrovias',
    },
    'fase.panico.ferrovias': {
        "en": 'Railway Panic',
        "pt": 'Pânico nas Ferrovias',
    },
    'aviso.previsao.ferrovias': {
        "en": 'Mr. Whitcombe is putting his money on railways for the next Boom. He has been wrong before, though he does not care to say when.',
        "pt": 'O Sr. Whitcombe aposta nas ferrovias para a próxima Euforia. Já errou antes, mas prefere não dizer quando.',
    },
    'aviso.euforia.ferrovias': {
        "en": 'Railway Boom! Railway shares are climbing.',
        "pt": 'Euforia das Ferrovias! Os títulos ferroviários sobem.',
    },
    'aviso.panico.ferrovias': {
        "en": 'Panic on the exchange! Railway shares are falling. Mr. Whitcombe expects Calm to follow, once everyone has finished shouting.',
        "pt": 'Pânico nas Ferrovias! Os títulos ferroviários despencam. O Sr. Whitcombe espera a Calmaria em seguida, assim que todos pararem de gritar.',
    },
    'artigo.euforia.ferrovias.manchete': {
        "en": 'Railway fever grips the exchange',
        "pt": 'Febre ferroviária toma conta da bolsa',
    },
    'artigo.euforia.ferrovias.texto': {
        "en": 'Railway shares climbed sharply as investors rushed to subscribe to new lines. Queues formed outside the Brokerage Office before opening. Mr. Whitcombe reminded them that rails run in two directions.',
        "pt": 'Os títulos ferroviários subiram com força enquanto investidores corriam para subscrever novas linhas. Formaram-se filas diante do Escritório de Corretagem antes da abertura. O Sr. Whitcombe lembrou que trilhos correm nos dois sentidos.',
    },
    'artigo.panico.ferrovias.manchete': {
        "en": 'Railway shares collapse in panic',
        "pt": 'Títulos ferroviários desabam no pânico',
    },
    'artigo.panico.ferrovias.texto': {
        "en": 'The railway boom ended abruptly as sellers flooded the exchange. Shares lost a third of their value in a single afternoon. Several subscribers were seen leaving the Brokerage Office without their hats.',
        "pt": 'A euforia das ferrovias acabou de repente quando os vendedores inundaram a bolsa. Os títulos perderam um terço do valor numa só tarde. Vários subscritores foram vistos saindo do Escritório de Corretagem sem o chapéu.',
    },
    'especial.panico.ferrovias.manchete': {
        "en": 'PANIC! THE RAILWAY BUBBLE BURSTS',
        "pt": 'PÂNICO! ESTOURA A BOLHA DOS TRILHOS',
    },
    'especial.panico.ferrovias.texto': {
        "en": 'Ruin on the exchange! Railway shares are in free fall and every broker in town is selling. Crowds besiege the Brokerage Office. Mr. Whitcombe, pale but composed: “I did say rails run in two directions.”',
        "pt": 'Ruína na bolsa! Os títulos ferroviários estão em queda livre e todo corretor da cidade está vendendo. Multidões cercam o Escritório de Corretagem. O Sr. Whitcombe, pálido mas sereno: “Eu avisei que trilhos correm nos dois sentidos.”',
    },
    'buff.euforia.ferrovias.nome': {
        "en": 'Orders for Iron',
        "pt": 'Encomendas de ferro',
    },
    'buff.euforia.ferrovias.descricao': {
        "en": 'Railway Boom: every new line wants iron. +5% productivity for furnaces, steelworks, charcoal kilns, and coal and iron mines, for up to 10 minutes.',
        "pt": 'Euforia das Ferrovias: toda linha nova quer ferro. +5% de produtividade em siderúrgicas, fábricas de vigas, carvoarias e minas de carvão e de ferro, por até 10 minutos.',
    },
    'fase.euforia.mineracao': {
        "en": 'Mining Boom',
        "pt": 'Euforia da Mineração',
    },
    'fase.panico.mineracao': {
        "en": 'Mining Panic',
        "pt": 'Pânico na Mineração',
    },
    'aviso.previsao.mineracao': {
        "en": 'Mr. Whitcombe is putting his money on mining for the next Boom. He admits that a hunch is not an assay.',
        "pt": 'O Sr. Whitcombe aposta na mineração para a próxima Euforia. Admite que palpite não é laudo de ensaio.',
    },
    'aviso.euforia.mineracao': {
        "en": 'Mining Boom! Mining shares are climbing.',
        "pt": 'Euforia da Mineração! Os títulos de mineração sobem.',
    },
    'aviso.panico.mineracao': {
        "en": 'Panic in mining! Mining shares are plunging. Mr. Whitcombe expects Calm to follow, once the dust has settled.',
        "pt": 'Pânico na Mineração! Os títulos de mineração despencam. O Sr. Whitcombe espera a Calmaria em seguida, assim que a poeira baixar.',
    },
    'artigo.euforia.mineracao.manchete': {
        "en": 'Gold fever grips the exchange',
        "pt": 'Febre do ouro toma conta da bolsa',
    },
    'artigo.euforia.mineracao.texto': {
        "en": "Mining shares soared on reports of fresh gold strikes in the New World. Prospectors' maps changed hands at extravagant prices. Mr. Whitcombe observed that most of the gold he had seen so far was on paper.",
        "pt": 'Os títulos de mineração dispararam com notícias de novos achados de ouro no Novo Mundo. Mapas de garimpeiros trocaram de mãos a preços extravagantes. O Sr. Whitcombe observou que quase todo o ouro que viu até agora era de papel.',
    },
    'artigo.panico.mineracao.manchete': {
        "en": 'Mining shares collapse as the seams run thin',
        "pt": 'Títulos de mineração desabam: os veios secaram',
    },
    'artigo.panico.mineracao.texto': {
        "en": 'The gold rush ended in a rush for the door. Assays from the New World came back disappointing, and mining shares lost a third of their value by evening. One subscriber was heard offering a shovel in part payment.',
        "pt": 'A corrida do ouro terminou numa corrida para a porta. Os ensaios do Novo Mundo decepcionaram, e os títulos de mineração perderam um terço do valor até a noite. Um subscritor foi ouvido oferecendo uma pá como parte do pagamento.',
    },
    'especial.panico.mineracao.manchete': {
        "en": 'PANIC! THE GOLD RUSH RUNS DRY',
        "pt": 'PÂNICO! SECA A CORRIDA DO OURO',
    },
    'especial.panico.mineracao.texto': {
        "en": 'Ruin on the exchange! Mining shares are worth less than the ore they never found, and every broker in town is selling. Crowds besiege the Brokerage Office. Mr. Whitcombe, pale but composed: “Not all that glitters, gentlemen.”',
        "pt": 'Ruína na bolsa! Os títulos de mineração valem menos que o minério que nunca acharam, e todo corretor da cidade está vendendo. Multidões cercam o Escritório de Corretagem. O Sr. Whitcombe, pálido mas sereno: “Nem tudo que reluz, senhores.”',
    },
    'buff.euforia.mineracao.nome': {
        "en": 'Every Seam Worked',
        "pt": 'Todos os veios em lavra',
    },
    'buff.euforia.mineracao.descricao': {
        "en": 'Mining Boom: every seam is worth digging. +5% productivity for coal, iron, zinc, copper and gold mines, for up to 10 minutes.',
        "pt": 'Euforia da Mineração: todo veio vale a pena. +5% de produtividade em minas de carvão, ferro, zinco, cobre e ouro, por até 10 minutos.',
    },
    'fase.euforia.plantacoes': {
        "en": 'Plantation Boom',
        "pt": 'Euforia das Plantações',
    },
    'fase.panico.plantacoes': {
        "en": 'Plantation Panic',
        "pt": 'Pânico nas Plantações',
    },
    'aviso.previsao.plantacoes': {
        "en": 'Mr. Whitcombe is putting his money on plantations for the next Boom. Harvests, he concedes, have a mind of their own.',
        "pt": 'O Sr. Whitcombe aposta nas plantações para a próxima Euforia. Safras, reconhece ele, têm vontade própria.',
    },
    'aviso.euforia.plantacoes': {
        "en": 'Plantation Boom! Plantation shares are climbing.',
        "pt": 'Euforia das Plantações! Os títulos das plantações sobem.',
    },
    'aviso.panico.plantacoes': {
        "en": 'Panic in the plantations! Plantation shares are wilting. Mr. Whitcombe expects Calm to follow, once the warehouses are cleared.',
        "pt": 'Pânico nas Plantações! Os títulos das plantações despencam. O Sr. Whitcombe espera a Calmaria em seguida, assim que os armazéns esvaziarem.',
    },
    'artigo.euforia.plantacoes.manchete': {
        "en": 'Coffee fever: plantation shares soar',
        "pt": 'Febre do café: títulos das plantações disparam',
    },
    'artigo.euforia.plantacoes.texto': {
        "en": 'Coffee and rubber prices climbed to new heights and plantation shares followed. Ship-owners report every hold to the New World booked. Mr. Whitcombe noted that a sack of beans is not yet a cup of coffee.',
        "pt": 'Os preços do café e da borracha bateram recordes e os títulos das plantações foram atrás. Os armadores dizem que não sobra porão livre para o Novo Mundo. O Sr. Whitcombe lembrou que saca de grão ainda não é xícara de café.',
    },
    'artigo.panico.plantacoes.manchete': {
        "en": 'Plantation shares wilt in panic',
        "pt": 'Títulos das plantações murcham no pânico',
    },
    'artigo.panico.plantacoes.texto': {
        "en": 'The coffee boom turned bitter overnight as warehouses filled with unsold sacks. Plantation shares halved by the closing bell. Planters were seen at the Brokerage Office, hats in hand and mud on their boots.',
        "pt": 'A euforia do café amargou da noite para o dia, com os armazéns cheios de sacas encalhadas. Os títulos das plantações caíram pela metade até o fechamento. Fazendeiros foram vistos no Escritório de Corretagem, de chapéu na mão e lama nas botas.',
    },
    'especial.panico.plantacoes.manchete': {
        "en": 'PANIC! THE COFFEE BUBBLE BURSTS',
        "pt": 'PÂNICO! ESTOURA A BOLHA DO CAFÉ',
    },
    'especial.panico.plantacoes.texto': {
        "en": 'Ruin on the exchange! Plantation shares are in free fall and unsold sacks are piling up on every quay. Crowds besiege the Brokerage Office. Mr. Whitcombe, pale but composed: “Harvests, like markets, have their seasons.”',
        "pt": 'Ruína na bolsa! Os títulos das plantações estão em queda livre e as sacas encalhadas se amontoam em todo cais. Multidões cercam o Escritório de Corretagem. O Sr. Whitcombe, pálido mas sereno: “Safras, como mercados, têm estação.”',
    },
    'buff.euforia.plantacoes.nome': {
        "en": 'Orders from the Old World',
        "pt": 'Encomendas do Velho Mundo',
    },
    'buff.euforia.plantacoes.descricao': {
        "en": 'Plantation Boom: the Old World wants everything the New World grows. +5% productivity for New World sugar cane, tobacco, cotton, cocoa, rubber, coffee, banana and corn farms, for up to 10 minutes.',
        "pt": 'Euforia das Plantações: o Velho Mundo quer tudo o que o Novo Mundo planta. +5% de produtividade nas fazendas do Novo Mundo de cana, tabaco, algodão, cacau, borracha, café, banana e milho, por até 10 minutos.',
    },
    'tip.prev_setor': {
        "en": 'Next boom forecast',
        "pt": 'Próxima Euforia prevista',
    },
    # v1.0: especialistas das faixas de confiança 300 (incomum) e 400 (raro)
    'premio.especialista.nome': {
        "en": 'Capital, Dividend and Specialist',
        "pt": 'Capital, dividendo e especialista',
    },
    'esp.ferrovias.inc.nome': {
        "en": 'Railway Surveyor',
        "pt": 'Agrimensor Ferroviário',
    },
    'esp.ferrovias.inc.descricao': {
        "en": 'Walks every mile before the rails do. Mr. Whitcombe sent him along with the dividend: “A good line starts with a good map.”',
        "pt": 'Percorre cada milha antes dos trilhos. O Sr. Whitcombe o mandou junto com o dividendo: “Uma boa linha começa por um bom mapa.”',
    },
    'esp.ferrovias.rar.nome': {
        "en": 'Chief Railway Engineer',
        "pt": 'Engenheira-Chefe Ferroviária',
    },
    'esp.ferrovias.rar.descricao': {
        "en": 'Built three bridges the board called impossible. She asks only for steel on time.',
        "pt": 'Construiu três pontes que a diretoria julgava impossíveis. Só pede aço no prazo.',
    },
    'esp.mineracao.inc.nome': {
        "en": 'Vein Prospector',
        "pt": 'Prospectora de Veios',
    },
    'esp.mineracao.inc.descricao': {
        "en": 'Reads a hillside the way others read the Bulletin. Where she taps her hammer, the shareholders dig.',
        "pt": 'Lê uma encosta como quem lê o Boletim. Onde ela bate o martelo, os acionistas cavam.',
    },
    'esp.mineracao.rar.nome': {
        "en": 'Mining Geologist',
        "pt": 'Geólogo de Minas',
    },
    'esp.mineracao.rar.descricao': {
        "en": 'Forty years underground and nothing surprises him any more. The company paid him in shares; he pays it back in ore.',
        "pt": 'Quarenta anos debaixo da terra e nada mais o surpreende. A companhia o pagou em ações; ele devolve em minério.',
    },
    'esp.plantacoes.inc.nome': {
        "en": 'Travelling Agronomist',
        "pt": 'Agrônomo Itinerante',
    },
    'esp.plantacoes.inc.descricao': {
        "en": 'Carries seeds, soil samples and opinions in the same satchel. Only the seeds come with a guarantee.',
        "pt": 'Leva sementes, amostras de solo e opiniões na mesma bolsa. Só as sementes têm garantia.',
    },
    'esp.plantacoes.rar.nome': {
        "en": 'Master Grower',
        "pt": 'Mestra Cultivadora',
    },
    'esp.plantacoes.rar.descricao': {
        "en": 'Knows every field by the colour of its leaves. Investors call it luck; she calls it Tuesday.',
        "pt": 'Conhece cada lavoura pela cor das folhas. Os investidores chamam de sorte; ela chama de rotina.',
    },
}

# v1.1: Boatos da Era 1 (D10, D38). Ficam fora de TEXTOS para não mudar os GUIDs dos textos soltos.
TEXTOS_BOATOS = {
    'boato.ferrovias.manchete': {
        "en": 'Dockside talk: rails are the next gold rush',
        "pt": 'Conversa no cais: os trilhos são a próxima corrida do ouro',
    },
    'boato.ferrovias.texto': {
        "en": 'Sailors fresh off the packet boat swear the railway companies will make the fortune of whoever buys in first. Whether it is true, nobody knows; the tavern keeper has already ordered a locomotive whistle.',
        "pt": 'Marinheiros recém-chegados juram que as companhias de ferrovia vão fazer a fortuna de quem entrar primeiro. Se é verdade, ninguém sabe; o taberneiro já encomendou um apito de locomotiva.',
    },
    'boato.mineracao.manchete': {
        "en": 'Rumour at the harbour: ore will be worth its weight in gold',
        "pt": 'Boato no porto: o minério vai valer ouro',
    },
    'boato.mineracao.texto': {
        "en": 'A passing captain assured everyone that mine owners will soon be swimming in money. The dockers laughed, but nobody has forgotten it.',
        "pt": 'Um capitão de passagem garantiu que os donos de minas logo estarão nadando em dinheiro. Os estivadores riram, mas ninguém esqueceu.',
    },
    'boato.plantacoes.manchete': {
        "en": 'Sailors swear coffee will be worth gold',
        "pt": 'Marinheiros juram que o café vai valer ouro',
    },
    'boato.plantacoes.texto': {
        "en": 'In the dockside taverns they talk of nothing else: the New World plantations will enrich whoever gets there first. Whether it is true, nobody knows.',
        "pt": 'Nas tavernas do cais só se fala nisso: as plantações do Novo Mundo vão enriquecer quem chegar primeiro. Se é verdade, ninguém sabe.',
    },
}

# v1.2: oferta disputada (D39). Fora de TEXTOS, com GUID fixo (gera_mod.py), para não mudar os GUIDs dos textos soltos.
# {VALOR}: ajuste em moedas, preenchido por tamanho de oferta.
TEXTOS_DISPUTA = {
    'disputa.pregao.ferrovias': {
        "en": 'The Trading Floor board shows rival houses pouring money into railways this cycle. Offers there will pay a little less; offers elsewhere, a little more.',
        "pt": 'O quadro do Pregão mostra as casas rivais despejando dinheiro nas ferrovias neste ciclo. Ofertas ali vão pagar um pouco menos; nos outros setores, um pouco mais.',
    },
    'disputa.pregao.mineracao': {
        "en": 'The Trading Floor board shows rival houses pouring money into mining this cycle. Offers there will pay a little less; offers elsewhere, a little more.',
        "pt": 'O quadro do Pregão mostra as casas rivais despejando dinheiro na mineração neste ciclo. Ofertas ali vão pagar um pouco menos; nos outros setores, um pouco mais.',
    },
    'disputa.pregao.plantacoes': {
        "en": 'The Trading Floor board shows rival houses pouring money into plantations this cycle. Offers there will pay a little less; offers elsewhere, a little more.',
        "pt": 'O quadro do Pregão mostra as casas rivais despejando dinheiro nas plantações neste ciclo. Ofertas ali vão pagar um pouco menos; nos outros setores, um pouco mais.',
    },
    'disputa.telegrama.ferrovias': {
        "en": 'Telegram: rival houses have bought into railways as well. Mr. Whitcombe expects a thinner dividend on your offer.',
        "pt": 'Telegrama: as casas rivais também entraram nas ferrovias. O Sr. Whitcombe espera um dividendo mais magro na sua oferta.',
    },
    'disputa.telegrama.mineracao': {
        "en": 'Telegram: rival houses have bought into mining as well. Mr. Whitcombe expects a thinner dividend on your offer.',
        "pt": 'Telegrama: as casas rivais também entraram na mineração. O Sr. Whitcombe espera um dividendo mais magro na sua oferta.',
    },
    'disputa.telegrama.plantacoes': {
        "en": 'Telegram: rival houses have bought into plantations as well. Mr. Whitcombe expects a thinner dividend on your offer.',
        "pt": 'Telegrama: as casas rivais também entraram nas plantações. O Sr. Whitcombe espera um dividendo mais magro na sua oferta.',
    },
    'disputa.fechou.disputada': {
        "en": 'Contested offer: rival houses crowded into the same sector, and your dividend came in {VALOR} coins short.',
        "pt": 'Oferta disputada: as casas rivais se amontoaram no mesmo setor, e o seu dividendo veio {VALOR} moedas menor.',
    },
    'disputa.fechou.livre': {
        "en": 'Uncontested offer: no rival bid against you, and Mr. Whitcombe secured {VALOR} extra coins.',
        "pt": 'Oferta sem disputa: nenhum rival concorreu com você, e o Sr. Whitcombe garantiu {VALOR} moedas a mais.',
    },
    'disputa.artigo.ferrovias.manchete': {
        "en": 'Magnates come to blows over the railways',
        "pt": 'Magnatas brigam pelas ferrovias',
    },
    'disputa.artigo.ferrovias.texto': {
        "en": 'Rival trading houses are bidding against one another for every new line. Brokers warn that so many hands in one pot leave thin pickings for latecomers.',
        "pt": 'Casas de comércio rivais disputam cada linha nova. Os corretores avisam que tantas mãos na mesma panela deixam pouco para quem chega depois.',
    },
    'disputa.artigo.mineracao.manchete': {
        "en": 'Rival capital rushes the mines',
        "pt": 'Corrida de capital rival às minas',
    },
    'disputa.artigo.mineracao.texto': {
        "en": 'Rival houses are buying up every claim and colliery on the market. The Brokerage Office reports that mining dividends will be shared among many hands.',
        "pt": 'As casas rivais compram toda concessão e carvoaria à venda. O Escritório de Corretagem avisa que os dividendos da mineração serão divididos entre muitas mãos.',
    },
    'disputa.artigo.plantacoes.manchete': {
        "en": 'Planters besieged by rival capital',
        "pt": 'Capital rival cerca as plantações',
    },
    'disputa.artigo.plantacoes.texto': {
        "en": 'Coffee, rubber and cocoa estates are changing hands at a feverish pace as rival houses pile in. Mr. Whitcombe advises looking elsewhere for a quieter return.',
        "pt": 'Fazendas de café, borracha e cacau trocam de dono num ritmo febril com a chegada das casas rivais. O Sr. Whitcombe aconselha procurar um retorno mais tranquilo em outro lugar.',
    },
    'disputa.tip.setor': {
        "en": 'Contested sector',
        "pt": 'Setor disputado',
    },
    'disputa.tip.rival': {
        "en": 'Rival in the contest',
        "pt": 'Rival na disputa',
    },
}

# v1.2: ajuda para quem acabou de abrir a Bolsa (dúvidas de jogador no mod.io, 18/12/2026). GUID fixo, no bloco 3300.
TEXTOS_AJUDA = {
    'ajuda.boas_vindas': {
        "en": 'Your Brokerage Office is open. Select it and click Open Offers to stake coins on a sector. The listed goods are optional: carts bring them from the island\'s warehouses and raise your return. About 30 minutes later, collect your return at the building. Bulletin notices like this one stay in your notification list, and hovering the exchange in the construction menu shows the market phase and the forecast.',
        "pt": 'Seu Escritório de Corretagem está aberto. Selecione o prédio e clique em Abrir ofertas para aplicar moedas num setor. As mercadorias pedidas são opcionais: carroças as trazem dos armazéns da ilha e aumentam o retorno. Uns 30 minutos depois, retire o retorno no prédio. Avisos do Boletim como este ficam na sua lista de notificações, e passar o mouse sobre a Bolsa no menu de construção mostra a fase do mercado e a previsão.',
    },
}
