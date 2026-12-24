"""Altyazisi olmayan yayinlari yerelde yaziya doker (faster-whisper small.en, CPU). Kaldigi yerden devam eder."""
import pathlib, subprocess, time
import numpy as np
from faster_whisper import WhisperModel, BatchedInferencePipeline
SES, OUT = pathlib.Path("transkript/ses"), pathlib.Path("transkript/temiz")
HEDEF = 17
PROMPT = "Swing trading stream: QQQ, SPY, IWM, SNDK, SMH, SOXX, MSTR, COIN, HOOD, PLTR, TSLA, anchored VWAP, 9 EMA, 21 EMA, 50 EMA, pullback, breakout, short, stop loss."
p = BatchedInferencePipeline(model=WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=3))
def coz(f):
    # PyAV'in yeni surumu faster-whisper ile uyumsuz; sesi ffmpeg ile coz
    ham = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], check=True, stdout=subprocess.PIPE).stdout
    return np.frombuffer(ham, np.int16).astype(np.float32) / 32768
def fmt(t): t = int(t); return f"{t//3600}:{t//60%60:02}:{t%60:02}"
bitti = set()
while len(bitti) < HEDEF:
    bekleyen = [f for f in sorted(SES.iterdir(), reverse=True) if f.suffix in (".webm", ".m4a", ".mp4", ".opus") and f.stem not in bitti]
    if not bekleyen: time.sleep(20); continue
    f = bekleyen[0]; hedef = OUT / f"{f.stem}.txt"; isaret = SES / f"{f.stem}.tamam"
    if isaret.exists(): bitti.add(f.stem); continue
    t0 = time.time()
    segs, info = p.transcribe(coz(f), language="en", batch_size=4, beam_size=1, vad_filter=True, initial_prompt=PROMPT)
    out, start, buf = [], None, []
    for s in segs:
        if start is None or s.start - start >= 60:
            if buf: out.append(f"[{fmt(start)}] " + " ".join(buf))
            start, buf = s.start, []
        buf.append(s.text.strip())
    if buf: out.append(f"[{fmt(start)}] " + " ".join(buf))
    hedef.write_text("\n".join(out) + "\n", encoding="utf-8"); isaret.touch(); bitti.add(f.stem)
    print(f.stem, "ses", fmt(info.duration), "konusma", fmt(info.duration_after_vad), "sure", fmt(time.time() - t0), "karakter", sum(map(len, out)), flush=True)
print("HEPSI BITTI", len(bitti))
