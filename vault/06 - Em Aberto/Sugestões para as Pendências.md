---
tipo: propostas
status: vivo
data: 2026-12-17
tags: [propostas, pendências, catálogo, visual, rivais, testes]
---

# 🧭 Sugestões para as Pendências

← [[00 - Home]] · [[Registro de Decisões]] · [[Propostas para as Lacunas]]

O que ainda está aberto depois das decisões D7 a D20, com uma sugestão fundamentada para cada ponto. Evidência em [[Achados nos Arquivos do Jogo]] e [[Mods Open Source de Referência]].

> ✅ **Situação em 17/12/2026:** todas as sugestões desta nota viraram decisão (D21 a D26). Tudo vem de leitura do jogo e de mods; nada foi testado em jogo.

| # | Pendência | Sugestão em uma linha | Situação |
|---|---|---|---|
| P12 | Rivais de IA com dinheiro de verdade? | Não. Trocar por "oferta disputada", que pesa no jogador | ✅ D21 |
| P15 | Visual das Fases 1 e 2 | Protótipo com o Tribunal da campanha; v1 com montagem de peças do jogo | ✅ D22 |
| P16 | Modelo da Bourse: incluir ou exigir | Incluir só os modelos 3D, com crédito; nenhum código da Bourse | ✅ D23 |
| P17 | Quantos setores na v1 | Três, todos do jogo base: Ferrovias, Mineração, Plantações | ✅ D24 |
| P18 | Nomes que faltam no catálogo e espaços com DLC | Grade completa de 15 nomes; o do DLC vira variante | ✅ D25 |
| P19 | Testes em jogo | Mods de sonda descartáveis | ✅ D26 |

---

## P12. Rivais de IA com dinheiro de verdade
**Adotada (D21): não seguir por esse caminho.** A competição que o jogador sente deve vir de algo que mexe nas ofertas dele, não no caixa da IA.

### O que a pesquisa mostrou
- **A IA não depende de dinheiro como o jogador.** O Serp, que é quem mais mexe na IA do jogo, escreve no código que "a IA não liga para dinheiro" e, num texto de mod, que ela "trapaceia de qualquer jeito e não pode falir".
- **A IA tem orçamentos com teto.** O dinheiro dela é repartido entre construção (até 750.000), militar, comércio (até 100.000) e ações (até 200.000). Quando um orçamento enche, o excedente vai para os outros. Dinheiro extra teria efeito no máximo até esses tetos.
- **Não existe exemplo** de crédito ou débito de moedas com a IA como dona do gatilho, nem no jogo base nem nos 27 mods lidos.
- **O ritmo de compra de ações é fixo** no perfil de cada rival (uma decisão a cada 25–60 minutos). Mais caixa não acelera isso.

Conclusão: o custo é alto (gatilhos do lado da IA, marcadores por rival, quatro testes) e o efeito provável é pequeno ou invisível.

### O que pôr no lugar: oferta disputada
Promover a camada 3 de [[Rivais na Bolsa]] a segunda camada, para depois da v1.

- A cada ciclo, um sorteio marca **um setor como disputado**. A chance cresce com o número e o nível dos rivais na partida.
- Oferta que fecha num setor disputado paga um pouco menos; num setor livre, um pouco mais. Exemplo ⚠️: −20% e +10% sobre o ganho, calibrados para a média não mudar.
- **A informação vale dinheiro:** na Era 2 o jogador só descobre depois, pelo jornal. Na Era 3 o telégrafo avisa durante a oferta. Na Era 4 o pregão mostra antes de abrir.
- O jornal explica com os personagens: *"O'Mara e Gasparov disputam as ferrovias."*
- Roda tudo do lado do jogador, com peças já comprovadas (marcas, sorteio, crédito e débito).

Custo: dobra os gatilhos de bônus (uma coluna "disputado"). Com três setores, de 108 para 216, gerados por script.

**Extra barato, opcional:** reputação. O jogo aceita mudar a reputação com um rival específico. Ganhar num setor disputado pode custar um pouco de reputação com o rival que perdeu.

Com a decisão D21, os testes T9 a T11 saíram da fila.

---

## P15. Visual das Fases 1 e 2 da Bolsa
**Adotada (D22):** no protótipo, usar o **Tribunal da campanha**, que já tem modelos por etapa. Na v1, montar as Fases 1 e 2 com peças do jogo base, sem arte 3D nova.

### A restrição que decide tudo
Um monumento evolui **no mesmo terreno**. As três fases ocupam a mesma área, e essa área é a do modelo final, a Bourse. Ainda não sabemos o tamanho dela (pergunta para o autor, ver P16).

### Candidatos do jogo base (medidos nos arquivos do jogo)
| Prédio | Área | Observação |
|---|---|---|
| **Tribunal da campanha** | 11 × 9 (etapa final) | **Quatro modelos por etapa** (`courthouse_01` a `_04`). O jogo já o usa como monumento em fases |
| Banco | 12 × 10 | Bonito e temático, mas o jogador confundiria com o Banco de verdade |
| Universidade | 9 × 6 | Institucional, sem etapas |
| Capitania do porto | 4 × 4 | Cara de escritório; pequeno demais sozinho |
| Prefeitura / Casa de guilda | 4 × 4 | Idem |

Fora do jogo base (exigiriam DLC, então não servem de padrão): Correio (6 × 4, Empire of the Skies), Estação de rádio (5 × 5, Land of Lions).

### Caminho sugerido
1. **Protótipo (v0.1 e v0.2):** as três fases usam as etapas 2, 3 e 4 do Tribunal. É do jogo base, tem cara institucional e resolve o problema do "mesmo terreno" sem trabalho de arte. Serve para provar a mecânica (teste T2).
2. **v1:** a Fase 3 passa a ser a Bourse (D18). As Fases 1 e 2 viram **montagens**: um arquivo de cena que junta modelos que já existem.
   - *Escritório de Corretagem:* a Capitania do porto como corpo, com placa, bancos e lampiões, num pátio do tamanho da Bourse.
   - *Sala do Telégrafo:* o mesmo conjunto com uma torre e postes de telégrafo.
   - Montagem é edição de arquivo de cena, não modelagem. É prática comum entre os modders do jogo.
3. **Se a área da Bourse for pequena** (perto de 4 × 4 ou 6 × 4), dispensa a montagem: Capitania do porto na Fase 1 e uma variação dela na Fase 2.

**O que evitar:** usar o Banco como visual. Dois prédios iguais com funções diferentes confundem.

**Bônus encontrado:** cada evento de monumento pode trocar a aparência do prédio enquanto dura (`MonumentVariations`). A Bolsa pode ganhar bandeiras ou faixas durante uma oferta ⚠️ a testar.

---

## P16. Modelo da Bourse: incluir ou exigir
**Adotada (D23):** incluir **só os modelos 3D** da Bourse dentro do nosso mod, com crédito ao autor.

> ✅ **Escopo confirmado pelo Leandro (2026-12-17):** não usamos nenhum código da Bourse, só os modelos 3D.

### O que entra e o que não entra
| Entra (modelo 3D) | Não entra (código da Bourse) |
|---|---|
| Malha do prédio (`.rdm`) | A definição do prédio dele (custo, requisitos, menu de construção) |
| Texturas (`.dds`) | O efeito "Financialization" e os números dele |
| Arquivos que descrevem o modelo (`.cfg`, `.ifo`) e, se houver, adereços e animações | Textos, ícones e identificadores (GUIDs) dele |

O nosso prédio tem definição, efeitos, textos e ícone próprios; só aponta para os arquivos do modelo, copiados para uma pasta nossa.

### As quatro formas que foram comparadas
| Opção | Como funciona | Para o jogador | Risco |
|---|---|---|---|
| **A. Só os modelos 3D (adotada)** | Copiamos os arquivos do modelo para uma pasta nossa e o nosso prédio aponta para eles | Instala um mod só | — |
| B. Mod embutido | A Bourse inteira vai dentro do nosso mod como submod, com a identificação original | Instala um mod só, mas ganha também o prédio da Bourse e o efeito dele | Leva o código dele junto |
| C. Dependência | O nosso mod exige a Bourse instalada | Precisa instalar dois mods | A Bourse está no Nexus; quem usa o mod.io pode não achar |
| D. Opcional | Com a Bourse instalada, usamos o modelo dela; sem ela, um visual reserva | Funciona dos dois jeitos | Dois visuais para manter |

### Convivência
Quem tiver os dois mods terá dois prédios parecidos com funções diferentes. Como não levamos nada do código dele, os dois convivem sem conflito. Para o jogador distinguir: ícone próprio no menu e, se o autor concordar, uma **variação de cor** (telhado ou bandeiras) ⚠️.

### Área do prédio
As três fases ocupam o mesmo terreno, que é o do modelo final (decisão D22). Não é preciso perguntar ao autor: a área está no arquivo `.ifo` do modelo e dá para medir quando tivermos os arquivos.

### Rascunho da mensagem para o autor (em inglês)
Curta, só para alinhar crédito e cor. Não trava nada.

> Hi jje1000, thanks again for letting us use the Bourse model in *Imperial Exchange (Bolsa do Império)*. To be clear about scope: we only use the 3D model (mesh, textures and the model's cfg files), copied into our own mod folder. We don't use any of Bourse's code: no building definition, no buffs, no texts. Two quick questions:
> 1. What exact credit wording and link would you like us to use?
> 2. Would a colour variant (roof or flags) be fine, so players who have both mods can tell the buildings apart?

A mensagem é só um rascunho: quem envia é você.

---

## P17. Quantos setores na v1
**Adotada (D24): três setores, todos do jogo base: Ferrovias, Mineração e Plantações.**

### Por que três
| Setores | Ofertas | Gatilhos de bônus e perda | Textos de oferta |
|---|---|---|---|
| 1 | 3 | 36 | 3 |
| **3** | **9** | **108** | **9** |
| 5 | 15 | 180 | 15 |

- Com um setor só não há escolha: "em qual setor entrar" é a decisão que a previsão alimenta.
- Três já dão escolha real e mantêm o painel curto.
- Cinco quase dobram o texto e os testes sem mudar a experiência.

### Por que esses três
| Setor | Já tem evento de alta | Já tem evento de queda | Depende de DLC? |
|---|---|---|---|
| **Ferrovias** | Febre dos Trilhos | O Estouro dos Trilhos | Não |
| **Mineração** | Corrida do Ouro | (criar) | Não, se o ouro for o do Novo Mundo |
| **Plantações** | Febre do Café | Seca no Novo Mundo | Não |
| Energia | Ouro Negro do Ártico | (criar) | Hoje sim (The Passage) |
| Navegação | (criar) | (criar) | Não |

Os três sugeridos já têm par de eventos em [[Eventos de Mercado]] e cobrem as duas regiões do jogo base. **Plantações** entra no lugar de **Comércio**, que hoje só tem um empreendimento e ele depende de outro mod (Horai).

Ordem de construção: v0.1 só com a oferta pequena de Ferrovias; v0.2 com Ferrovias completa; v0.3 com os três setores.

---

## Nomes do catálogo
**Adotada (D25).** A versão que vale está em [[Catálogo de Empreendimentos]].

Fictícios, com inspiração histórica, como o jogo faz. O nome em inglês é o texto base (D17).

| Setor | Pequeno (Era 2) | Médio (Era 3) | Grande (Era 4) |
|---|---|---|---|
| **Ferrovias** | Linha Férrea Costeira · *Coastal Branch Line* | Ferrovia Transcontinental · *Transcontinental Railway* | **Grande Tronco Imperial** · *Imperial Grand Trunk* |
| **Mineração** | **Carvoarias do Norte** · *Northern Collieries* | **Garimpo do Novo Mundo** · *New World Goldfields* | **Consolidada Mineira Imperial** · *Imperial Consolidated Mines* |
| **Plantações** | **Casa Exportadora de Café** · *Coffee Export House* | **Sindicato da Borracha** · *Rubber Syndicate* | **Truste das Plantações** · *Plantation Trust* |
| Navegação | Companhia de Navegação Costeira · *Coastal Packet Company* | **Linha de Vapores Transoceânica** · *Transoceanic Steam Line* | **Estaleiros Reunidos do Império** · *Imperial United Shipyards* |
| Energia | **Companhia de Gás de Iluminação** · *Gaslight Company* | **Companhia de Petróleo** · *Petroleum Company* | **Companhia de Luz Elétrica** · *Electric Light Company* |

Em negrito, os nomes novos. Inspirações: febre ferroviária britânica dos anos 1840 e o *Grand Trunk* canadense (1852); corridas do ouro e a consolidação das minas de diamante (1888); ciclos do café e da borracha na América Latina; linhas de vapores dos anos 1840; gás de iluminação, petróleo (1870) e luz elétrica (anos 1880).

### Mercadorias pedidas (opcionais) ⚠️
O jogo pede 3, 4 e 5 mercadorias conforme o tamanho (nas exposições modestas, entre 25 e 100 toneladas cada). Todas as sugeridas existem na era indicada e no jogo base.

| Setor | Pequeno (3) | Médio (4) | Grande (5) |
|---|---|---|---|
| Ferrovias | madeira, tijolos, vigas de aço | + carvão | + motores a vapor |
| Mineração | madeira, roupas de trabalho, tijolos | + dinamite | + motores a vapor |
| Plantações | madeira, velas, roupas de trabalho | + rum | + motores a vapor |

---

## Espaços que dependem de DLC
**Adotada (D25):** todo espaço da grade tem um empreendimento do jogo base. O que depende de DLC vira **variante**.

- A *Mina de Ouro de Enbesa* vira variante do *Garimpo do Novo Mundo*; o *Gasoduto do Ártico*, da *Companhia de Petróleo*; a *Companhia de Horai*, de um espaço de Navegação.
- Variante troca nome, texto e imagem; os números são os mesmos. Assim a grade nunca fica com buraco.
- Não entra na v1. Fica para um pacote de compatibilidade.

---

## Testes em jogo
**Adotada (D26):** **mods de sonda**, pequenos e descartáveis, cada um respondendo a vários testes de uma vez. Eram quatro; com a decisão D21 ficam três. Usam a faixa de GUIDs de teste pessoal.

> As três sondas rodaram em 17/12/2026. → [[Questões Técnicas em Aberto#Resultado da sonda A]] · [[Questões Técnicas em Aberto#Resultado das sondas B e C]]

| Sonda | O que é | Responde | Como saber se passou |
|---|---|---|---|
| **A. Monumento** | Cópia de um monumento em fases com uma categoria de evento nossa | T1, T2, T4, T13 | O evento aparece numa fase que não é a final, cobra moedas, paga moedas no fim, e um gatilho credita um valor quando a marca de fase está ligada |
| **B. Ciclo** | Temporizador, sorteio, marcas e contador de minutos, sem prédio | T3, T7 | Depois de salvar e carregar, a fase e o contador continuam de onde pararam; o contador passa de 100.000 ou trava |
| **C. Jornal e tooltip** | Uma edição especial forçada e um tooltip que lê marca e contador | T5, T6, T12 | A edição sai sem abrir a tela; o tooltip muda quando a marca muda |

- **Ordem:** A primeiro. É ela que confirma ou derruba a decisão D7, da qual quase tudo depende.
- **T8 (multiplayer)** sai da fila: a v1 é para um jogador (D16), e o multiplayer foi despriorizado em 2026-12-17.
- **Teste novo, T13:** os 18 eventos de monumento do jogo exigem mão de obra (5.000 a 10.000 trabalhadores). É preciso ver se um evento funciona com exigência zero ou bem baixa; senão a oferta pequena da Era 2 fica cara demais.

### Referência: os eventos do jogo base
| Tamanho | Preparação | Duração | Custo | Mão de obra | Mercadorias |
|---|---|---|---|---|---|
| Modesto | 20 min | 10 min | 25.000 | 5.000 | 3 |
| Grande | 30 min | 10 min | 50.000 | 7.500 | 4 |
| Suntuoso | 40 min | 10 min | 100.000 | 10.000 | 5 |

Duas observações para o nosso rascunho:
- **Prazo:** no jogo, eventos maiores demoram mais (30, 40 e 50 minutos no total). Vale copiar: aporte maior fica preso por mais tempo.
- **Aporte:** os nossos 50.000 / 200.000 / 1.000.000 ⚠️ são 2, 4 e 10 vezes o custo do jogo base. O grande merece uma segunda olhada na calibragem.

---

## Outros pontos soltos
- **Efeito leve das fases (D11):** definir qual efeito de artigo de jornal usar em cada fase. Sugestão: procura maior pelo bem do setor na Euforia; atratividade na Bolha; satisfação dos Investidores no Pânico. Tamanho em torno de 5% ⚠️.
- **Carteira automática:** uma categoria "Títulos do Tesouro" com retorno fixo e baixo (por exemplo +3% ⚠️), sem bônus nem perda. Entra na v0.3.
- **Era 5 (Análise):** segue como rascunho; não bloqueia nada antes da v1.

## Ligações
- [[Rivais na Bolsa]] · [[Catálogo de Empreendimentos]] · [[Bolsa do Império (Prédio Central)]] · [[Ofertas da Bolsa]] · [[Questões Técnicas em Aberto#Testes no jogo]]
