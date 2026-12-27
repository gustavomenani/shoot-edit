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
| Imagem | `ren8.py`, `run8.py` | Cor, câmera, textos protegidos, render em partes e junção com o som |
| Conferir | `chk8.py`, `sheet6.py`, `seq.py`, `ct3.py` | Comparação com a versão anterior, folhas de kills e cortes, quadros em sequência e canto do chat |

`clips.json`, `kills.json`, `shots.json`, `ammo.json`, `bt.npz` e `med.json` são os dados medidos. Faltam os arquivos grandes, como áudio, quadros e trechos renderizados, e o `chat.npz`, que era opcional. Os scripts também procuram pastas do projeto antigo, como `../edit`, `../v2`, `../v4` e `../rife_dl`. Para câmera lenta nova, use `scripts/camera_lenta.py` no lugar de `rife6.py`.

`run8.py` renderiza em 1080p por padrão, em `c8_1080`. O 4K final sai com a variável de ambiente `ESCALA=2`, em `c8`. `chk8.py` confere o 4K.

## Extração usada nos clipes 1920x1080 do CS2

Troque `CLIPE` e `NOME`. As regiões mudam com a resolução e com o tamanho da interface: confira num quadro antes.

```bash
ffmpeg -i CLIPE -filter_complex "[0:v]split=3[a][b][c];[a]crop=8:440:1904:68,format=rgb24[ka];[b]crop=80:44:1186:982,format=gray[am];[c]scale=96:54:flags=area,format=gray[sm]" \
  -map "[ka]" -f rawvideo -fps_mode passthrough x/NOME.kf \
  -map "[am]" -f rawvideo -fps_mode passthrough x/NOME.am \
  -map "[sm]" -f rawvideo -fps_mode passthrough x/NOME.sm \
  -map 0:a:0 -ar 48000 -ac 2 -c:a pcm_f32le x/NOME.wav
```

`x/NOME.pts` é um texto com o tempo real de cada quadro, um por linha e em ordem. Tire do mesmo jeito que os quadros serão lidos depois:

```bash
python -c "import av,sys; [print(f.time) for f in av.open(sys.argv[1]).decode(video=0)]" CLIPE > x/NOME.pts
```

Crie antes as pastas `x`, `v` e `c8`. O número de linhas precisa ser igual ao número de quadros de `NOME.kf`.

## O que é só daquela edit

- `kf.py` só mostra as mudanças do killfeed. O `kills.json`, com o tempo de cada kill, precisa ser escrito a partir disso, conferindo na imagem.
- `m2.py` usa 113,4 BPM fixo. Meça o andamento da música nova com `m1.py` antes.
- `refine.py` tem exceções para os clipes `f5` e `i6`.
- `chk8.py` e `ct3.py` comparam com vídeos de versões anteriores.
- As regiões da interface em `ren8.py` valem para aquela gravação.

O killfeed do CSGO e os jogos com outra interface pedem outras regiões. Kill de Zeus, faca e molotov precisa de marcação à mão.
