# Verificação antes da entrega

## Compare com o pedido

Confira a lista dos momentos que deveriam aparecer, inclusive os mais rápidos. Em revisões, compare com a versão aprovada. Veja se os clipes novos entraram uma vez, se a ordem e as exclusões fazem sentido e se a mudança deslocou alguma sincronização antiga. Confira o início e o final mesmo quando a alteração for no meio.

## Assista e escute

Faça uma passagem completa pelo arquivo exportado, com imagem e áudio juntos em velocidade normal. Avalie se dá para entender a ação, se o estilo acompanha a música e se algum efeito distrai ou se repete demais. Em seguida, examine os pontos críticos.

- **Intro e primeira virada.** Reproduza do primeiro quadro até depois da primeira jogada. Confira se a abertura começa suave, ganha energia sem enrolar e deixa a ação, o hit e o efeito visual chegarem juntos na batida. Verifique se o fade ou a transição abafou o ataque. Se a entrada parecer adiantada ou atrasada, ajuste e reveja desde o início.
- **Cortes e velocidade.** Reveja a entrada, a saída e alguns quadros dos dois lados. Procure quadros de outra cena, saltos, repetições involuntárias, borrões, distorções na câmera lenta e trechos rápidos demais.
- **Som e ritmo.** Ouça cada ação importante junto da música, especialmente sequências curtas. Confirme se o som está presente, audível e no momento certo. Se houver dúvida, ouça a camada isolada e compare com a mixagem exportada. Confira falas e emendas em fones e, quando útil, em mono.
- **Imagem.** Confira a legibilidade no tamanho de destino e inspecione em escala real os recortes, contornos, legendas, HUD, sombras e regiões com movimento. Verifique se a compressão apagou detalhes.
- **Cor e vinheta.** Compare uma cena clara, uma escura e uma com ação perto da borda, antes e depois do tratamento. Confira detalhes em sombras e áreas claras, cores da interface e transições entre clipes. Reduza a vinheta se ela disputar atenção com a ação. Reveja com som para conferir se o clima visual e as mudanças de intensidade combinam com a frase musical.
- **Sincronia.** Compare imagem e áudio no começo, meio, fim e após cada emenda musical. Atraso constante sugere deslocamento de trilha. Atraso crescente pede conferir FPS, base de tempo e taxa de amostragem. Um desvio pontual pede revisar o corte e a curva de velocidade locais.

## Repasse por jogada

Compare a versão aprovada e a nova no mesmo volume percebido. Teste uma kill isolada, uma sequência rápida, a parte mais cheia da música e uma quebra. Verifique se o hit mais fraco continua reconhecível, se o pico de velocidade acompanha a batida prevista e se a câmera lenta termina a tempo da próxima ação. Repita a comparação em volume baixo e em mono quando possível. Se uma correção piorar outro aspecto, recupere o elemento que funcionava e teste a mudança separadamente.

- Percorra os cortes em ordem, inclusive os do meio. Veja o fim do plano anterior, o primeiro gesto e o resultado. Remova preparações sem consequência, trocas de item, granadas puxadas sem contexto e cenas decorativas que interrompem o jogo. Confirme que toda jogada pedida continua reconhecível.
- Compare cada rampa com a tomada em velocidade original. Veja o movimento da câmera, das mãos, do cenário e da interface. Se parecer que o vídeo avançou de repente, reduza a curva ou reposicione o corte. Verifique também a volta de uma câmera lenta.
- Confira cada impacto na exportação contra o quadro da ação, o acento da trilha, o início do som e o pico visual planejados. Quando forem simultâneos, use um quadro de saída como tolerância inicial de investigação. Compare com o áudio decodificado para descobrir se a exportação deslocou ou mascarou o som. Preserve desvios intencionais que funcionem em contexto.
- Escute uma frase antes e depois de cada troca musical, primeiro só com música e depois com o jogo e efeitos. Rejeite voz cortada, grave duplicado, pulso quebrado e mudança involuntária de volume. Se mover a emenda, valide de novo os eventos posteriores.

Se a reprodução contínua não estiver disponível, cubra a duração por intervalos com áudio e quadros, aumentando a amostragem onde houver mudança. Explique o limite real da revisão. Imagens avulsas ou medições de volume não comprovam sincronia.

## Teste técnico de cada arquivo

Exemplo em PowerShell, com o FFmpeg deste PC, que não está no PATH. Substitua o caminho do vídeo. Se o ffprobe estiver indisponível, inspecione as trilhas pelo PyAV ou pelo relatório de entrada do FFmpeg. O exemplo supõe vídeo com uma faixa de áudio esperada. Ajuste os mapas e filtros para várias faixas ou vídeo intencionalmente mudo.

```powershell
$video = "C:\caminho\edit.mp4"
$bin = "$HOME\Documents\LosslessCut-win-x64\resources"
$ff = "$bin\ffmpeg.exe"
if (Test-Path "$bin\ffprobe.exe") { & "$bin\ffprobe.exe" -v error -show_format -show_streams -of json $video }
& $ff -hide_banner -nostats -xerror -i $video -map 0:v:0 -map 0:a:0 -vf "blackdetect=d=0.08:pix_th=0.10,freezedetect=n=-50dB:d=0.30" -af "silencedetect=noise=-50dB:d=0.30,ebur128=peak=true:framelog=verbose" -f null -
if ($LASTEXITCODE -ne 0) { throw "Verifique o erro de decodificação ou de configuração." }
```

Compare duração, primeiro e último tempos, resolução, proporção, FPS, cor, canais e taxa de áudio com a montagem. A saída nula permite decodificar sem criar outro vídeo. Confira os horários apontados pelos [filtros do FFmpeg](https://ffmpeg.org/ffmpeg-filters.html). Ajuste os limiares ao material. Um fade pode gerar alerta de preto e uma pausa cômica pode gerar alerta de congelamento ou silêncio.

Leia o volume integrado e o pico verdadeiro no resumo de `ebur128`. Adapte ao destino e confira o arquivo após a compressão. Música tocando pode esconder um efeito ausente sem gerar alerta de silêncio. Aplique a correção na montagem, exporte novamente e repita as verificações sobre a versão que será entregue.
