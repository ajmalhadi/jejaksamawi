"""Mux music (and optional narrator voice) onto the silent render.
python3 mix.py <key> [voice_file]"""
import sys, json, subprocess, os
ROOT = os.environ.get("JS_VIDEO_OUT", os.getcwd())  # build/, music/, final/ are created here
SRC = os.path.dirname(os.path.abspath(__file__))
SEEDS = {"01-perkenalan": 0, "02-pokok-induk": 1, "03-peta-induk": 2, "04-sungai-bangsa": 3, "05-evolusi-bahasa": 4, "06-bukan-kisah-nabi": 5}

def run(cmd): subprocess.run(cmd, check=True)

def mix(key, voice=None):
    b = f"{ROOT}/build/{key}"; T = json.load(open(f"{b}/timeline.json"))["T"]
    os.makedirs(f"{ROOT}/music", exist_ok=True)
    mus = f"{ROOT}/music/{key}.wav"
    run(["python3", f"{SRC}/music.py", str(T + 1), mus, str(SEEDS.get(key, sum(map(ord, key)) % 97))])
    os.makedirs(f"{ROOT}/final", exist_ok=True)
    out = f"{ROOT}/final/jejak-samawi-{key}.mp4"
    if voice:
        fc = ("[1:a]volume=0.30[m];[2:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100,apad,asplit=2[v][vk];"
              "[m][vk]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[md];"
              "[md][v]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{b}/silent.mp4", "-i", mus, "-i", voice,
             "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
             "-shortest", "-movflags", "+faststart", out])
    else:
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{b}/silent.mp4", "-i", mus,
             "-filter_complex", "[1:a]volume=0.6,loudnorm=I=-18:TP=-2[a]", "-map", "0:v", "-map", "[a]",
             "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out])
    return out

if __name__ == "__main__":
    print(mix(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))
