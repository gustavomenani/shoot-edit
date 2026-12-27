# As melhores tecnologias para a edit

Pesquisa feita em 26/12/2026 nas páginas dos projetos. Isto envelhece: em cada edit, procure se saiu algo melhor e atualize este guia com o que confirmar. Escolha pela pesquisa e pela lógica, baixe o que faltar conforme os limites em [SKILL.md](../SKILL.md) e use de verdade. Citar sem usar não conta. Nenhuma edit precisa de tudo daqui: a ideia escolhe a ferramenta.

As escolhas vêm de pesquisa, não de teste de tudo em todo tipo de PC. Confira o primeiro resultado de cada ferramenta.

## Mapa rápido

| Etapa | Primeira escolha | Quando não couber ou não servir |
|---|---|---|
| Gravar a jogada | Clipe em 120 FPS ou mais, bitrate alto | HLAE com CS Demo Manager, a partir da demo |
| Câmera lenta | Quadros reais, depois RIFE | GIMM-VFI em trechos curtos |
| Rastro de movimento | Subquadros do RIFE misturados no render | Blur (f0e) |
| Batida e compasso | Beat This! | librosa e medição própria |
| Separar bateria, voz e baixo | BS-RoFormer SW ou SCNet XL IHF | Demucs `htdemucs_ft`, já instalado |
| Separar bumbo e caixa | DrumSep MDX23C de 5 partes (jarredou) | DrumSep antigo do audio-separator, filtro de frequência |
| Recortar boneco, arma ou céu | SAM 2.1 e MatAnyone 2 | EdgeTAM, máscara por cor |
| Profundidade da cena | Video Depth Anything Small | Máscara desenhada por plano |
| Cor | color-matcher, LUT 3D e libplacebo | Curvas por plano |
| Efeitos e composição | Shaders e Vulkan no FFmpeg, Blender | HyperFrames, Remotion |
| Mixagem | FFmpeg e Pedalboard | NumPy |
| 1080p para 4K | libplacebo ou Lanczos, efeitos refeitos em 4K | SeedVR2, FlashVSR+ |
| Exportar | libx264 em H.264 High | NVENC |

Veja a placa, a memória e o disco com `scripts/tecnologias.py` e escolha o tamanho do modelo por eles. Em placa com pouca memória, rode menor, por partes ou no processador.

## Imagem

**Fonte.** Nenhuma IA ganha de quadro gravado de verdade. Um clipe em 120 FPS dá meia velocidade limpa em 60 FPS. Quando a câmera lenta ficar limitada pela gravação, diga isso ao usuário e sugira gravar os próximos em 120 FPS com bitrate alto, no [OBS](https://github.com/obsproject/obs-studio/releases) ou no gravador da NVIDIA, se a placa aguentar junto com o jogo. Se existir a demo, [HLAE](https://github.com/advancedfx/advancedfx/releases) com [CS Demo Manager](https://github.com/akiver/cs-demo-manager/releases) regrava com câmera livre e FPS altíssimo. O jogo abre em modo `-insecure`, e o visual do cheat não aparece na demo. Use quando a ideia pedir câmera de cinema.

**Câmera lenta.** [RIFE](https://github.com/hzwer/Practical-RIFE) segue como a melhor relação entre qualidade e peso. [GIMM-VFI](https://github.com/GSeanCDAT/GIMM-VFI) é alternativa para movimento difícil, mas os autores mediram cerca de 8 GB em 2K. Em placa menor, só cabe em trecho curto e reduzido. Os modelos novos por difusão pedem placas bem maiores.

**Rastro de movimento.** Crie subquadros com RIFE e misture os que caem dentro da exposição, só onde a câmera corre. Meia volta de obturador (180°) é um bom ponto de partida. [Blur](https://github.com/f0e/blur) faz isso pronto por linha de comando. Não borre mira, killfeed nem o quadro da kill.

**Recorte.** [SAM 2.1](https://github.com/facebookresearch/sam2) nas versões tiny ou small acha e acompanha o objeto. [MatAnyone 2](https://github.com/pq-yang/MatAnyone2) refina borda fina, com licença não comercial: avise se o canal for monetizado. O [MatAnyone 1](https://github.com/pq-yang/MatAnyone) fica como reserva. [EdgeTAM](https://github.com/facebookresearch/EdgeTAM) é bem mais leve e tem licença livre. [SAM 3.1](https://github.com/facebookresearch/sam3) aceita descrição em texto, mas é pesado e exige conta. [Sammie-Roto 2](https://github.com/Zarxrax/Sammie-Roto-2) junta SAM e MatAnyone com tela de correção. Para troca de céu, borda dura.

**Profundidade.** [Video Depth Anything](https://github.com/DepthAnything/Video-Depth-Anything) na versão Small mantém a profundidade estável entre quadros. Abre ideias boas: luz ou céu atrás do cenário, névoa por distância, foco que muda na batida, elemento passando por trás do boneco.

**Cor.** Iguale os planos primeiro com [color-matcher](https://github.com/hahnec/color-matcher) (HM-MVGD-HM), depois aplique o clima com LUT 3D. Use [libplacebo](https://github.com/haasn/libplacebo) para conversão, redução de faixas e escala. Compare com o clipe cru. Confira matriz e níveis: BT.709, faixa limitada na saída.

**Efeitos.** Zoom, luz, distorção de lente e transição ficam melhores em shader próprio, calculados em ponto flutuante e convertidos para 8 bits só no fim. Os filtros Vulkan do FFmpeg ajudam na velocidade. [Blender](https://www.blender.org/) serve para luz, partículas e câmera 3D. [HyperFrames](https://github.com/heygen-com/hyperframes) (Apache 2.0, feito para agentes) e [Remotion](https://github.com/remotion-dev/remotion) (licença própria) servem para animação gráfica e texto, só quando a ideia pedir.

**4K.** Só no render final aprovado; até lá, trabalhe em 1080p. Se os clipes forem 1080p, amplie com Lanczos ou libplacebo e refaça zoom, luz e grão já em 4K. [SeedVR2](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler) e [FlashVSR+](https://github.com/OpenImagingLab/FlashVSR_Plus) recuperam mais detalhe, mas exigem placa forte e podem inventar textura: compare com o original.

## Música e som

A sincronia nasce aqui. Um caminho que aproveita bem as ferramentas:

1. **Batida e compasso.** [Beat This!](https://github.com/CPJKU/beat_this) com `final0`. Não apareceu modelo aberto que ganhe dele com folga para música gravada. Ele dá a grade, não o instante exato da pancada.
2. **Separação.** O caminho mais curto é o [audio-separator](https://github.com/nomadkaraoke/python-audio-separator) (`pip install "audio-separator[cpu]"`) com `--model_filename BS-Roformer-SW.ckpt`: ele baixa o modelo e entrega 6 partes. A alternativa é o SCNet XL IHF pelo [MSST](https://github.com/ZFTurbo/Music-Source-Separation-Training/blob/main/docs/pretrained_models.md), que na tabela de lá marca 11,58 na bateria, contra 10,88 do Demucs comum. Em placa pequena, rode no processador.
3. **Bumbo e caixa.** Passe a bateria separada no DrumSep MDX23C de 5 partes do jarredou (`drumsep_5stems_mdx23c_jarredou.ckpt`), pelo MSST. Na mesma tabela ele marca 11,53 na caixa e 16,66 no bumbo. O que vem no audio-separator é o anterior, com 9,79 e 14,54, e serve de reserva mais fácil. Agora dá para escolher: kill na caixa, corte no bumbo, detalhe no chimbal.
4. **Instante exato.** Procure o começo de cada ataque no som separado com [librosa](https://github.com/librosa/librosa/releases) ou SciPy, em passos de 1 ms, e confirme na faixa original. A separação pode borrar o ataque.
5. **Força.** Dê uma nota a cada pancada e ponha as kills nas fortes. Música ao vivo e funk fogem da grade: a pancada medida vale mais que a posição teórica.
6. **Seções.** Use a entrada e a saída da voz separada, a volta do bumbo e a mudança de energia. O [All-In-One](https://github.com/mir-aidj/all-in-one) sugere refrão e viradas, mas no Windows exige compilar o NATTEN: só vale se a música for difícil de dividir.

Para mudar o andamento sem mudar o tom, use [Rubber Band](https://breakfastquay.com/rubberband/), já presente no FFmpeg. Para o som das armas caber na música, use [Pedalboard](https://github.com/spotify/pedalboard) ou FFmpeg: equalização, uma sala curta e espaço aberto só na faixa que disputa. Confira volume e pico verdadeiro com `ebur128`.

Instale Beat This!, separadores e librosa num ambiente próprio, como `$HOME\tools\edit-ia`, criado com `python -m venv`, e rode com o `Scripts\python.exe` dele. O primeiro uso de cada modelo baixa os pesos. O audio-separator e o Demucs chamam o FFmpeg pelo nome: se ele estiver fora do PATH, rode antes, no mesmo comando, `$env:PATH = "PASTA_DO_FFMPEG;$env:PATH"`. Para o Beat This!, entregue a música em WAV.

## Usar o RIFE

Baixe o [fork do TNTwise](https://github.com/TNTwise/rife-ncnn-vulkan/releases) em `$HOME\tools\rife-tntwise`, ou aponte outra pasta em `RIFE_DIR`. Ele roda em qualquer placa com Vulkan e traz vários modelos, escolhidos com `--modelo`.

O script usa o `rife-v4.6` por padrão. Numa medição curta, com 24 quadros reais de CS2, ele ficou mais perto do quadro verdadeiro: 34,1 dB contra 33,3 do 4.25 e do 4.26. A amostra foi pequena, e o autor do RIFE recomenda o 4.25 para a maioria das cenas. Se um trecho deformar, tente o outro. A [versão oficial](https://github.com/nihui/rife-ncnn-vulkan/releases) também traz o 4.6.

```powershell
python "$HOME/.agents/skills/edits-shoot/scripts/camera_lenta.py" "clipe.mp4" 12.40 13.10 "pasta_nova" --vezes 4 --previa "previa.mp4"
```

- Use `--vezes 4` até meia velocidade e `--vezes 8` abaixo disso. Em clipe e saída de 60 FPS, o passo fica regular em 0,25×, 0,5× e 0,75× com 4, e em múltiplos de 0,125× com 8. Fora disso, a escolha do quadro mais próximo pode engasgar. Interpole só o trecho lento.
- Se o jogo rodou abaixo do FPS da gravação, o clipe traz quadros repetidos e a câmera lenta anda aos trancos. O script avisa; refaça com `--sem-repetidos`.
- O arquivo `tempos.json` liga cada quadro ao tempo real do clipe. Muitas gravações têm FPS variável.
- O script não protege a interface. No render, cole placar, lista de kills, chat e textos do quadro real por cima do quadro criado. Uma máscara feita com os pixels claros que não mudam entre dois quadros reais vizinhos separa bem os textos.
- Peça um pouco mais que o trecho usado: os últimos quadros da pasta só repetem o último quadro real.
- Confira se a máscara não abriu buraco em traçantes ou no raio da Zeus.
- Veja os quadros criados nos trechos que o script apontar e em giros de anti-aim. O aviso é só um indício; a falta dele não garante que está limpo.
- O script para se houver jogo aberto, porque disputa a placa. Não peça para o usuário fechar o jogo: adiante o que não usa a placa e avise o que ficou esperando.

## Entrega

- **YouTube.** A [página oficial](https://support.google.com/youtube/answer/1722171) pede MP4, H.264 High, BT.709, AAC a 48 kHz com 384 kbps, e sugere de 53 a 68 Mbps em 4K60, sem limite máximo. Bitrate acima disso ajuda em cena rápida e só pesa no envio.
- **Etapas.** Desenvolvimento sempre em 1080p. O 4K sai uma vez, no fim, com a edit aprovada.
- **Codificador.** libx264 com CRF baixo para a versão final. NVENC para prévia ou quando o tempo pesar.
- **Cor na exportação.** Quem gera quadros em RGB precisa dizer a matriz, senão o FFmpeg usa BT.601 e as cores mudam: `-vf "scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv`. Na leitura, clipe HD sem marca de cor também deve ser tratado como BT.709.
- **Áudio.** `-b:a 384k -aac_tns 0 -aac_pns 0` evita estalos que o AAC do FFmpeg pode criar em ataques fortes. Compare o áudio final com a mixagem.
- **Render.** Prioridade baixa, em partes, poucos processos. Exporte sempre dos clipes originais ou de um master, nunca de uma versão já comprimida.
- **Conferência.** ffprobe e [PyAV](https://github.com/PyAV-Org/PyAV/releases) para tempos e quadros, [PySceneDetect](https://www.scenedetect.com/cli/) para achar cortes em gravação longa. Depois, o [repasse](repasse.md).
