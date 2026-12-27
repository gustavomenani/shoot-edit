"""Câmera lenta com RIFE a partir dos quadros reais do clipe.

uso: python camera_lenta.py CLIPE INICIO FIM PASTA [--vezes 4] [--modelo rife-v4.6] [--sem-repetidos] [--previa previa.mp4]

PASTA/in   quadros reais          PASTA/out  quadros reais + criados
PASTA/tempos.json  tempo no clipe original de cada quadro de out (serve para clipe com FPS variável)
Os últimos quadros de out só repetem o último real: peça uma pequena folga em FIM.
O script não protege a interface do jogo; isso é feito no render.
O renderizador escolhe em out o quadro com o tempo mais próximo do que a curva de velocidade pede.
"""
import argparse
import json
import os
import subprocess
import sys

import av
import numpy as np

from tecnologias import achar_ffmpeg, achar_rife, jogos_abertos

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("clipe")
p.add_argument("inicio", type=float)
p.add_argument("fim", type=float)
p.add_argument("pasta")
p.add_argument("--vezes", type=int, choices=(2, 4, 8), default=4, help="2, 4 ou 8 quadros de saída por quadro real")
p.add_argument("--modelo")
p.add_argument("--previa", help="MP4 a 60 fps com o trecho em câmera lenta")
p.add_argument("--sem-repetidos", action="store_true", help="pula quadros iguais ao anterior, comuns quando o jogo rodou abaixo do FPS da gravação")
p.add_argument("--mesmo-com-jogo", action="store_true")
a = p.parse_args()

if jogos_abertos() and not a.mesmo_com_jogo:
    sys.exit("PAREI: tem jogo aberto. Adiante o que não usa a placa e volte depois. Só use --mesmo-com-jogo se a pessoa autorizar.")
exe, modelos = achar_rife()
if not exe or not modelos:
    sys.exit("RIFE não encontrado. Ver references/ferramentas.md.")
modelo = a.modelo or ("rife-v4.6" if "rife-v4.6" in modelos else modelos[-1])  # ver "Usar o RIFE" em references/ferramentas.md
if not os.path.isfile(a.clipe):
    sys.exit(f"Clipe não encontrado: {a.clipe}")
if a.fim <= a.inicio:
    sys.exit("O FIM precisa vir depois do INICIO, em segundos do clipe.")
if a.previa and not achar_ffmpeg():
    sys.exit("FFmpeg não encontrado para a prévia. Defina FFMPEG_DIR ou rode sem --previa.")
if modelo not in modelos:
    sys.exit(f"Modelo {modelo} não instalado. Tem: {', '.join(modelos)}")
ent, sai = (os.path.join(os.path.abspath(a.pasta), x) for x in ("in", "out"))
for d in (ent, sai):
    os.makedirs(d, exist_ok=True)
    if os.listdir(d):
        sys.exit(f"{d} não está vazia. Use uma pasta nova para cada trecho.")

c = av.open(a.clipe)
v = c.streams.video[0]
v.thread_type = "AUTO"
c.seek(int(max(0, a.inicio - .05) / v.time_base), stream=v)
reais, trocas, antes, iguais = [], [], None, 0
for f in c.decode(v):
    if f.time < a.inicio - 1e-4:
        continue
    if f.time > a.fim:
        break
    pq = f.reformat(160, 90, "gray").to_ndarray().astype(float)
    if antes is not None:
        dif = float(np.abs(pq - antes).mean())
        if dif < .1:
            iguais += 1
            if a.sem_repetidos:
                continue
        trocas.append(dif)
    antes = pq
    # clipe HD sem marca de cor é BT.709; sem isto a conversão usaria BT.601 e mudaria as cores
    cor = {"src_colorspace": "ITU709"} if f.colorspace == 2 and f.height >= 720 else {}
    f.to_image(**cor).save(f"{ent}/{len(reais) + 1:08d}.png", compress_level=1)
    reais.append(f.time)
n = len(reais)
if n < 2:
    sys.exit("Trecho curto demais ou fora do clipe.")
r = subprocess.run([exe, "-i", ent, "-o", sai, "-m", modelo, "-n", str(n * a.vezes), "-j", "2:1:3"],
                   cwd=os.path.dirname(exe), capture_output=True, text=True, encoding="utf-8", errors="replace",
                   creationflags=0x4000 if os.name == "nt" else 0)
feitos = len(os.listdir(sai))
if r.returncode or feitos != n * a.vezes:
    sys.exit(f"RIFE falhou: {feitos} de {n * a.vezes} quadros.\n{r.stderr[-600:]}")
# saída i corresponde ao quadro real i/vezes; as últimas (vezes-1) só repetem o último real
t = np.interp(np.arange(n * a.vezes) / a.vezes, np.arange(n), reais)
json.dump(dict(clipe=os.path.abspath(a.clipe), modelo=modelo, vezes=a.vezes, tempos=[round(float(x), 5) for x in t]),
          open(os.path.join(a.pasta, "tempos.json"), "w", encoding="utf-8"), ensure_ascii=False)
print(f"{n} quadros reais -> {feitos} com {modelo}")
if iguais and not a.sem_repetidos:
    print(f"{iguais} quadros iguais ao anterior: se a câmera lenta engasgar, refaça com --sem-repetidos em outra pasta.")
lim = max(12, 3 * float(np.median(trocas)))
ruins = [i for i, x in enumerate(trocas) if x > lim]
if ruins:
    print("OLHAR COM ATENÇÃO (mudança brusca, o boneco pode derreter; ali use o quadro real):",
          ", ".join(f"{reais[i]:.2f}s" for i in ruins[:15]))
if a.previa:
    subprocess.run([achar_ffmpeg(), "-v", "error", "-y", "-framerate", "60", "-i", f"{sai}/%08d.png", "-c:v", "libx264",
                    "-crf", "16", "-preset", "fast", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", a.previa], check=True)
    print("prévia:", a.previa)
