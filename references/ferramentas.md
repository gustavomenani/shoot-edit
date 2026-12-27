# As melhores tecnologias para a edit

Pesquisa feita em 26/12/2026 nas páginas dos projetos. Isto envelhece: em cada edit, procure se saiu algo melhor e atualize este guia com o que confirmar. Escolha pela pesquisa e pela lógica, baixe o que faltar conforme os limites em [SKILL.md](../SKILL.md) e use de verdade. Citar sem usar não conta.

FFmpeg e RIFE já foram usados nas edits deste PC. O resto foi escolhido por pesquisa e ainda não rodou aqui, inclusive o que já está instalado: confira o primeiro resultado de cada um.

## Mapa rápido

| Etapa | Primeira escolha | Quando não couber ou não servir |
|---|---|---|
| Gravar a jogada | Clipe em 120 FPS ou mais, bitrate alto | HLAE com CS Demo Manager, a partir da demo |
| Câmera lenta | Quadros reais, depois RIFE | GIMM-VFI em trechos curtos |
| Rastro de movimento | Subquadros do RIFE misturados no render | Blur (f0e) |
| Batida e compasso | Beat This! | librosa e medição própria |
| Separar bateria, voz e baixo | BS-RoFormer SW ou SCNet XL IHF | Demucs `htdemucs_ft` |
| Separar bumbo e caixa | DrumSep MDX23C (jarredou) | Filtro por faixa de frequência |
| Recortar boneco, arma ou céu | SAM 2.1 e MatAnyone 2 | EdgeTAM, máscara por cor |
| Profundidade da cena | Video Depth Anything Small | Máscara desenhada por plano |
| Cor | color-matcher, LUT 3D e libplacebo | Curvas por plano |
| Efeitos e composição | Shaders e Vulkan no FFmpeg, Blender | HyperFrames, Remotion |
| Mixagem | FFmpeg e Pedalboard | NumPy |
| 1080p para 4K | libplacebo ou Lanczos, efeitos refeitos em 4K | SeedVR2, FlashVSR+ |
| Exportar | libx264 em H.264 High | NVENC |

O PC tem GTX 1650 com 4 GB de vídeo, 16 GB de memória e processador de 12 threads. Modelo pesado vai em tamanho menor, por partes ou no processador.

## Imagem

**Fonte.** Nenhuma IA ganha de quadro gravado de verdade. Um clipe em 120 FPS dá meia velocidade limpa em 60 FPS. Quando a câmera lenta ficar limitada pela gravação, diga isso ao usuário e sugira gravar os próximos em 120 FPS com bitrate alto, no [OBS](https://github.com/obsproject/obs-studio/releases) ou no gravador da NVIDIA, se a placa aguentar junto com o jogo. Se existir a demo, [HLAE](https://github.com/advancedfx/advancedfx/releases) com [CS Demo Manager](https://github.com/akiver/cs-demo-manager/releases) regrava com câmera livre e FPS altíssimo. O jogo abre em modo `-insecure`, e o visual do cheat não aparece na demo. Use quando a ideia pedir câmera de cinema.

**Câmera lenta.** [RIFE](https://github.com/hzwer/Practical-RIFE) segue como a melhor relação entre qualidade e peso. [GIMM-VFI](https://github.com/GSeanCDAT/GIMM-VFI) é alternativa para movimento difícil, mas os autores mediram cerca de 8 GB em 2K. Aqui só cabe em trecho curto e reduzido. Os modelos novos por difusão pedem placas bem maiores.

**Rastro de movimento.** Crie subquadros com RIFE e misture os que caem dentro da exposição, só onde a câmera corre. Meia volta de obturador (180°) é um bom ponto de partida. [Blur](https://github.com/f0e/blur) faz isso pronto por linha de comando. Não borre mira, killfeed nem o quadro da kill.

**Recorte.** [SAM 2.1](https://github.com/facebookresearch/sam2) nas versões tiny ou small acha e acompanha o objeto. [MatAnyone 2](https://github.com/pq-yang/MatAnyone2) refina borda fina, com licença não comercial: avise se o canal for monetizado. O [MatAnyone 1](https://github.com/pq-yang/MatAnyone) fica como reserva. [EdgeTAM](https://github.com/facebookresearch/EdgeTAM) é bem mais leve e tem licença livre. [SAM 3.1](https://github.com/facebookresearch/sam3) aceita descrição em texto, mas é pesado e exige conta. [Sammie-Roto 2](https://github.com/Zarxrax/Sammie-Roto-2) junta SAM e MatAnyone com tela de correção. Para troca de céu, borda dura.

**Profundidade.** [Video Depth Anything](https://github.com/DepthAnything/Video-Depth-Anything) na versão Small mantém a profundidade estável entre quadros. Abre ideias boas: luz ou céu atrás do cenário, névoa por distância, foco que muda na batida, elemento passando por trás do boneco.

**Cor.** Iguale os planos primeiro com [color-matcher](https://github.com/hahnec/color-matcher) (HM-MVGD-HM), depois aplique o clima com LUT 3D. Use [libplacebo](https://github.com/haasn/libplacebo) para conversão, redução de faixas e escala. Compare com o clipe cru. Confira matriz e níveis: BT.709, faixa limitada na saída.

**Efeitos.** Zoom, luz, distorção de lente e transição ficam melhores em shader ou nos filtros Vulkan do FFmpeg, calculados em alta precisão. [Blender](https://www.blender.org/) serve para luz, partículas e câmera 3D. [HyperFrames](https://github.com/heygen-com/hyperframes) (Apache 2.0, feito para agentes) e [Remotion](https://github.com/remotion-dev/remotion) (licença própria) servem para animação gráfica e texto, só quando a ideia pedir. O usuário costuma preferir a tela limpa.

**4K.** Os clipes são 1080p. Amplie com Lanczos ou libplacebo e refaça zoom, luz e grão já em 4K. [SeedVR2](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler) e [FlashVSR+](https://github.com/OpenImagingLab/FlashVSR_Plus) recuperam mais detalhe, mas pesam demais para esta placa, podem inventar textura, e o usuário já achou exagero ampliar com IA.

## Música e som

A sincronia nasce aqui. Siga esta ordem:

1. **Batida e compasso.** [Beat This!](https://github.com/CPJKU/beat_this) com `final0`. Não apareceu modelo aberto que ganhe dele com folga para música gravada. Ele dá a grade, não o instante exato da pancada.
2. **Separação.** [BS-RoFormer SW](https://github.com/openmirlab/bs-roformer-infer), de 6 partes, ou SCNet XL IHF pelo [MSST](https://github.com/ZFTurbo/Music-Source-Separation-Training/blob/main/docs/pretrained_models.md). Na mesma tabela de testes, a bateria do SCNet XL IHF marca 11,58 contra 10,88 do Demucs comum. O [audio-separator](https://github.com/nomadkaraoke/python-audio-separator) facilita rodar vários modelos. Rode no processador: a placa é pequena e fica livre.
3. **Bumbo e caixa.** Passe a bateria separada no DrumSep MDX23C do jarredou, na mesma página do MSST. Agora dá para escolher: kill na caixa, corte no bumbo, detalhe no chimbal.
4. **Instante exato.** Procure o começo de cada ataque no som separado com [librosa](https://github.com/librosa/librosa/releases) ou SciPy, em passos de 1 ms, e confirme na faixa original. A separação pode borrar o ataque.
5. **Força.** Dê uma nota a cada pancada e ponha as kills nas fortes. Música ao vivo e funk fogem da grade: a pancada medida vale mais que a posição teórica.
6. **Seções.** [All-In-One](https://github.com/mir-aidj/all-in-one) sugere refrão e viradas. A entrada e a saída da voz separada também mostram onde a música respira.

Para mudar o andamento sem mudar o tom, use [Rubber Band](https://breakfastquay.com/rubberband/), já presente no FFmpeg. Para o som das armas caber na música, use [Pedalboard](https://github.com/spotify/pedalboard) ou FFmpeg: equalização, uma sala curta e espaço aberto só na faixa que disputa. Confira volume e pico verdadeiro com `ebur128`.

As ferramentas de Python já instaladas (Beat This!, Demucs, librosa, SciPy, OpenCV e PyTorch de processador) ficam em `$HOME\tools\edit-ia`. Rode com `$HOME\tools\edit-ia\Scripts\python.exe`; o `python` comum não enxerga essas bibliotecas. O primeiro uso de cada modelo baixa os pesos. Instale as outras lá ou em ambiente próprio se houver conflito.

## RIFE neste PC

O padrão é o `rife-v4.6`, em `$HOME\tools\rife-tntwise`. O usuário deixou a escolha com a IA, e os motivos foram estes:

- Numa medição curta com 24 quadros reais dos clipes de CS2, ele chegou mais perto do quadro verdadeiro: 34,1 dB contra 33,3 do 4.25 e do 4.26.
- É o modelo das edits "I DONT OWE YOU ANYTHING" que ele aprovou.

A mesma pasta, do [fork do TNTwise](https://github.com/TNTwise/rife-ncnn-vulkan/releases), tem `rife-v4.25`, `rife-v4.26` e `rife-v4.26-large`, escolhidos com `--modelo`. Se um trecho deformar no 4.6, tente ali o 4.25, que o autor recomenda para a maioria das cenas. A amostra foi pequena: troque o padrão se uma edit mostrar o contrário ou se sair um modelo claramente melhor. A [versão oficial](https://github.com/nihui/rife-ncnn-vulkan/releases) do 4.6 fica de reserva em `$HOME\tools\rife`.

```powershell
python "$HOME/.agents/skills/edits-shoot/scripts/camera_lenta.py" "clipe.mp4" 12.40 13.10 "pasta_nova" --vezes 4 --previa "previa.mp4"
```

- Use `--vezes 4` até meia velocidade e `--vezes 8` abaixo disso. Em clipe de 60 FPS, interpole só o trecho lento.
- O arquivo `tempos.json` liga cada quadro ao tempo real do clipe. Os clipes gravados têm FPS variável.
- Proteja placar, lista de kills, chat e textos com os pixels do quadro real. Confira se a máscara não abriu buraco em traçantes ou no raio da Zeus.
- Veja os quadros criados nos trechos que o script apontar e em giros de anti-aim. O aviso é só um indício; a falta dele não garante que está limpo.
- O script para se houver jogo aberto, porque disputa a placa. Não peça para o usuário fechar o jogo: adiante o que não usa a placa e avise o que ficou esperando.

## Entrega

- **YouTube.** A [página oficial](https://support.google.com/youtube/answer/1722171) pede MP4, H.264 High, BT.709, AAC a 48 kHz com 384 kbps, e sugere de 53 a 68 Mbps em 4K60, sem limite máximo. O usuário gosta de bitrate alto: as entregas em 4K ficaram entre 140 e 200 Mbps.
- **Codificador.** libx264 com CRF baixo para a versão final. NVENC para prévia ou quando o tempo pesar.
- **Áudio.** `-b:a 384k -aac_tns 0 -aac_pns 0` evita o estalo que o AAC do FFmpeg já criou numa edit.
- **Render.** Prioridade baixa, em partes, poucos processos. Exporte sempre dos clipes originais ou de um master, nunca de uma versão já comprimida.
- **Conferência.** ffprobe e [PyAV](https://github.com/PyAV-Org/PyAV/releases) para tempos e quadros, [PySceneDetect](https://www.scenedetect.com/cli/) para achar cortes em gravação longa. Depois, o [repasse](repasse.md).
