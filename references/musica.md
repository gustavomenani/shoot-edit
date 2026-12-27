# Montar pelo que se ouve

Repertório para consultar, não roteiro. Use o que ajudar a ideia da edit e ignore o resto.

## Combine a música com o material

Veja a sequência sem trilha para entender onde ela ganha velocidade, cria expectativa e resolve a ação. Faça um teste com uma entrada, uma jogada rápida e uma reação em câmera lenta. Compare as opções em volume percebido semelhante. Observe se a letra combina com a cena, se a percussão deixa os hits distintos e se as pausas dão tempo para entender o resultado. Prefira uma passagem em que os movimentos já funcionem com poucos ajustes.

Confira também a repetição da voz. Se uma frase repetida parecer um travamento, compare a faixa original com a edição no mesmo ponto. Quando a escolha do trecho estiver livre, teste outra frase musical antes de cortar palavras. Preserve a repetição se ela reforçar uma sequência de ações ou fizer parte do trecho pedido.

Depois da correção de cor, use a música para dosar a estilização. Uma mudança de seção pode justificar uma transição gradual de temperatura, contraste ou intensidade da vinheta. Reserve respostas curtas de luz para impactos selecionados. Mantenha a exposição estável ao longo do plano para evitar cintilação.

## Desenhe o arco da faixa

Ouça a faixa antes de escolher os melhores segundos. Marque entradas de voz, frases instrumentais, quebras, viradas, retomadas, clímax e saída. Compare a energia de cada parte com a anterior. Uma mudança de timbre ou a retirada da bateria pode ser mais importante que um pico de volume.

Escolha o trecho que comporta as melhores cenas e o encerramento. Respeite a música e a duração pedidas. Se for necessário remontar a faixa, procure frases com andamento, posição no compasso, harmonia e ambiência compatíveis. Ouça a emenda isolada e em contexto. Evite cortar sílabas, duplicar a batida ou perder a cauda do som. Refaça as marcações sobre a trilha já montada.

### Da intro à primeira batida forte

1. Localize o ataque que dá sensação de chegada, como a volta do grave, a entrada da bateria ou o começo do refrão. Se a faixa já começa forte, procure uma preparação anterior no arquivo ou use os primeiros pulsos com imagem mais contida até o próximo acento claro.
2. Posicione o quadro decisivo da primeira jogada nesse ataque. Volte até um começo natural da frase e escolha uma imagem que conduza à ação. Se o trecho exigir cenas de enchimento, encurte a intro ou escolha outra virada.
3. Deixe a música crescer com espaço para ouvir a voz e a preparação da cena. Se usar uma aceleração, faça o pico acompanhar a subida e estabilize a imagem no impacto. Preserve o ataque inteiro da batida e do hit. Evite picos artificiais de volume, flashes antecipados ou transições que escondam a primeira kill.

Em uma faixa sem drop marcado, use a mudança mais expressiva da frase. Sem música, faça a entrada suave conduzir ao primeiro gesto, som ou momento de humor.

### Quando a música precisa mudar

Comece com uma passagem contínua. Se precisar de uma virada, compare duas versões com pelo menos uma frase antes e outra depois. Escolha a que mantém o pulso, a intenção da voz e o sentido da imagem.

- Para uma emenda discreta, alinhe o início das frases, compare o grave em mono, o timbre e o volume percebido. Preserve um único ataque de bateria no encontro. Se duas vozes brigarem, mova o corte para uma respiração ou parte instrumental.
- Para uma mudança intencional, deixe a primeira frase resolver, preserve a cauda e faça a nova cena entrar junto da retomada. Uma sobreposição longa pode duplicar o ritmo. Teste primeiro um corte simples e só então uma fusão curta.
- Se o novo trecho ainda parecer uma troca aleatória, mantenha a faixa contínua ou escolha outra passagem compatível. Não disfarce uma emenda ruim com ruído, impacto ou flash.

## Encontre os acentos

Separe antes a bateria, a voz e o baixo, e depois o bumbo e a caixa, na ordem descrita em [Música e som](ferramentas.md#música-e-som). Os passos abaixo ficam mais precisos sobre essas partes.

1. Localize a pulsação e o primeiro tempo de cada compasso. Confira no início, meio, fim e depois de cada mudança. Se a marcação parecer corrida ou arrastada, teste metade e dobro do andamento. Se ela escapar aos poucos, ajuste por seção ou siga os tempos detectados individualmente.
2. Escute separadamente grave, percussão, voz e melodia quando se sobrepuserem. Compare o início audível do som com o pico da onda. Em graves longos, o pico pode chegar tarde. Em música sincopada, preserve os acentos fora do pulso.
3. Para cada destaque, escolha um ponto de encontro entre imagem e som. Registre apenas o necessário para conferir depois. Exemplo de marcação fictícia abaixo.

| Tempo na edit | Pista musical | Acontecimento visual | Escolha de montagem |
|---|---|---|---|
| 00:11,82 | Voz termina | Personagem entra em quadro | Segurar o plano e deixar o ambiente aparecer |
| 00:12,10 | Grave volta | Primeiro impacto | Chegar em velocidade natural e manter o som da ação |
| 00:12,43 | Resposta da caixa | Segundo impacto | Manter os dois no mesmo movimento |
| 00:13,04 | Nota sustentada | Reação | Abrir o enquadramento e deixar a reação terminar |

Use o tempo da montagem para posicionar cada evento. Em saída com FPS constante, calcule o quadro por `round(tempo_em_segundos × FPS)` e a amostra por `round(tempo_em_segundos × taxa_de_amostragem)`, ambos a partir da mesma origem. Evite somar durações arredondadas. Guarde a relação com o tempo do clipe original após cada mudança de velocidade.

## Escolha a linguagem de cada seção

- **Funk, trap ou phonk.** Experimente colocar a ação no grave e deixar a caixa responder com um corte, um gesto ou um detalhe de luz. Se o chimbal for muito rápido, agrupe as notas.
- **Faixa melódica ou cinematográfica.** Experimente seguir a duração das notas, a direção do olhar, o movimento de câmera e as mudanças de harmonia. Cor e velocidade podem evoluir ao longo de uma frase inteira.
- **Letra, humor ou meme.** Preserve o contexto, a palavra decisiva e o tempo de reação. Teste antecipar o áudio da próxima cena ou prolongar a reação sobre o corte. Abra espaço na trilha para a fala.
- **Sequência rápida de gameplay.** Diferencie o primeiro quadro da ação, o impacto e a confirmação na interface. Se três ações naturais não couberem em três tempos iguais, procure subdivisões, contratempos ou outra frase. Deixe uma sequência contínua atravessar várias batidas quando isso melhorar a leitura.

São possibilidades. Varie o que acompanha a música. Uma pausa, uma legenda, a velocidade de um movimento ou a entrada de uma textura podem marcar o ritmo sem trocar de plano. Evite fazer todos os elementos pulsarem juntos por padrão.

## Monte de dentro para fora

1. Marque o quadro decisivo de cada jogada no original. Defina o acento musical pelo início perceptível do som. Posicione esse quadro no acento e abra espaço dos dois lados para entender a preparação e o resultado.
2. Use os acentos secundários para escolher a saída de um plano e a entrada do próximo. Teste o corte seco mantendo a direção da câmera e o ponto de atenção. Elimine até frações de segundo de uma ação alheia nas bordas. Se sobrar espaço, deixe a reação respirar ou escolha outro trecho musical.
3. Posicione o ataque do som da ação e o ápice do efeito visual com o quadro decisivo. Preserve os atrasos naturais, como uma confirmação posterior do jogo. Um som de aproximação pode começar antes e terminar no acento. Faça luz, zoom ou deslocamento assentarem antes da próxima ação. Dê mais peso às viradas e menos aos acentos de passagem.
4. Em sequências rápidas, preserve a distância natural entre eventos sempre que possível. Tente outro contratempo, outra frase ou um corte durante uma pausa real se a próxima ação não couber. Confira cada som isolado e depois junto da faixa. Evite sobrepor dois ataques para a mesma ação.

## Velocidade e ajuste fino

Se uma ação parecer atrasada, compare duas prévias curtas deslocando a imagem um ou dois quadros em relação à trilha e levando junto o som da ação. Confira em velocidade normal. Se houver conflito, preserve a naturalidade do gesto e procure outro acento.

Use a velocidade original como referência. Para encurtar, retire o tempo morto primeiro. Quando uma rampa ajudar, concentre-a em movimento legível, com entrada e saída suaves e tempo para estabilizar antes da ação. Evite somar aceleração, giro brusco da gravação e zoom. Confira cada rampa desde o plano anterior até o próximo em velocidade normal, inclusive quando os tempos forem gerados automaticamente.

Ao programar a montagem, confira a variação do tempo de origem a cada quadro de saída. Divida o avanço em segundos na fonte pelo intervalo em segundos na saída. Assim, dois quadros de uma fonte de 120 FPS por quadro de saída a 60 FPS equivalem a 1×. Use os tempos reais da gravação quando a cadência variar. Investigue picos, repetições, inversões e saltos dentro do plano. Compare o movimento com o original mesmo quando a curva estiver correta.

Mantenha música, som original, fala e efeitos em camadas durante a edição. Reposicione sons pontuais após cada ajuste. Um impacto pode desaparecer sob o grave mesmo quando o medidor indica áudio alto.
