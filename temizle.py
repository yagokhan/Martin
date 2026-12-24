"""Ham VTT -> zaman damgali duz metin. Tekrar eden satirlari atar, ~60 sn'lik paragraflara toplar."""
import re, pathlib
src, dst = pathlib.Path("transkript/ham"), pathlib.Path("transkript/temiz")
dst.mkdir(parents=True, exist_ok=True)
ses = {p.stem for p in pathlib.Path("transkript/ses").glob("*.tamam")}
for f in sorted(src.glob("*.vtt")):
    vid = f.name.split(".")[0]
    if vid in ses: continue  # yerel ses dokumu daha iyi
    if ".en." in f.name and list(src.glob(f"{vid}.en-orig.vtt")):
        continue
    out, last, t, start, buf = [], "", None, None, []
    for line in f.read_text(encoding="utf-8").splitlines():
        m = re.match(r"(\d+):(\d\d):(\d\d)\.\d+ -->", line)
        if m:
            t = int(m[1]) * 3600 + int(m[2]) * 60 + int(m[3]); continue
        line = re.sub(r"<[^>]+>", "", line).replace("&nbsp;", " ").replace("&gt;", ">").replace("&amp;", "&").strip()
        if t is None or not line or line == last:
            continue
        last = line
        line = re.sub(r"\[[^\]]*\]", "", line).strip()
        if not line:
            continue
        if start is None or t - start >= 60:
            if buf: out.append(f"[{start//3600}:{start//60%60:02}:{start%60:02}] " + " ".join(buf))
            start, buf = t, []
        buf.append(line)
    if buf: out.append(f"[{start//3600}:{start//60%60:02}:{start%60:02}] " + " ".join(buf))
    (dst / (vid + ".txt")).write_text("\n".join(out) + "\n", encoding="utf-8")
    print(vid, len(out), "paragraf", sum(map(len, out)), "karakter", "son:", out[-1][:9] if out else "-")
