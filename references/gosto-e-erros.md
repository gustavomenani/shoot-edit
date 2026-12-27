# Gosto do usuário e erros que já aconteceram

Use para não repetir falhas e para entender o gosto. Não é receita: dentro disso, invente. O pedido atual sempre vence.

## O que ele já disse

- Sincronia com a música é o principal. A pessoa tem que sentir prazer em ver o clipe bater com o som.
- Gostou de coisas bem diferentes: a energia de "DOS FAIXA v1" ("o melhor até agora") e a calma de "I DONT OWE YOU ANYTHING v5" ("top demais"). O clima vem da música, não de um padrão fixo.
- Efeito suave e bonito agrada. A onda de luz desenhada por cima da kill ficou "meio paia"; glitch forte, estrobo e tremida aleatória também não agradaram.
- Tela limpa: sem "5K", barrinhas ou título que ele não pediu. Os avisos do próprio jogo ficam.
- Não gosta de ficar sem fazer nada na tela, nem de aceleração para esconder isso. Corte.
- Na edit de CS2 pediu para borrar o contador de FPS e disse que não precisa borrar chat nem logs.
- Durante o desenvolvimento, o vídeo é sempre renderizado em 1080p. Nos últimos pedidos quis a entrega final em 4K com bitrate alto para o YouTube.
- Em ajuste pontual, mude só o que ele pediu.

## Erros que já aconteceram

| Erro | Como evitar |
|---|---|
| Kills e até um round inteiro ficaram de fora | Conte as linhas vermelhas do killfeed em cada clipe e compare com o nome do arquivo (5k, 6k, 7k). Queda de munição não enxerga molotov, Zeus nem faca. |
| Round errado ou repetido | Clipes vêm sem corte e às vezes gravados duas vezes. Use só rounds com 5 ou mais kills, salvo outro pedido. |
| Kill sincronizada no killfeed | O killfeed chega entre 0,1 e 0,45 s depois. A batida vai no quadro do tiro. Só corte depois de a kill aparecer na lista. |
| Kill em batida fraca | Meça a força de cada ataque da música. Estar na grade não basta: há música tocada ao vivo e funk com pancada fora da grade. |
| Desvio crescente entre imagem e som | Clipe com FPS variável. Use o tempo real de cada quadro, nunca número do quadro dividido por 60. |
| Boneco derretido na câmera lenta | Confira os quadros do RIFE um a um nos giros. Troque pelo quadro real ou corte. |
| Câmera lenta engasgando | Em 0,4x a escolha do quadro repetia imagens. Prefira frações que caiam nos quadros criados ou use `--vezes 8`. |
| Som de arma errada | Veja a arma na lista de kills. Todo tiro visível tem seu som, inclusive o segundo da Deagle. Sem headshot em toda kill. |
| Cor estourada, depois cor pálida | Compare sempre com o clipe cru, lado a lado. Mantenha preto fundo, a cor do céu e os claros sem estourar. Confira também a matriz de cor da exportação, no [guia de ferramentas](ferramentas.md#entrega). |
| Troca de céu comeu textos do jogo | Amplie a interface em cada plano e compare com o original. Recorte duro, sem névoa na borda. |
| Estalo criado pelo AAC | Exporte com `-b:a 384k -aac_tns 0 -aac_pns 0` e compare o áudio final com a mixagem. |
| Discord, console ou placar na tela | Olhe o começo e o fim de cada plano, não só o meio. |
| PC travado no render | Prioridade baixa e poucos processos. Com jogo aberto, adie o que usa a placa, sem pedir para ele fechar. |
| Projeto e ferramentas perdidos | Pasta temporária some. Guarde ferramentas em `~/tools` e os scripts do projeto em lugar fixo. |

## Técnica pronta para reaproveitar

[`exemplos/calma-v8`](../exemplos/calma-v8) guarda os scripts da última edit, explicados no [LEIA](../exemplos/calma-v8/LEIA.md): contagem de kills pelo killfeed, medição da batida, tiro pela munição, curva de velocidade, RIFE com textos protegidos, cor, som e render 4K em partes. São cópias com caminhos daquele projeto. Aproveite a técnica e adapte; não copie o estilo.
