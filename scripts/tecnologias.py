"""Mostra em segundos o que este PC tem para editar. Rodar no começo de toda edit.

uso: python tecnologias.py
"""
import glob
import importlib.metadata as md
import os
import re
import shutil
import subprocess
import sys

for saida in (sys.stdout, sys.stderr):
    saida.reconfigure(encoding="utf-8")
CASA = os.path.expanduser("~")
PACOTES = ("numpy", "av", "pillow", "soundfile", "scipy", "opencv-python", "opencv-python-headless", "librosa", "beat-this",
           "demucs", "audio-separator", "bs-roformer-infer", "pedalboard", "color-matcher", "torch", "onnxruntime", "sam-2", "sam2")


def cmd(*a):
    try:
        return subprocess.run(a, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=20).stdout
    except (OSError, subprocess.TimeoutExpired):
        return ""


def achar_ffmpeg():
    exe = "ffmpeg.exe" if os.name == "nt" else "ffmpeg"
    pasta = os.environ.get("FFMPEG_DIR")
    lugares = [os.path.join(pasta, exe) if pasta else "", shutil.which("ffmpeg") or "",
               *glob.glob(f"{CASA}/Documents/LosslessCut*/resources/{exe}")]
    return next((p.replace("\\", "/") for p in lugares if p and os.path.isfile(p)), None)


def achar_rife():
    novo, antigo = f"{CASA}/tools/rife-tntwise", f"{CASA}/tools/rife"
    pasta = (os.environ.get("RIFE_DIR") or (novo if os.path.isdir(novo) else antigo)).replace("\\", "/")
    exe = next((p for p in glob.glob(f"{pasta}/rife-ncnn-vulkan*") if os.path.isfile(p)), None)
    modelos = [os.path.basename(os.path.dirname(p)) for p in glob.glob(f"{pasta}/*/flownet.bin")]
    return exe and exe.replace("\\", "/"), sorted(modelos, key=lambda m: ([int(x) for x in re.findall(r"\d+", m)], m.count("-") == 1))  # do mais antigo ao mais novo; o padrão é escolhido em camera_lenta.py


def jogos_abertos():
    lista = cmd("tasklist", "/fo", "csv", "/nh").lower()
    return [j for j in ("cs2.exe", "csgo.exe", "league of legends.exe", "valorant-win64-shipping.exe") if f'"{j}"' in lista]


if __name__ == "__main__":
    falta = []
    ff = achar_ffmpeg()
    if ff:
        filtros, enc = cmd(ff, "-hide_banner", "-filters"), cmd(ff, "-hide_banner", "-encoders")
        print("FFmpeg   ", ff, "|", cmd(ff, "-version").split("\n")[0][:60])
        print("  filtros ", ", ".join(f for f in ("libplacebo", "lut3d", "rubberband", "xfade_vulkan", "gblur_vulkan", "chromaber_vulkan", "loudnorm") if f" {f} " in filtros))
        print("  encoders", ", ".join(e for e in ("libx264", "h264_nvenc", "libx265", "hevc_nvenc", "libsvtav1") if f" {e} " in enc))
    else:
        falta.append("FFmpeg")
    exe, modelos = achar_rife()
    if exe and modelos:
        print("RIFE     ", exe, "| modelos:", ", ".join(modelos))
    else:
        falta.append("RIFE (interpolação para câmera lenta)")
    gpu = cmd("nvidia-smi", "--query-gpu=name,memory.total,memory.used,utilization.gpu", "--format=csv,noheader").strip()
    print("GPU      ", gpu or "nenhuma NVIDIA encontrada")
    amb = f"{CASA}/tools/edit-ia"
    lugares = {"python comum": None, amb + "/Scripts/python.exe": [amb + "/Lib/site-packages"]}
    for lugar, caminho in lugares.items():
        if caminho and not os.path.isdir(caminho[0]):
            continue
        dists = md.distributions(path=caminho) if caminho else md.distributions()
        tem = {d.metadata["Name"].lower().replace("_", "-"): d.version for d in dists if d.metadata["Name"]}
        print(f"Pacotes em {lugar}:", ", ".join(f"{n} {tem[n]}" for n in PACOTES if n in tem) or "-")
    print(f"Disco     {shutil.disk_usage(CASA).free / 1e9:.0f} GB livres")
    j = jogos_abertos()
    if j:
        print("\nATENÇÃO: jogo aberto (" + ", ".join(j) + "). Adie RIFE e render na placa: travam o jogo e ficam muito mais lentos.")
    if falta:
        print("\nFALTA:", "; ".join(falta), "-> baixar da fonte oficial, ver references/ferramentas.md.")
