"""Kullanim: python3 kaydet.py VIDEO_ID < notlar
stdin: C bolumu maddeleri; istege bagli '---D---' satirindan sonra 'BOLUM| madde' (or. '7| ...', '5B| ...').
C'ye not ekler, D'ye tarih etiketiyle isler, B'de videoyu Okunanlar'a tasir, Durum satirini gunceller."""
import re, sys, pathlib
F = pathlib.Path(__file__).with_name("martin-luk-devam.md")
vid, raw = sys.argv[1], sys.stdin.read().strip()
s = F.read_text(encoding="utf-8")
c, _, d = raw.partition("---D---")
c = c.strip()
assert c, "bos not"
m = re.search(rf"^\| ([^|]+) \| ([^|]+) \| `{re.escape(vid)}` \|$", s, re.M)
assert m, "sirada yok: " + vid
tarih, baslik = m[1].strip(" *"), m[2].strip()
s = s.replace(m[0] + "\n", "", 1)
tam = f"| {tarih} | {baslik} | `{vid}` | Tam |\n"
# Okunanlar tablosu: ikinci tablonun ('Kanal disi') hemen oncesi
i = s.index("\nKanal dışı:")
s = s[:i] + tam + s[i:]
s = s.replace("\n# BÖLÜM D:", f"\n## {tarih}, {baslik} (`{vid}`), tam\n\n{c}\n\n---\n\n# BÖLÜM D:", 1).replace("\n---\n\n## " + tarih + ", ", "\n## " + tarih + ", ", 1)
for ln in d.strip().splitlines():
    if not ln.strip(): continue
    k, t = ln.split("|", 1); k = k.strip()
    di = s.index("# BÖLÜM D:")
    n, h = re.match(r"(\d+)([A-Z]?)", k).groups()
    a = re.search(rf"^## {n}\. .*$", s[di:], re.M); assert a, k
    a = di + a.start()
    if h:
        a += re.search(rf"^### {h}\. .*$", s[a:], re.M).start()
    e = re.search(r"^#{2,3} " if h else r"^## ", s[a + 5:], re.M)
    e = a + 5 + e.start() if e else len(s)
    body = s[a:e].rstrip()
    sep = "" 
    if body.endswith("---"): body, sep = body[:-3].rstrip(), "\n\n---"
    last = body.splitlines()[-1]
    nl = "\n" if last.startswith("- ") else "\n\n"
    s = s[:a] + body + nl + f"- {t.strip()} [{tarih}]" + sep + "\n\n" + s[e:]
q = s[s.index("## Sıradakiler"):s.index("# BÖLÜM C:")]
rows = re.findall(r"^\| ([^|]+) \| [^|]+ \| `([^`]+)` \|", q, re.M)
b = s[s.index("## Okunanlar"):s.index("Kanal dışı:")]
okunan = len(re.findall(r"\| Tam \|$", b, re.M)); kis = len(re.findall(r"\*\*Kısmen", b))
sira = f"**Sıradaki: {rows[0][0].strip(' *')} (`{rows[0][1]}`).**" if rows else "**Sırada video kalmadı.**"
s = re.sub(r"^\*\*Durum:\*\*.*$", lambda _: f"**Durum:** 117 videodan tam okunan: {okunan}, kısmen okunan: {kis}, kalan: {len(rows)}. {sira}", s, count=1, flags=re.M)
F.write_text(s, encoding="utf-8")
print(re.search(r"^\*\*Durum.*$", s, re.M)[0])
