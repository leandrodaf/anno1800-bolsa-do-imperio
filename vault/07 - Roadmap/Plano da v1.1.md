---
tipo: plano
status: publicada
tags: [roadmap, v1.1]
---

# Plano da v1.1: Boatos da Era 1

Escrito em 18/12/2026, depois da publicação da [[Plano da v1.0|v1.0]]. O Leandro pediu "Verificar efeito + Boatos": conferir no jogo o efeito leve (D11), que a v1.0 deixou sem verificar, e trazer os [[Era 1 - Boatos|Boatos da Era 1]] (D10), que tinham ficado para a v1.1.

## O que entra
| Pacote | O quê |
|---|---|
| A. Efeito leve verificado | Euforia e Pânico conferidos no jogo, no tooltip do prédio e da casa |
| B. Boatos da Era 1 (D10, D38) | Antes da Bolsa, um boato do cais no jornal aponta um setor; a primeira Euforia segue o último boato com 55% |
| C. Versão 1.1.0 | Validador sem erros, notas da versão, tag `v1.1.0` (o Action publica, D37). **Publicada em 18/12/2026:** release v1.1.0 e arquivo 8628221 no mod.io |

## Efeito leve (D11): verificado em 18/12/2026
Partida nova no modo criativo ("Sonda Bolsa 8"), versão rápida. No modo criativo os prédios produzem sem mão de obra, o que resolveu o "Sem produção" da ilha de teste da v1.0.
- **Euforia:** antes da Bolsa, a Cabana de lenhador (alvo de teste) mostrava só a produtividade base. Na Euforia, o tooltip trouxe a linha **"Encomendas do Velho Mundo +5%"** (o nome do bônus de Plantações). Quando a fase acabou, a linha sumiu. O `ActionBuff` com prazo liga e desliga como planejado.
- **Pânico:** com uma casa de camponês como alvo de teste, a aba Felicidade mostrou o efeito **"Nervos abalados"**: Felicidade **−5**, com o tempo restante (01:31 na versão rápida). O total da casa trouxe a linha "Efeitos −5".
- Nada a corrigir: os alvos da versão normal (indústria pesada, minas, fazendas do Novo Mundo, casas dos Investidores) foram conferidos no assets.xml.

## Boatos da Era 1 (D38)
**Para o jogador:** antes de existir a Bolsa, de vez em quando o jornal traz um boato do cais: "Marinheiros juram que o café vai valer ouro". Não há aviso, efeito nem oferta, e quem ignora a Bolsa joga igual. Quando a Bolsa abre, a primeira Euforia é a do setor do último boato com 55% de chance; no erro, é um dos outros dois. Quem leu o jornal descobre se o boato estava certo.

**Por que assim:** sem Bolsa não há efeito (D11), então um boato sobre o "clima" do mercado não teria como ser conferido. Apontar o setor da primeira Euforia mantém os 55% da D10 e dá ao boato uma prova no jogo.

**Como é montado** (`boatos()` em `gera_mod.py`):
- Numa partida em que o ciclo não começou (contador de início em 0, inclusive num save da 1.0 sem Bolsa), um gatilho liga a marca "Era 1 ativa" e a marca "nenhum boato ainda", e registra o gatilho do primeiro boato, que depois registra o relógio.
- O primeiro boato sai 20 minutos depois do começo; os seguintes, a cada 100 minutos. O jornal da Era 1 sai a cada 30 a 90 minutos, então nunca sai mais de um boato por edição. O setor é sorteado com chances iguais. Só o último vale: publicar trava os outros.
- O último boato **sorteado** é o que vale, mesmo que o jornal só o publique depois de a Bolsa abrir (o jornal é notícia atrasada).
- O artigo sai na edição normal seguinte, pelo rastreador de marca do jogo (o mesmo dos artigos de fase). A imagem é a da Euforia do setor.
- Ao abrir a Bolsa, o início do ciclo desliga a Era 1 e liga o pedido do primeiro setor. Um gatilho por boato responde com 55% no setor do boato; sem boato, o sorteio é igual entre os três.
- Exatamente uma marca entre "nenhum boato ainda" e os três boatos fica ligada até a Bolsa abrir: é isso que garante resposta ao pedido.
- Saves da 1.0 em que o ciclo já começou não mudam: o gatilho da Era 1 nunca liga neles.
- Os textos têm GUID fixo, fora dos textos soltos, para não mudar os GUIDs da 1.0. Nenhum asset da 1.0 mudou de GUID nem de nome.

GUIDs novos: textos 1009–1014, marcas e artigos 1170–1175, marcas 1195–1198, gatilhos 1359–1366; só na versão rápida, textos de teste 1015–1017 (mapa no topo de `gera_mod.py`).

**Versão rápida:** o primeiro boato sai em 30 segundos e os seguintes a cada 5 minutos (o jornal de teste sai a cada 2 a 2,5 minutos). Um aviso "Versão de teste: boato da Era 1 publicado (setor)" mostra cada sorteio.

## Teste no jogo (18/12/2026, versão rápida)
- [x] Efeito da Euforia: +5% no tooltip, some no fim da fase ("Sonda Bolsa 8", modo criativo)
- [x] Efeito do Pânico: −5 de felicidade na casa ("Sonda Bolsa 8")
- [x] Início do ciclo pelo pedido do primeiro setor: Calmaria, depois a previsão de setor da Era 2 ("Sonda Bolsa 9", modo criativo)
- [x] Boato no jornal, sem Bolsa: "Conversa no cais: os trilhos são a próxima corrida do ouro" na edição 1, com a imagem do setor ("Sonda Bolsa 10" e "11", Sandbox)
- [x] Um boato por edição com o ritmo novo: edição 1 com o de ferrovias, edição 2 com o de plantações ("Sonda Bolsa 11")
- [x] Primeira Euforia depois do boato: Euforia das Ferrovias. O último boato sorteado era o de plantações, então foi o caminho do erro (45%)
- [x] Nenhum boato depois de a Bolsa abrir
- [ ] Save da 1.0 com o ciclo andando: nada muda (pelo desenho, o gatilho da Era 1 não liga com o contador de início em 1)

**Achados no caminho:**
- **O modo criativo não tem jornal:** nem a edição normal nem a especial do Pânico aparecem. Os boatos só podem ser vistos numa partida Sandbox.
- **O jornal só existe com moradores:** o jogo o destrava com o primeiro camponês (`NewspaperUnlock`, 140540).
- **Dois boatos na mesma edição** apareceram com o primeiro ritmo (um sorteio a cada 45 s no teste, 30 min na versão normal, contra um jornal a cada 30 a 90 min). O ritmo passou para 20 min e depois a cada 100 min.
