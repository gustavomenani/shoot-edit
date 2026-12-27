# Projeto de "I DONT OWE YOU ANYTHING" v8

Cópia dos scripts reais, com caminhos e números daquele projeto. Não rodam direto em outra edit: use como referência de técnica e adapte.

## Ordem

| Etapa | Arquivo | O que faz |
|---|---|---|
| Extrair | comandos abaixo | Tempo dos quadros, faixa do killfeed, munição e áudio de cada clipe |
| Contar kills | `analise/kf.py` | Conta as linhas de borda vermelha do killfeed |
| Achar o tiro | `analise/shots.py`, `analise/refine.py` | Quadro em que a munição cai, perto de cada kill |
| Conferir tiros extras | `analise/amm.py` | Folha com a munição antes e depois |
| Medir a música | `analise/m1.py`, `m2.py`, `m4.py`, `v6mus.py` | Andamento, batidas, instante e força de cada pancada, voz |
| Planejar | `plan6.py` → `plan.json` | Liga cada tiro a uma pancada, corta e desenha a velocidade |
| Câmera lenta | `rife6.py` → `rm.json` | Interpola só os trechos abaixo da velocidade normal |
| Som | `aud6.py` | Tiros, sala curta, mixagem e limitador |
| Imagem | `ren8.py`, `run8.py` | Cor, câmera, textos protegidos e render 4K em partes |
| Conferir | `chk8.py`, `sheet6.py`, `seq.py`, `ct3.py`, `analise/cuts.py`, `analise/juntar.sh` | Comparação com a versão anterior, folhas de kills e cortes, junção |

`clips.json`, `kills.json`, `shots.json`, `ammo.json`, `bt.npz` e `med.json` são os dados medidos. Faltam os arquivos grandes, como áudio, quadros e trechos renderizados, e o `chat.npz`, que era opcional.

## Extração usada nos clipes 1920x1080 do CS2

Troque `CLIPE` e `NOME`. As regiões mudam com a resolução e com o tamanho da interface: confira num quadro antes.

```bash
ffmpeg -i CLIPE -filter_complex "[0:v]split=3[a][b][c];[a]crop=8:440:1904:68,format=rgb24[ka];[b]crop=80:44:1186:982,format=gray[am];[c]scale=96:54:flags=area,format=gray[sm]" \
  -map "[ka]" -f rawvideo -fps_mode passthrough x/NOME.kf \
  -map "[am]" -f rawvideo -fps_mode passthrough x/NOME.am \
  -map "[sm]" -f rawvideo -fps_mode passthrough x/NOME.sm \
  -map 0:a:0 -ar 48000 -ac 2 -c:a pcm_f32le x/NOME.wav
```

`x/NOME.pts` é um texto com o tempo real de cada quadro, um por linha e em ordem. Dá para tirar com `ffprobe -select_streams v:0 -show_entries packet=pts_time -of csv=p=0 CLIPE`, ordenando os valores. `kf.py` também lê `x/NOME.st`, só para mostrar na tela: retire essa leitura.

O killfeed do CSGO e os jogos com outra interface pedem outras regiões. Kill de Zeus, faca e molotov precisa de marcação à mão.
