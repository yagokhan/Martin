# Martin Luk projesi: devam dosyası

Son güncelleme: 24 Aralık 2026. Kanal: https://www.youtube.com/@martinlukkt

**Amaç:** Kanaldaki bütün videoların transkriptini eksiksiz okuyup Martin Luk'un trade stratejisini bu dosyada toplamak.

**Durum:** 117 videodan tam okunan: 117, kısmen okunan: 0, kalan: 0. **Sırada video kalmadı.**

- Bölüm A: nasıl devam edilecek
- Bölüm B: okuma günlüğü ve sıradaki videolar
- Bölüm C: okunan her videodan notlar, zaman damgalı
- Bölüm D: birleştirilmiş strateji

---

# BÖLÜM A: Nasıl devam edilecek

## A1. CLI'a verilecek ilk mesaj

> `martin-luk-devam.md` dosyasını oku ve Bölüm A'daki kurallara göre kaldığın yerden devam et. Her videodan sonra dosyayı kaydet, sonra sıradakine geç. Videoları atlama, okumadığını okundu diye işaretleme.

## A2. Kurulum ve transkriptleri indirme

**24 Aralık 2026'da denendi, çalışıyor.** Sistemdeki yt-dlp eskiyse proje içindeki sanal ortamı kullan; YouTube için `--js-runtimes node` gerekiyor.

```
python3 -m venv .venv && .venv/bin/pip install -U yt-dlp faster-whisper
```

Projedeki yardımcı betikler:
- `temizle.py`: VTT altyazısını ~60 saniyelik, zaman damgalı paragraflara çevirir (aşağıdaki ilk sürümün yerine geçer).
- `ses_yaz.py`: altyazısı olmayan videoların indirilmiş sesini yerelde yazıya döker (`transkript/ses/` → `transkript/temiz/`), kaldığı yerden devam eder. Bu metinlerde hisse adları daha sık hatalıdır.
- `kaydet.py VIDEO_ID`: notu Bölüm C'ye, yeni kuralı Bölüm D'ye yazar, Bölüm B'yi ve Durum satırını günceller. Kullanımı dosyanın başında.

Aşağıdaki `yt-dlp` komutlarını `.venv/bin/yt-dlp --js-runtimes node` ile çalıştır.

Tam video listesi (canlı yayınlar ve normal videolar ayrı sekmelerde):

```
yt-dlp --flat-playlist --print "%(id)s | %(title)s | %(duration_string)s" https://www.youtube.com/@martinlukkt/streams
yt-dlp --flat-playlist --print "%(id)s | %(title)s | %(duration_string)s" https://www.youtube.com/@martinlukkt/videos
```

Altyazılar, video indirmeden:

```
yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs "en-orig,en" --sub-format vtt --no-overwrites --ignore-errors --sleep-requests 2 --sleep-subtitles 5 -o "transkript/ham/%(upload_date)s_%(id)s.%(ext)s" https://www.youtube.com/@martinlukkt/streams
```

- Hız sınırı hatası (429) gelirse bir süre bekle, bekleme sürelerini artır, sonra aynı komutu yeniden çalıştır.
- İngilizce altyazısı çıkmayan video için `yt-dlp --list-subs <URL>` ile dillere bak. 27 Ekim yayınının otomatik altyazısında farklı dillerden karakterler vardı, benzer durum başka videolarda da olabilir.

Temizleme: aşağıdakini `temizle.py` olarak kaydedip `python temizle.py` ile çalıştır. Zaman damgalarını korur, tekrar eden satırları atar.

```python
import re, sys, pathlib
src, dst = pathlib.Path("transkript/ham"), pathlib.Path("transkript/temiz")
dst.mkdir(parents=True, exist_ok=True)
for f in sorted(src.glob("*.vtt")):
    out, last, t = [], "", ""
    for line in f.read_text(encoding="utf-8").splitlines():
        m = re.match(r"(\d+:\d\d:\d\d)\.\d+ -->", line)
        if m:
            t = m.group(1); continue
        line = re.sub(r"<[^>]+>", "", line).replace("&nbsp;", " ").strip()
        if not t or not line or line == last or re.fullmatch(r"\[[^\]]*\]", line):
            continue
        out.append(f"[{t}] {line}"); last = line
    (dst / (f.stem + ".txt")).write_text("\n".join(out), encoding="utf-8")
    print(f.stem, len(out), "satir")
```

## A3. Çalışma kuralları

0. **24 Aralık 2026: 117 videonun tamamı okundu.** Bundan sonra yalnız yeni yayınlar: listeyi A2'deki komutla yenile, Bölüm B'de olmayanları eskiden yeniye oku. Kurallar aynı.
1. İlk turun sırası (tamamlandı): 23 Ekim 2026'dan geriye, en eski yayına kadar. Sonra Kasım-Aralık 2026'da kalanlar (4 Kas, 3 Kas, 23 Ara) ve 30 Kasım'ın eksik kısmı.
2. Her transkripti **baştan sona** oku. Uzunsa parçalara böl, son satıra kadar geldiğini kontrol et.
3. Her videodan sonra sırayla: Bölüm C'ye not ekle, yeni veya çelişen bilgiyi Bölüm D'ye işle, Bölüm B'yi güncelle, üstteki Durum satırını düzelt, **kaydet**.
4. Notları kendi cümlelerinle ve zaman damgasıyla yaz. Transkripti kopyalama.
5. Eski notla çelişen bilgiyi silme. İkisini tarihiyle yaz, yöntemi zamanla değişiyor.
6. Yeni bir şey yoksa "yeni kural yok" yaz, yine de okundu işaretle.
7. Transkripti açılmayan videoyu "transkript yok" diye işaretle, uydurma.
8. Otomatik altyazı hataları: "cues/kills" = QQQ, "nine year / nonA / 9A" = 9 EMA, "anchor web / end of view / ENT web" = anchored VWAP, "Sam / Samis" = semis, "30 hour trade" = 30R, "shots" = shorts, "FCP / PCP / BCP" = VCP. Ticker'larda emin değilsen soru işareti koy.

**Özellikle aranacaklar:** Aralık 2025 düşüşü (gerçek zamanlı), Ocak 2026 altın ve gümüş short'u, Nisan-Mayıs 2026 long'ları, Ağustos 2026 hatası, Temmuz yarı iletken short'u, risk oranının %0,5'ten %0,3'e inişi, kısmi satış yaklaşımındaki değişim.

---

# BÖLÜM B: Okuma günlüğü

## Okunanlar

| Tarih | Başlık | ID | Durum |
|---|---|---|---|
| 2 Kas 2026 | DRAM fat finger | `CTHrTYHqZTw` | Tam |
| 28 Eki 2026 | SOXX short | `iMBI3ZcQ6sU` | Tam |
| 27 Eki 2026 | Strong bounce | `cxh5np47P9w` | Tam |
| 26 Eki 2026 | EWZ crash | `YXWBRbXQGBk` | Tam |
| 30 Kas 2026 | November recap | `QGPxe8TH27Y` | Tam |
| 23 Eki 2026 | A stream full of wisdoms from me and Clement (4:46:27) | `BTZ9bk3JVhA` | Tam |
| 22 Eki 2026 | Tango down (2:19:23) | `9pHwI23h-aI` | Tam |
| 20 Eki 2026 | Firing shorts (3:15:45) | `YPMzwyRIMhI` | Tam |
| 19 Eki 2026 | Hold still (1:38:20) | `3N_LunfjRC0` | Tam |
| 13 Eki 2026 | USO Long (1:37:06) | `WjkWNi-ASn8` | Tam |
| 12 Eki 2026 | Short updates (1:45:14) | `z_IxO8qskgs` | Tam |
| 21 Eyl 2026 | Long entries (1:46:54) | `2lJj3qrHkso` | Tam |
| 16 Eyl 2026 | FOMC special (1:58:04) | `qAbZe_GD42w` | Tam |
| 15 Eyl 2026 | Patience (1:18:46) | `E5h9Cam51OU` | Tam |
| 14 Eyl 2026 | Another gap (33:10) | `rrTaA0m7WxA` | Tam |
| 10 Eyl 2026 | Waiting for memory shorts (1:18:50) | `y5Cx9UfXgqs` | Tam |
| 8 Eyl 2026 | NO TRADE TODAY (1:10:09) | `asj4AsRSafk` | Tam |
| 3 Eyl 2026 | Semi undercut and rally (1:45:56) | `x_29NiEqP8s` | Tam |
| 2 Eyl 2026 | Getting too bearish (1:53:20) | `SaofxooZc8Q` | Tam |
| 31 Ağu 2026 | Memory shorts (2:00:49) | `ECvUYIDbscQ` | Tam |
| 28 Ağu 2026 | Loading up shorts (3:04:39) | `ufN4u_ncWZg` | Tam |
| 27 Ağu 2026 | Long softwares short semis (3:02:20) | `5ACCeRUiR2k` | Tam |
| 25 Ağu 2026 | C game (1:56:16) | `WjAbgRQCHZ8` | Tam |
| 21 Ağu 2026 | Reset (1:34:54) | `72SNbrYCpuA` | Tam |
| 17 Ağu 2026 | Missed ONDS (1:49:30) | `28slvAelnSc` | Tam |
| 13 Ağu 2026 | CBRS gap down (1:34:54) | `_GDlFxwuZXE` | Tam |
| 12 Ağu 2026 | Overexposure (2:14:40) | `1fkRKvTZJ8s` | Tam |
| 10 Ağu 2026 | Dot-com bubble charts (2:47:20) | `AntPf0JXhbw` | Tam |
| 6 Ağu 2026 | Don’t worry be happy (1:51:00) | `DZNRjMvhFUw` | Tam |
| 5 Ağu 2026 | Pushing at the wrong time (2:22:39) | `K5bjqj9GBUE` | Tam |
| 4 Ağu 2026 | Lockout rally again (2:04:33) | `z73SOenHQQA` | Tam |
| 3 Ağu 2026 | Don’t buy family size chips (1:40:21) | `Flrm2Y_qB_M` | Tam |
| 28 Tem 2026 | Locking in profits (2:10:02) | `fGPCqWLQ-Qk` | Tam |
| 27 Tem 2026 | TACO again (2:23:44) | `oXZRlT1bh1k` | Tam |
| 24 Tem 2026 | Verify with the market (1:57:57) | `Oac266pBZMY` | Tam |
| 23 Tem 2026 | Many losses at the open (2:22:59) | `0AZFeoV6ikY` | Tam |
| 22 Tem 2026 | Study the charts (2:57:39) | `OTJ1GjZ8rAc` | Tam |
| 15 Tem 2026 | SKHY short and many takeaways (2:23:00) | `BRht1eWBAIY` | Tam |
| 14 Tem 2026 | Software strength and semi weakness (2:01:28) | `3ELOuIvRims` | Tam |
| 13 Tem 2026 | Declining breadth (2:37:15) | `F_Xw70m9jeA` | Tam |
| 2 Tem 2026 | Semis breakdown (1:38:53) | `r2MFu0mC6jI` | Tam |
| 1 Tem 2026 | Clean (33:05) | `bKkGWr8uCgE` | Tam |
| 26 Haz 2026 | Go big or stopped out (1:36:54) | `mbNrtjYog_U` | Tam |
| 25 Haz 2026 | Buying into the weekly 9 (2:06:05) | `OBQEWy8PAck` | Tam |
| 24 Haz 2026 | Flawed plan with perfect execution (2:37:06) | `tx321OQ8iD0` | Tam |
| 23 Haz 2026 | Don't panic (2:11:15) | `Z2PyXDLCRaM` | Tam |
| 22 Haz 2026 | Weekend scan (1:59:13) | `Q1Deuj_Rkso` | Tam |
| 12 Haz 2026 | Shopping spree (1:37:19) | `HnKJ8ZCARwE` | Tam |
| 10 Haz 2026 | Too volatile (1:23:02) | `E24lil89pj8` | Tam |
| 5 Haz 2026 | Holiday time (1:21:56) | `4anepWcpjKw` | Tam |
| 4 Haz 2026 | Reducing exposure (1:03:02) | `95WOMXyL0aU` | Tam |
| 2 Haz 2026 | Sizing up (1:54:30) | `HM79DK83psE` | Tam |
| 1 Haz 2026 | Too early to short (1:13:38) | `NEKGnleAErc` | Tam |
| 28 May 2026 | Another up day (1:57:34) | `KIConi96jLo` | Tam |
| 26 May 2026 | Chasing the gap-up (2:23:33) | `yvaMXQfOEWI` | Tam |
| 22 May 2026 | Be open-minded and curious (1:03:37) | `tbiHNd4CNRk` | Tam |
| 21 May 2026 | Kristjan influence (2:14:38) | `-5l8H8TBF5s` | Tam |
| 20 May 2026 | Aggressive exposure (2:18:20) | `603RKPXwd3Y` | Tam |
| 12 May 2026 | Finally (1:55:22) | `RA5jmPfRk8k` | Tam |
| 11 May 2026 | Free money market (2:10:21) | `NhlSoNsb5vg` | Tam |
| 8 May 2026 | Not euphoric enough (2:02:35) | `HbBRhvwW6tM` | Tam |
| 5 May 2026 | Back on margin and many yapping (2:14:03) | `cu2qxjXIfPc` | Tam |
| 29 Nis 2026 | No trade (1:17:26) | `vN8yKUoA7gs` | Tam |
| 28 Nis 2026 | Dip buys not working (2:26:42) | `p59drmcumy4` | Tam |
| 27 Nis 2026 | Short term extension and oil strength (1:25:26) | `297D7gVsLY4` | Tam |
| 23 Nis 2026 | Halted (1:47:07) | `ooGFDI2AZ0M` | Tam |
| 22 Nis 2026 | Manchester is green (1:31:45) | `70HSadiCjPw` | Tam |
| 21 Nis 2026 | CAR absolute cinema (2:00:58) | `px4qapfqQ9E` | Tam |
| 15 Nis 2026 | Sit-out power (involuntary) (1:54:38) | `6jYbU2k6gBc` | Tam |
| 14 Nis 2026 | Selling into strength (1:35:39) | `auNHhMtknWw` | Tam |
| 9 Nis 2026 | Premarket routine (2:07:53) | `4Kt7AtQ4Dto` | Tam |
| 8 Nis 2026 | Huge gap-up and CAR short (1:55:53) | `oxkdLQZoef0` | Tam |
| 7 Nis 2026 | WTI potential double top (1:56:01) | `wTbuVPT4hc0` | Tam |
| 6 Nis 2026 | Cryptos quietly setting up (1:50:05) | `SRbfFeUeWeY` | Tam |
| 1 Nis 2026 | A lot of talking (1:52:13) | `bhc3JMtKB9Q` | Tam |
| 21 Eki 2026 | I missed (2:07:57) | `D6QDpPb2Pvg` | Tam |
| 13 Mar 2026 | No panic yet (1:20:21) | `0bvjF-T_3UE` | Tam |
| 12 Mar 2026 | Watchlist rules, AVWAP, GLD SLV shorts and more (1:59:34) | `ZBJU2uGgrg0` | Tam |
| 5 Mar 2026 | Should have skipped the first 15mins (1:31:33) | `WwGjyp-XC4I` | Tam |
| 4 Mar 2026 | GLD SLV pullback short (1:34:34) | `OaX6WjZhFaw` | Tam |
| 3 Mar 2026 | No idea (1:20:32) | `XKO5J22-_O8` | Tam |
| 2 Mar 2026 | Memory shorts (1:42:49) | `f2cY0ph_0FE` | Tam |
| 27 Şub 2026 | IWM weakness (2:06:53) | `e0nRvaK2uUg` | Tam |
| 26 Şub 2026 | Chop chop chop (1:31:16) | `2TKdfQC8V2M` | Tam |
| 23 Şub 2026 | No trade (1:00:10) | `J7kSj5ah2wQ` | Tam |
| 18 Şub 2026 | Wait for the close (1:15:12) | `wiyv0ISHiHk` | Tam |
| 13 Şub 2026 | 2 cents (2:50:41) | `gpNtx3ZOZ-w` | Tam |
| 11 Şub 2026 | Watchlists (2:00:58) | `h9QSoeXx7eM` | Tam |
| 5 Şub 2026 | SNDK LoD (1:37:46) | `4i0leXxP5zk` | Tam |
| 30 Oca 2026 | Once in a decade (1:33:18) | `aSOA8pW_GHc` | Tam |
| 20 Oca 2026 | Buy pullbacks and Greenland (1:56:06) | `VZnilD2O7N4` | Tam |
| 9 Oca 2026 | AEVA $30 (1:29:08) | `t8DxEdoPhXE` | Tam |
| 8 Oca 2026 | IWM outperformance (1:22:14) | `_ko_4ity85A` | Tam |
| 7 Oca 2026 | 26% Dec drawdown (1:55:37) | `IgiOMLGVD_A` | Tam |
| 15 Ara 2025 | Short the bounce (1:23:43) | `YDDP_Wswt_Q` | Tam |
| 12 Ara 2025 | Panic sell (1:42:27) | `BSfQZcij4yo` | Tam |
| 2 Ara 2025 | Waiting (1:43:47) | `uN-4AR4OKYU` | Tam |
| 25 Kas 2025 | Oct trades (1:13:03) | `56ECvN_79n0` | Tam |
| 4 Kas 2026 | Flipped long (1:04:15) | `NUT6d6Hvbmw` | Tam |
| 3 Kas 2026 | Adding shorts again (2:35:48) | `enPWrvGoE60` | Tam |
| 23 Ara 2026 | EP117 (1:57:31) | `g42IpMGXQtA` | Tam |
| 17 Eyl 2026 | LOCKED IN (2:41:46) | `soTk48wKouE` | Tam |
| 11 Eyl 2026 | Continuing chop (1:47:35) | `I8QnaZwg7Qw` | Tam |
| 4 Eyl 2026 | Wrong time (2:13:21) | `ghIBr65FY_I` | Tam |
| 26 Ağu 2026 | Too early on cyber longs (1:57:09) | `EhTGyU44w9M` | Tam |
| 24 Ağu 2026 | Not gaining much traction (1:45:11) | `G3oc-Dv6Izs` | Tam |
| 18 Ağu 2026 | Negative expectation breaker (1:39:12) | `DaHgSqj8AWA` | Tam |
| 7 Ağu 2026 | 350% long (2:02:19) | `oaftA_3Hsu4` | Tam |
| 6 Mar 2026 | QBTS stop setting (1:13:22) | `0txFOZX96Hg` | Tam |
| 29 Tem 2026 | Bleeding slowly (3:10:28) | `xZ5LigAsWec` | Tam |
| 21 Oca 2026 | Almost there (59:10) | `f6w0PgDU8Rk` | Tam |
| 11 Ara 2025 | Skip (1:18:28) | `5bvxZzfFS3Q` | Tam |
| 17 Kas 2025 | One more try (2:18:37) | `j-aVxAC5bWo` | Tam |
| 14 Kas 2025 | Chilling (1:32:34) | `LcGmyo5ASt4` | Tam |
| 3 Ara 2025 | HOOD (1:27:11) | `DkTMrA2_9Ts` | Tam |
| 13 Kas 2025 | Pullback short (2:08:09) | `FZkEYHznIKM` | Tam |
| 12 Kas 2025 | My first stream (1:45:40) | `7NKlKaRIW9g` | Tam |

Kanal dışı: TraderLion röportajı, 20 Ara 2026 (`-XRflzsd2H0`, 3:40:36). Transkripti 24 Aralık 2026'da baştan sona okundu; 117 videoluk sayıma dahil değil.

## Sıradakiler

Tam liste 24 Aralık 2026'da yt-dlp ile çıkarıldı (115 canlı yayın + 2 video = 117).

| Tarih | Başlık | ID |
|---|---|---|

---

# BÖLÜM C: Video notları

## 2 Kas 2026, DRAM fat finger (`CTHrTYHqZTw`), tam

- [5:08] Her hafta sonu lider taraması: aylık performansa göre sıralar, baştan sona geçmesi yaklaşık 10 dk.
- [21:15] Yarı iletken ETF short'u: çarşamba denemeleri stop oldu, plan değişmedi. Üç gün art arda yukarı gap'le düşen EMA'lara gelinmişti.
- [23:43] Aşağı gap'le günlük 9 EMA'ya inen fiyatı shortlamadı, orası olası destek. Gap'in kapanmasını bekledi.
- [25:03] İlk saat ekran başında değildi. Döndüğünde düşen saatlik 9 EMA ve gap direncinde 15 dk'lık mumda, kapanışı beklemeden girdi.
- [33:53] GOOGL parabolik long'u için bir kırmızı hafta daha ve haftalık 150 EMA'yı istiyor. Endeksin de uzamış olması gerek.
- [42:20] Ayı görüşünün nedenleri: genişliğin bozulması, yarı iletkenlerin iki ayda ~%100 yükselişi, SNDK'nın ~%8.000'i, liderlerin önden kırılması.
- [46:37] Kasım 2025 sonundaki sıçramayı kaçırınca FOMO ile kötü işlemler yapmış.
- [49:54] Cuma: COIN short'unu eski dibin hafif üstünde, yarı iletken ve bellek short'larının üçte birini kapattı.
- [53:38] Short'u uzun taşımıyor: endeks haftalık 50 EMA üzerinde. Uzun taşımaya uygun zaman 50 EMA'nın altı.
- [57:29] Algoritmik trade hakkında bilgisi olmadığını söylüyor.
- [1:00:26] DRAM: alış stop'u yerine satış stop'u girdi, pozisyon kapanacağına ikiye katlandı. Lehine gap geldi. Ters gap'te toplam ~%5 kayıp olabilirdi.
- [1:07:03] Stop'u girişten ayrı emir olarak giriyor, kısayol yok.
- [1:12:10] Gümüş short'unda %15 kısmi kâr. Ocak'ta altını planladığı 50 EMA yerine 21'de kapatmış, fiyat 50'nin de altına inmiş.
- [1:22:01] Short'u zayıflıkta kapatır. Long'ların yaklaşık yarısını EMA kırılımı beklemeden güce satar, bunu geliştirmek istiyor.
- [1:38:59] Güce satma nedeni: düşüşü sınırlamak ve düşüşte intikam işlemine yatkınlığı.
- [1:45:17] Hesap %50 büyürse riski en fazla ~%25 artırır.
- [2:05:25] Seçim gibi olayları zamanın %99'unda dikkate almaz.

## 28 Eki 2026, SOXX short (`iMBI3ZcQ6sU`), tam

- [7:11] Önceki gün UVXY, SNDK ve GEV'i güç ve bilanço riski nedeniyle azaltmış.
- [26:20] SOXX short gerekçesi: AVWAP, düşüş trendi, kapanmamış gap, çok günlük sıçrama, haftalık EMA'lar ve piyasa.
- [31:56] Pazartesi short'u erken, salı makul, çarşamba en iyisi. Haftalık dirençle çakıştığı gün bekleneni.
- [37:28] Girer girmez pişman olmanın kökü kovalama. Çözüm: geri çekilmeyi beklemek.
- [40:40] FOMC günü stratejisi: yalnızca stop.
- [49:04] Tek ekran, TradingView; dolar hacmi, piyasa değeri, ADR, günün dibine uzaklık, dört EMA.
- [53:31] Korkuyla erken satmanın nedeni: ödevi yapmamak veya fazla risk.
- [55:46] Kaldıraçlı ETF için günde ~100M $ hacim arıyor.
- [57:41] Short stop'u günün tepesi, ~%1, bazen %0,5. O kadar darsa risk %0,1-0,2.
- [1:01:22] %1 stop'ta riski %0,2-0,25.
- [1:02:36] Stop sonrası 5 dk'lık kırılımda yeniden girdi.
- [1:05:16] SpaceX short'unda Ağustos sonundan beri ~10 ardışık kayıp.
- [1:08:47] Fırsatlar 2-3 günlük pencerelerde. O sırada pozisyon kurup sonra yalnızca yönetmek istiyor.
- [1:12:56] Short'ları tutma nedeni: hiçbiri düşen 9 EMA'yı aşmadı.
- [1:16:32] Bir yukarı bir aşağı giden piyasaya çözümü yok. Öz sermaye eğrisi bozulunca küçülüyor.
- [1:17:58] Dolar hacmi filtresini 100M $ yapmayı düşünüyor. Bazı biyoteknolojileri ve satın alma hisselerini eliyor.
- [1:20:32] Tarama yalnızca evreni daraltır. Grafikleri elle geçmek örüntü tanımayı geliştirir.
- [1:22:44] Basit EMA geri çekilme kuralı her gün çok aday verir, hepsi kârlı mı bilmiyor.

## 27 Eki 2026, Strong bounce (`cxh5np47P9w`), tam

- [6:25] Short yükü yüksek olduğundan dirence rağmen eklemedi.
- [11:06] Kârının çoğu işlemlerin ~%5-10'undan. Hiç işlem yapmadan beklemeyi denemek istiyor ama piyasadan geri bildirim almaya ihtiyaç duyuyor.
- [25:57] Pozisyon ekleme için kuralı yok. İyi girişler birkaç dakika içinde geliyor, hepsini alamıyor. İlki tutmazsa ikincisini genelde almıyor.
- [32:28] Üç endeks ve yarı iletken ETF'si aynı anda düşen EMA'da: short için iyi gün.
- [37:59] Girişte hacme bakmaz. Hacim parabolik işlemlerde önemli.
- [44:33] Günlük grafik öncelikli.
- [51:36] Büyük trend içindeki küçük ters hareketi işlemek, çok emekle az kazanç.
- [55:29] Parabolik koşudan sonraki dağıtım mumu: AVWAP'ı hafif aşmasını bekler.
- [1:02:18] Saatlik 9 EMA'dan short daha düşük isabetli, günlük 9/21'de yeniden girmeye hazır ol.
- [1:06:27] Bazen EMA kapanışını beklemeden tamamını güce satar. Beş long'dan üçünü satıp en güçlü ikisini taşımayı deniyor.

## 26 Eki 2026, EWZ crash (`YXWBRbXQGBk`), tam

- [7:46] 2021'de EHang'ı stop emri koymadan aldı, %30-50 kârdayken bir günde ~%60 düştü. Çin hissesi işlemeyi bıraktı.
- [10:24] UVXY'den çıkış koşulu: QQQ'nun saatlik 21 EMA üzerinde kapanması.
- [17:07] USO long'unda yükselişin hızlanmasını istemiyor, tepe riski artar.
- [20:41] Bilançoya 5 gün kala girmez (~%95). Taşıyacaksa son ~5 bilançonun gap'ine bakar. COIN için %5'ten fazla, hatta %7-8 tampon.
- [27:20] MU: kırılımdan sonra günlük 9 EMA'ya ilk sıçrama, iyi short.
- [32:03] COIN günlük EMA'ya değmeden shortlandı, çünkü grubun geri kalanı dirençteydi. MSTR'yi göreceli zayıf olmadığı için seçmedi.
- [35:59] Uzamış ismi shortlamak kovalamadır; kazandırırsa kötü alışkanlığı pekiştirir.
- [38:55] Zayıf sektörde güçlü ismi mi zayıfı mı shortlamak: isabet farkı görmüyor, emin değil.
- [44:24] Sektör ve piyasayla uyumlu hareket eden hisseyi işlemek daha kolay.
- [48:00] EMA'ların yakın olması short için şart değil, ama hissenin uzamadığını gösterir.
- [48:54] Aynı anda long ve short yapıyor ama iyi olmadığını söylüyor, tek yönü tercih ediyor.
- [1:11:27] Zayıf isimler varken güçlü sektörü shortlamaz.

## 30 Kas 2026, November recap (`QGPxe8TH27Y`), tam

- [18:17] Geçen Aralık'taki %26'lık düşüş nedeniyle bu Aralık daha dikkatli.
- [19:32] QQQ'nun ~%6 düştüğü gün ortalamaya dönüş long'ları başarısız. Kapanış zayıf olduğundan %3-5'lik gecelik riski almadı.
- [23:03] Stop olduktan hemen sonra, düşen 21/150 EMA'ya sıçramada yeniden short.
- [24:17] SNDK short'u QQQ, SPY, bellek ve yarı iletken ETF'leri dirençteyken açıldı.
- [29:48] SNDK: ilk gün %15, kalanı sonra.
- [55:50] Sıçramada hacme bakmıyor.
- [11:58] SNDK long'unu kapattı, "ANT" (?) long'unun dörtte birini sattı; bu seviyede yeni short'a ilgisi yok.
- [13:59] Dip olduğunu söylemek için breadth genişlemesi ve ezilen hisselerde güçlü toparlanma ister; çoğu eski lider hâlâ düşen haftalık 9'un altında.
- [27:48] DRAM ETF short'u: düşen 9 + boş gap + önceki dipler. [28:50] Dipte kapatamadı; cuma gün ortasında aşırı uzama ve tepki korkusuyla düşüşe kapattı, kalan hareketi kaçırdı. [31:56] Pazartesi sıçramasında yeniden short açmadı; SNDK sonraki üç günde ~%30 düştü.
- [34:09] Geçen Aralık'ın dersi: iyi yılı kötü ayla bitirmemek için yavaşladı; planı pullback short'tan ortalamaya dönüş long'una kaydırdı.
- [36:15]-[42:38] **Çarşamba (25 Kas) dip alımının gerekçeleri, üst üste:** önceki dip + Nisan 2025 dibinden AVWAP; IWM göreceli güçlü (breadth işareti sayıyor); QQQ boş gap dolumu; yarı iletken ETF'i boş gap + haftalık 150 EMA; SNDK düşen 9'un ~%30 altında.
- [43:44] SOXL ilk deneme stop. [46:28] İkinci giriş: sahte kırılım (Wyckoff spring) sonrası güçlü 1 dk mumun 9 EMA üstü kapanışı. Düşmeye devam etseydi yine denerdi.
- [48:31] TSLA long: AVWAP'ı ve EMA'ları kaybetse de hemen geri alıyor; QQQ cuma mumunun dibinde açılırken TSLA tepesinde açıldı. Haftalık çok yıllık taban.
- [59:50] QQQ 50/150'ye dönünce short'a bakar ama önce daha uzun taban/konsolidasyon ister; panik satışından bir hafta sonra short açmaz.
- [1:02:44] Çalışma: kod/YZ yok; haftalıktan başla, anlamlı trendleri bul, her birinde en dar stop'lu girişi ve onu destekleyen ortak etkenleri ara.
- [1:08:18] SOXL ve SNDK karşı trend long'larını kapattı: DRAM ETF'i 21 EMA'ya, SOXX boş gap'e geldi. Karşı trend long'u short gibi yönetir, güce satar. [1:10:19] Alternatif: 1/3-1/4 satıp kalanı 21'e taşımak.
- [1:13:06] "ANT" (?) için kalan stop saatlik 9 / AVWAP'ın hemen altı.
- [1:16:17] Olası senaryo 2015-16 gibi uzun yatay. TSLA'yı günlük 9, belki 21 ile izleyecek.

## 23 Eki 2026, A stream full of wisdoms from me and Clement (4:46:27) (`BTZ9bk3JVhA`), tam

- [9:44] Birçok hissede düşüşün "birinci, hatta sıfırıncı günü" olduğunu düşünüyor; devamının hemen geleceğinin garantisi olmadığını da ekliyor.
- [12:32] 2026'da her düşüş alınmış, panik uzun süredir gelmemiş. Trend uzadıkça "düşüşü al"ın çalışma ihtimali azalıyor.
- [18:53] Sıçrama gelirse bir numaralı short hedefi SpaceX (haftalıkta üç felaket mum). [52:22] Temmuz'da aynı yerde shortlayıp ertesi gün stop olmuş, düşüş asıl o gün başlamış.
- [40:37] "Hâlâ short için agresif olunur mu?" sorusuna: kendi planın olmalı, beni takip etme. Çok geç mi diye soruyorsan senin için geçtir.
- [48:31] Kaldıraçlı ETF ile short, bileşik etki nedeniyle matematiksel olarak daha iyi; ama ETF'nin likiditesi ve fiyatının çok düşük olmaması şart. İkisini de kullanıyor.
- [54:56] UVXY'yi ters endeks ETF'sine yalnızca **hızlı satış** beklediğinde tercih ediyor. Yavaş, sıçramalı düşüşte ters ETF daha iyi. Gerekçe: SPY hâlâ tepede, QQQ ve IWM zayıflamış, yani aşağıda geniş boşluk var. En iyi UVXY girişi yükselen 9/21'e geri çekilme.
- [1:00:23] UVXY hızlı devam gelmezse testere yapıyor; çok zarar yazmış, ne yaptığını bilmeyene önermiyor.
- [1:02:16] COIN short'u, 5 dk mum kırılımı. Bitcoin, Ethereum ve diğerleri hep birlikte düşen EMA'lara sıçramıştı. MSTR'yi de isterdi ama tek temada fazla yük olurdu.
- [1:07:47] Her 5 dk kırılımını shortlamak işe yaramaz. En iyi gün içi girişi bulmanın yolu, iyi günlük girişlerin gün içi grafiğini tek tek elle incelemek.
- [1:11:55] Zayıf piyasada güçlü temayı (siber) long işlemek tarzı değil, incelememiş; hatırladığı tek örnek 2022 enerji.
- [1:22:57] Bugün düşüş gelmezse pazartesi yukarı gap ile gap direnci + düşen 9 EMA iyi short olur.
- [1:24:44] İlk röportajdaki yüksek ADR tercihinden likiditeye kaymış: hesap büyüdü, ayrıca deneyimine göre likit hisseler daha iyi işlem veriyor.
- [1:42:57] Genişlik ölçüsü: üç izleme listesindeki isim sayıları. Listedekilerin hepsi bir dönemin lideri; zayıfladıkça lider → vasat → zayıf listesine iniyor. RSP'ye ara sıra bakar, karar dayanağı değil.
- [1:53:25] Hazır göstergeleri (chandelier exit) grafikte tek tek denetleyip çoğu sinyalin zararına al-sat olduğunu gösteriyor: ilk bakışta harika görünen şeyi doğrula.
- [2:01:35] Girişlerin çoğu ilk 1-2 saatte; SNDK short'u gibi gün ortası girişler azınlıkta.
- [2:06:29] Öz sermaye tepesinden sonra gevşeyip %5-10 geri veriyor. Clement'le buldukları çözüm: her zirvede ~%5'i çekip harcamak, "sahte düşüş" yaratmak. Para değil alışkanlık meselesi.
- [2:13:26] Yeniden giriş: SNDK'da gün içinde 4 deneme. İlk ikisi iyi değildi; tutan giriş QQQ'nun 50 EMA + kapanmamış gap'e sıçramasına dayanıyordu. Sayı sınırı yok, her denemeyi bağımsız işlem sayıyor. Günün sonuna doğru gap riski nedeniyle denemiyor.
- [2:19:33] Aşırı yeniden girişi önlemenin en iyi yolu yalnızca günlük seviyelerden işlem yapmak; SNDK'yı bu açıdan olumsuz örnek sayıyor.
- [2:23:53] Öğrenme sırası: başta dışarıdan bilgi, sonra içeriye, kendi hatalarına dönmek. B ve C oyunlarını düzeltmek A'yı A+ yapmaktan değerli. [2:30:05] Zayıf yönlere güçlü yönlerden biraz fazla emek; yalnız güçlü yönlere çalışsa "patla-bat" trader'ı kalırmış.
- [2:35:19] Kapanışta işlem yapmayı sevmiyor. Ekrana az bakan biri için: ilk 1-1,5 saatte gir, stop ve kâr için limit emri koy, bırak.
- [2:37:55] Grafik çalışması: önce büyük trendler (yukarı ve aşağı), "en dar ve net riskle nereden girilirdi" sorusu; sonra dalgalı piyasa örnekleri.
- [2:46:28] Günlük: ilk ~2,5 yıl her işleme giriş ve çıkış notu, haftalık/günlük piyasa planı. Sonra bırakmış; bugün yalnız Excel kaydı, büyük kazanç ve uzun düşüşlerde derin inceleme. YZ'den özet değil, soru ve yönlendirme istemeyi öneriyor.
- [3:00:45] Hesap çok büyürse girişi yarım pozisyonlara bölmeyi (~%0,1 risk) ve çeşitlendirmeyi düşünüyor.
- [3:07:09] USO long'unda: haber değil 9 EMA takibi. Ne kadar çok bilirsen o kadar kötü trade edebilirsin.
- [3:09:34] BE'yi shortlamaz: ortada, dirençten uzak; daha iyi adaylar var.
- [3:12:28] Etkilendikleri: Minervini (VCP, düşüş yönetimi), Brian Shannon (AVWAP), Kristjan. Geri çekilme girişini Vincent Desiano'nun "break and retest" yayınlarından öğrenmiş.
- [3:29:16] Saatlik 9 EMA üstünde kapanış olursa yeni işlem yok; daha da yükselirse hafta sonu öncesi bir kısım short'u kapatır.
- [3:53:07] En çok yayın yaptığı testere dönemleri (Ağustos sonu - Eylül başı) en kötü işlediği dönemler.
- [4:10:37] SpaceX short'u (kaldıraçlı ETF): saatlik 9 EMA + gap gününden AVWAP; endeksler de saatlik 9 EMA'da. Bir kez stop, sonra 5 dk kırılımında yeniden giriş.
- [4:01:56] QQQ aşağı yönde biraz uzamıştı, saatlik grafiğe fazla odaklandığını kendisi de kabul ediyor; pazartesi yukarı gap daha iyi giriş olurdu.
- [4:27:19] Sert çöküş sonrası (MRNA) çıkış: saatlik 9 EMA + 150'ye sıçramada saatlik mum kırılımında sat, ya da stop'u günlük 50 EMA altına / dip altına koy.
- [4:33:13] ~%1'lik stop makul; %0,5 gibi çok dar stop biraz genişletilebilir. Asıl önemli olan silkelendikten sonra yeniden girebilmek.
- [4:36:13] CRWD örneği: teknik olarak temiz short (düşen 9/21'e sıçrama) ama başarısız. Hipotezi: sektör güçlüydü ve ret haftalık 9 EMA'nın üstünde oldu. Başarısız temiz kurulumları incelemek tuzakları öğretir.

## 22 Eki 2026, Tango down (2:19:23) (`9pHwI23h-aI`), tam

- [4:43] Short'ta olmasına rağmen piyasayı zor buluyor. [5:44] Dünkü ilk birkaç işlemin kaçınılabilir olduğunu söylüyor: QQQ henüz dirençte değildi. İyi giriş, QQQ düşen 9 ve 50 EMA'ya değince geldi.
- [6:44] Fazla yüklüydü: yukarı gap gelse hesapta %5'ten fazla kayıp olurdu.
- [24:55] Kendi hatası: 2 günlük sıçramada başlamış, 3 günlük sıçramayı ve 9 EMA'yı beklemeliydi. Orada gap, haftalık 9 EMA ve düzleşen 50 EMA çakışıyordu. Girişte %0,6-0,7'lik fark bile çok önemli.
- [18:38] IGV sığınak gibi güçlü, ama piyasa iyice bozulursa devamına güvenmiyor.
- [22:28] Bitcoin/Ethereum haftalık 21 EMA'yı kaybederse önceki dibin de kırılma olasılığı yüksek. Long için daha derin geri çekilme beklenmeli.
- [28:02] Altın/gümüş yeni short'u: aylık yatay bant içinde, birbirine yaklaşan EMA'ların yanında giriş. Kırılıp uzadıktan sonra shortlamaktansa bant içinde girmeyi tercih ediyor. Gümüşü "zayıf altın" olarak görüyor.
- [31:35] MU'yu burada shortlamaz: zaten yeterli short yükü var; yükü az olsaydı düşünebilirdi.
- [35:21] USO'yu ters dönüş gününde satmak üzereydi, 9 EMA altında kapanışı bekledi; pozisyon korundu.
- [37:59] Yalnız düşen 21 EMA'dan short, yalnız 9 EMA'dan short'tan daha isabetli. 9 EMA'nın 50 EMA, eski dip/tepe veya AVWAP ile çakışması farkı kapatır.
- [39:01] GEV/benzeri short gerekçesi: çok uzun yükselişten sonra tüm EMA'ların altında, alçalan tepe-dipli zayıf taban ("evre 3'ten 4'e").
- [41:02] 9'u mu 21'i mi bekleyeceğini kurala dökemiyor. İkna düzeyi yüksekse riski kabul edip giriyor; tereddütteyse girmeyip birkaç gün sonra sonucu inceliyor.
- [45:58] Mantığı: trend en küçük zaman diliminde başlar (1 dk → 15 dk → saatlik → günlük). Gün içi mum kırılımını bu yüzden tetik sayıyor. Kristjan'ın açılış aralığı girişinden uyarlama.
- [47:00] Hiç kurs veya abonelik almamış, yalnız kitap okumuş. Stil oturunca genişten derine geçiş: yeni bilgi değil hata düzeltme.
- [55:53] Piyasa öncesi fiyatlarını EMA hesabına katmıyor; ilgi duyabileceğini söylüyor.
- [59:32] DUST'ta salı stop olmuş: 21 ve düz 150 EMA'da temiz girişti.
- [1:00:35] 3x ETF ve tamponsuz yük: riskin çoğu trader'dan yüksek olduğunu kabul ediyor, "belki sadece hayatta kalan şanslı kişiyim", kopyalamayın.
- [1:07:55] Kinfo'ya hesap bağlamış: 2026 isabeti ~%20 (2025'ten de düşük), kazanç yaklaşık 4 milyon (altyazı bozuk, para birimi net değil).
- [1:17:44] Dönüm noktası: %100+ giden bir kırılım işlemi (altyazıda "final", muhtemelen CVNA?). [1:23:47] 1,5-2 yıllık düşüşten Mayıs kırılımlarıyla çıkmış.
- [1:26:48] Elle Excel günlüğünün en büyük yararı aşırı işlemi cezalandırması: girilecek satır çoksa insan kendine kızar.
- [1:28:05] Küçük hesapta büyük boyutu önermiyor: performansı artırmaz, yalnız varyansı büyütür. Küçük hesabı 100M $'lık portföy gibi yönet.
- [1:34:27] %0,5 stop'ta bile pozisyon ~%20-25 (ADR'si %4-5'ten yüksek isimlerde); o işlemde risk %0,1-0,15'e iner. Neden: gap riski.
- [1:41:52] Yön görüşünün kaynağı: evrenindeki hisselerin çoğunun EMA altında ve alçalan tepe-dip yapması + liderlerin (SNDK ~%7.000-8.000) aşırı koşusu.
- [1:51:42] Normalde 12:30-13:00'e (NY) kadar ekranda; trend günlerinde daha uzun. Hazırlık: uyanınca ~1 saat liste/tarama + açılıştan önce 30 dk piyasa öncesi.
- [2:06:41] SNDK gün içi incelemesi: 5 dk kırılımı tek başına yeterli değil. En temiz giriş, fiyat 5 dk 9 EMA'nın altında kapandıktan sonra düşen 9'a sıçrayıp kırıldığında; bütün zaman dilimlerinde EMA'lar aşağı eğimli.
- [2:14:05] Tuzak kalıbı: 9<21<50 dizilimi, konsolidasyon yok, geniş mumlar, EMA'ları aşan ani sıçrama. Kırılım gibi görünür ama çoğu zaman en iyi short'tur.

## 20 Eki 2026, Firing shorts (3:15:45) (`YPMzwyRIMhI`), tam

- [5:18] Piyasa öncesinde biraz gümüş shortlamış: 4 saatlik/saatlik EMA'lar bir araya gelmiş, saatlik 9 altında kapanış + kırılım + sıçrama. Stop 4 saatlik mumun tepesi. Günlük 9 EMA'ya hâlâ mesafe vardı, "biraz fazla agresif". Stop olursa düşen günlük 9'da yeniden deneyecek.
- [7:19] SPY tepenin yalnız ~%2 altında, aşağıda boşluk var. QQQ ise 9 EMA'dan biraz uzamış.
- [1:03:31] Yeterince sabırlı olmadığı için piyasanın kendisini cezalandırdığını söylüyor; QQQ uzamışken short girmişti.
- [1:49:06] İstediği senaryo: IWM ve SPY'nin günlük 9 (ve 21) altında kapanması. Olmazsa QQQ ve IWM'nin 21 EMA'ya sıçraması beklenecek.
- [1:53:53] ETHA/Ether short'unu geriye dönük en temiz örneklerden sayıyor: haftalık düşen 21 + tepeden AVWAP reddi, 21 Eylül, yani QQQ tepesinden epey önce.
- [1:57:33] GEV ve altyapı hisseleri: güçlü olan yeni kırılıyor, zayıflar çoktan evre 4'te. Düşen haftalık EMA'lara sıçrarlarsa bellek dışında en iyi short adayları.
- [2:03:50] Yüksek ADR'de normal pozisyon ~%20-25, çok yüksek ikna olmadıkça %25'i aşmıyor. COIN ~%20, BMNR ~%18-19.
- [2:04:50] Boyutu eski (kârdan önceki) hesap büyüklüğüyle hesaplıyor: 10K → 13K olduysa hâlâ 10K üzerinden. Yararı: küçük düşüşte boyut küçültmek gerekmiyor. Yüzdeler marj gücüne değil öz sermayeye göre; marja göre hesaplayan %33 düşüşte sıfırlanır.
- [2:08:52] Hong Kong'da sermaye kazancı vergisi yok; en büyük avantajlarından biri sayıyor.
- [2:12:27] Altın/gümüş shortluyor diye bakırı da shortlamak geçerli gerekçe değil.
- [2:13:30] Stop'a değmedikçe zararda gecelik taşır (~%95). Stop'un altında gap açılırsa ~%95 hemen açılışta çıkar.
- [2:18:49] Gap'le stop olduktan sonra hisse olumlu tepki verirse 1 dk açılış aralığı kırılımında geri alır; stop'u esnetmez.
- [2:16:58] Altın ve gümüş short'u hesabın %100'ünden fazla her biri; [2:28:47] risk gümüşte ~%0,5'in biraz üstü, altında biraz altı. Kimseye önermiyor.
- [2:25:58] Nisan-Mayıs 2026 getirisinin kaynağı: dönüşe önceden hazır olmak, hızla çok pozisyon kurmak, dar stop + düşük isabet.
- [2:29:48] İsabet gibi istatistiklere yakından bakmıyor; çıktı değil girdiye (giriş kalitesi, endeksle zamanlama) odak.
- [2:32:02] 2026'nın en büyükleri: risk katı olarak altın/gümüş short'u, tutar olarak Ekim SNDQ (ekleme yaptığı için). AXTI? ve ARM'ı erken satmış.
- [2:37:50] Satışı girişlerine göre zayıf; uzama görünce dönüş korkusuyla erken çıkıyor, en çok long tarafta.
- [2:43:06] Kısa liste daraltmak için volatilite, likidite ve fiyat eşiğini yükselt: hızlı, likit, yüksek fiyatlı isimler kayma ve komisyonu da azaltır.
- [2:46:32] Tepeyi yakalama kalıbını çözmek kârlı olmak için gerekli değil.
- [2:48:36] Başarısızlık nedenleri: az emek, dayanıklılık eksikliği ve yanlış yönde emek (örnek: 30 yılın bütün kazanan temalarını listelemek sonraki temayı söylemez). Kopyalamak yerine nedeni anla.
- [2:57:21] En çok emeği grafik değil kendi işlemlerinin günlüğü ve incelemesi almış; kötü dönemde ayda ~60 zararlı işlem.
- [3:11:21] Kayıp serisinde boyut büyüttüğü işlemleri normal kayıpla değiştirip hesaplayınca maliyeti görmüş, bu alışkanlığı böyle bırakmış.

## 19 Eki 2026, Hold still (1:38:20) (`3N_LunfjRC0`), tam

- [5:15] İlk gün gecelik riski yönetmenin yolu yok, oyunun parçası. Küçük şirketlerde boyutu %10-20 küçük tutuyor.
- [8:25] Geçen hafta seyahatteydi; short'ların çoğunu perşembe kapattığı için cuma düşüşünden yararlanamadı.
- [10:30] Endeksler EMA'lardan uzamış, işlem yok. [13:05] Short için en az 3, tercihen 5 günlük sıçrama ve daralan volatilite istiyor.
- [12:05] EMA'ya sıçramadan düşen hisse: aşağı gap birbirine yaklaşan AVWAP'ların yanındaysa işlenebilir, değilse bırakır (DELL).
- [16:09] Altın short planı: AVWAP veya 4 saatlik 150 EMA'ya sıçrama; gümüşte 4 saatlik 50 EMA + eski dipler + günlük 9.
- [19:37] Short'ta karmaşığa girme: EMA'ların altındaki zayıf isimlere bak, üstündekileri zorlamaya çalışma.
- [22:09] **Görüş değiştirme kuralı:** stop'tan sonra fiyat bütün EMA'ların üstüne çıkıp geri çekilmede tutunursa short gerekçesi kalkmıştır, denemeyi bırakır. Fiyat hâlâ düşen 21'in ve gap mumunun altındaysa yeniden giriş geçerli. QQQ'nun düşen 21 üstünde kapanması ilk uyarı.
- [30:00] Short'ları çarşamba-perşembe kapattı: IWM haftalık 50 EMA, yarı iletkenler haftalık 21 yakını. Bütün hareketi yakalamaya çalışmıyor; masada olmayacağı için de kapattı. Sıçramalar iki günde %15'e varabiliyor.
- [37:37] "2000 benzetmesi": haklı çıkmaya çalışmak piyasada kötü zihniyet. Çok aylık düşüşte birçok giriş olur; her short'u büyük vuruş saymak tehlikeli.
- [43:03] İyi dönemden sonra "davranışsal kayma": tampon var diye rastgele işlemler. Asıl fırsat gelince boyut küçülüyor ya da atlanıyor. En çok üzerinde çalıştığı hata.
- [49:54] Short daha kolay değil; aşırı korku düşüşü aşırı açgözlülükten hızlı. Short'ta çıkış noktası daha kolay belirleniyor, haftalarca taşıma baskısı yok.
- [55:29] İlk yıllar zihinsel stop kullanıp uymamış, %3'lük kayıp %5-8 olmuş. Çözüm: sabit stop emri + kaybedenleri incelemek + yeni giriş bulacağına güvenmek. [1:00:55] Büyük kazananlarının hiçbiri stop'un yanına bile yaklaşmamış.
- [1:03:05] Bir izleyicinin analizi: short'ları 3 gün tutmak en iyi sonuç. Gün sayısının değil hızın önemli olduğunu söylüyor, ama short'u kısa swing saymasıyla uyumlu buluyor. 2022'den beri uzun ayı piyasası yok; olursa değişebilir.
- [1:10:49] Pullback long ve short girişleri neredeyse aynı, fark çıkışta.
- [1:15:19] AAOI short çıkışı incelemesi: çıkışı endeks ve sektör ETF'sinin seviyesine göre zamanla (QQQ 21/50). Haftalık 9<21 ve haftalık 50 altı kırılan zayıf isim, yükselen haftalık 50 üstündeki isme göre (SNDK) daha uzun taşınır.
- [1:22:36] Tek kurulumda ustalaşmak mı, çeşitli öğrenmek mi: cevabı yok; kendisi önce her şeyi denemiş.
- [1:28:50] Bitcoin short'u için borsanın da aynı anda dirençte olmasını istiyor; şimdi QQQ uzamış.
- [1:32:02] PLTR short'u 21 EMA'da başarısız: hisse dirençte ama piyasa değil. Endeks kendi EMA'sında değilken isabet düşüyor. Günlük stop sınırı yok.

## 13 Eki 2026, USO Long (1:37:06) (`WjkWNi-ASn8`), tam

- [3:31] DRAM short'unun bir kısmını kapattı: 12 Ağustos gap'i ve geniş yeşil mumun dibi yakın. Yön görüşü hâlâ aşağı, ama fiyat çok uzamış, 1-3 günde sert sıçrama olabilir. Short taşımada iyi olmadığını söylüyor.
- [7:07] USO long'u (gece/piyasa öncesi): ilk deneme stop. Sonra ilk güçlü yeşil 15 dk mumun EMA üstünde kapanışını bekleyip 15 dk 9 EMA'ya çekilmede aldı.
- [8:09] QQQ 21 EMA'da olası destek; IWM ise düşen 9'u geri alamıyor, gap'i kapatamıyor: zayıf.
- [12:18] Güce/zayıflığa satışın bedeli: geri giriş garantisi yok, devam hareketi kaçabilir.
- [37:12] Dipte kapatamadıysa kalanı için kural: ilk 60 dk mumun 9 EMA üstünde kapanışı → yarısını kapat; yarısını kırmızı mumun tepesi aşılana kadar tut.
- [43:29] SNDQ'ya ekleme örneği: ilk girişi kaçırsa bile eklemede girerdi. O gün hisse günlük 9'a doğru yükselirken zayıflık aradı, birkaç dakika önce stop olmasına rağmen yeniden girdi.
- [50:59] QBTS: güçte paniğe kapılıp kapattı, aynı gün yeniden shortladı; hata sayıyor.
- [53:32] SK Hynix short'u Kore grafiğine göre açıldı; giriş ideal değildi.
- [55:26] Küçük piyasa değerli, yüksek ADR'li isimde stop %2'den geniş ama boyut çok daha küçük.
- [1:07:27] USO haftalık yapısı: düzeltme sonrası daralma (VCP), haftalık/günlük dip altı sarkıp dönüş, EMA'lar yukarı dönüyor; 120-130 direncinin tekrar tekrar denenmesi kırılma olasılığını artırır.
- [1:14:39] Görüşü bir anda çevirmedi: Ağustos'taki sıçramadan beri aşağı eğilimliydi, denediği short'ların çoğu çalışmadı; bu kez çalıştı.
- [1:19:35] SpaceX kırılıyor; hemen shortlamak yerine piyasayla eşzamanlı çok günlük sıçrama bekleyecek.
- [1:28:33] IWM-QQQ ayrışması: IWM genişliği daha iyi temsil eder; küçükler katılmıyor ve yeni dipler artıyorsa olumlu değil.
- [1:32:42] Kripto short'u için güçlü MSTR değil zayıf COIN veya CRCL.

## 12 Eki 2026, Short updates (1:45:14) (`z_IxO8qskgs`), tam

- [26:55] Ağır short. Bedeli: long'larını (CELH? DDOG? altyazı belirsiz) nedensiz erken sattı. Marjla iki yönlü büyük yükü zihnen kaldıramıyor, bir taraf seçiyor.
- [28:56] Haziran'dan beri yatay piyasa zihinsel olarak yorucu; short'lar 1-2 gün gidip geri dönüyor.
- [32:17] 10 günlük Tayvan seyahati, dalış sertifikası. Yayın yapmak A oyununda değilken işlemini etkiliyor.
- [38:44] SpaceX'te bir tek başarılı short'u yok, pes etti: yükselen dipler, 50 EMA ve AVWAP desteği.
- [42:46] Long'dan short'a dönüşün tetiği SNDK. [46:48] **Erken olmak avantaj değil:** kâğıt kesikleri hem sermayeyi hem güveni yiyor; gerçek fırsat gelince ya küçük giriyorsun ya kaçırıyorsun.
- [48:51] Nokta-com grafiklerinden: parabolik hareketten ve ilk çöküşten sonra hisseler önce bir kez daha yukarı kırılma dener. Asıl short, bu denemenin başarısız olmasıdır (ilk alçalan tepe). Cisco, MSTR, COIN, altın örnekleri. Boğa görünümü herkesi hazırlıksız yakalar.
- [59:35] SMH: gap önceki geniş mum bölgesine geldi, 9 EMA'dan uzamış. Tepeye yakın short'u, tampon kazanıp kırılım teyidinde büyütmek için deniyor. 9 altında kapanıştan sonra girmek de iyi.
- [1:05:38] SNDK short'unun kuruluşu: ~%5.000 yükseliş, sektöre göre göreceli zayıflık; tepeden AVWAP'a ulaşıp 2 Ekim'de 9 altında zayıf kapanış. Kapanışı bekledi. 5 Ekim pazartesi düşen günlük 9'a sıçramada (60 dk EMA'lar aşağı) giriş, 7 Ekim'de ekleme. Eklemeyi kimseye önermiyor.
- [1:10:53] Stop'u başabaşa çekme iki şeye bağlı: (1) piyasanın evresi. Düşüşün başı olabilir diyorsa stop'u çekmez, açık kârdan vazgeçmeyi göze alır; uzun trend beklemiyorsa (Eylül long'ları) 9 altı kırılınca hemen satar. (2) kendi öz sermaye eğrisi: iyi gidiyorsa daha geniş taşır, düşüşteyse hızla korur.
- [1:17:11] Limit emri birkaç sentle kaçırdı, yine aldı. 15 dk mum kırılımı stop'u bile <%1,5'ti. Stop'u gereğinden fazla daraltmak iyi değil.
- [1:19:34] SMH short'u (8 Ekim, perşembe): önceki günün dibinin ve günlük 9'un altına gap. İlk 15-30 dakikadaki zayıflığa girmedi; saatlik 50 / 30 dk 9 EMA'ya sıçramayı ve 5 dk kırılımını bekledi.
- [1:25:32] Kuantum short'unu güce kapattı, 15-30 dk sonra yeniden girdi; küçük zarar. [1:28:46] Kuantum gerekçesi: IWM'nin düşüş trendinde düşen 21'e ilk sıçraması.
- [1:33:22] SK Hynix'in Kore grafiği ABD'dekinden çok daha zayıf; tepeden AVWAP'tan döndü. ABD grafiğinin iyi görünmesi avantajı artırıyor, çünkü çoğu kişi ana borsadaki zayıflığı görmüyor.
- [1:37:57] AAOI: açılışa yakın sahte yükseliş, 50 altına kesen 9, saatlik 21/50'ye sıçrama; sektörden önce tepe yapmış, ikinci alçalan tepe.
- [1:43:08] FOMO'ya kapılma, kovalama.

## 21 Eyl 2026, Long entries (1:46:54) (`2lJj3qrHkso`), tam

- [7:15] Listeleri dolar hacmine göre yeniden bölmüş: her sınıf (lider/vasat/zayıf) >500M $/gün ve 100-500M $/gün. 500M $ altında kayma ve makas belirgin.
- [22:01] MSTR'yi ~%20 güce sattı/azalttı. [25:21] COIN hedefi haftalık 150 EMA civarı. Fiyat hedefi koymaz: hacim artışı, hızlanma veya bir EMA'da direnç arar.
- [29:24] Aynı temadan aynı gün birkaç isim alırken her birini bağımsız ~%20-25 boyutlandırıyor.
- [32:41] QQQ short'u yalnız çok dar riskle; piyasa güçlü, testere olabilir.
- [42:54] MSTR long'u (17 Eylül, perşembe): plan Bitcoin'in kırılımını değil haftalık EMA'lara geri çekilmesini almaktı. Saatlikte toplanan EMA'larda giriş; bir kez stop, birkaç mum sonra yeniden. İkinci girişte boyut aynı (~%22-23), risk ~%0,15.
- [48:22] Kripto hızlı gittiği için günlük 9 üstünde kapanış teyidini beklemiyor, alt zaman diliminde daha agresif.
- [53:34] O gün açılışta ağır short'taydı, çoğunu kapatıp long denedi, 2-3 stop'tan sonra sakin kalıp MSTR'yi aldı; bunu gelişme sayıyor.
- [57:50] IREN: endeksler dirence gap'lemişken açılış aralığı kırılımını almadı; AVWAP ve birbirine yaklaşan EMA'lara çekilmeyi bekledi. İlk giriş stop, 15 dk mumu hemen geri toparlayınca ve bir saat yatay gidince ikinci giriş (~90. dakika).
- [1:04:00] Fiyat günün dibinden %3-5 uzaksa işlemi atlar. Pullback'i kırılıma tercih nedeni de bu.
- [1:07:33] Gün içi dibi stop yapmanın bedeli: ertesi gün çekilmesinde kolay stop. Yine de <%2 günün dibi mantıklı.
- [1:10:50] Avantajı belirli kurulum değil asimetrik risk/getiri girişi; piyasa değişirse yöntem de değişir, 10 yıl sonra farklı işlem yapacağını düşünüyor.
- [1:14:21] SNDK long'u (18 Eylül): önceki günün üst fitilinde açılış ("wick play", Oliver Kell). Açılış aralığını tereddütle geçti, 3. dakikada AVWAP'a çekilmede aldı.
- [1:18:13] HOOD: büyük gap sonrası iç gün (inside day), 60 dk 9'da destek, ertesi gün gap; 1 dk mum kapanışını bekleyip giriş. Temmuz'daki 50 haftalık çekilmeyi kaçırmıştı.
- [1:24:55] İlk iki işlem tutunca COIN'i de aldı: günlük 50 altına sarkıp ertesi gün geri alma + AVWAP çekilmesi. COIN'in karakteri konsolidasyon sonrası sert ralli.
- [1:28:00] PLTR: iki giriş, ikincisi %0,3 stop'lu 1 dk kırılımı. Gerekçe: IGV ve SPY yükselen 9'da, haftalık yazılım uzamamış.
- [1:35:14] Siber (PANW, CRWD): temiz görünen girişler stop oldu, daha derin AVWAP + günlük 21'de yeniden girdi; CRWD ertesi açılışta stop.
- [1:42:52] En iyi pencere perşembe-cuma idi. Şimdi hedef: yeni işlem açmamak, FOMO'ya girmemek, günlük 9'a çekilmeyi beklemek.

## 16 Eyl 2026, FOMC special (1:58:04) (`qAbZe_GD42w`), tam

- [3:18] 100. bölüm, FOMC günü. Sabah dar riskle short eklemiş; QQQ ve SPY düşen 9 EMA'ya sıçramıştı. [8:08] Karar anında yarı iletken short'u neredeyse stop oluyordu, pozisyonu bozmadı.
- [22:38] Long için genişliğin artmasını istiyor; güçlü olan yalnız yazılım, özellikle siber.
- [23:55] Gümüş: 50 EMA kaybedildikten sonra düşen 50'ye ilk sıçrama + toplanan EMA'lar + gap = iyi short. Altın aynı.
- [32:17] SMTC: günlük dolar hacminin 200M $'dan ~500M-1 milyar $'a çıkması ve testere piyasada temiz kırılım güç işareti. [35:34] SMTC'yi BE'ye tercih nedeni: sığ düzeltme, EMA'ları daha erken geri alma, daha küçük piyasa değeri (ikiye katlanması kolay).
- [44:19] Güç ipucu: AVWAP ve 50 EMA'nın hemen altında 3-4 gün kalıp uzun alt fitillerle **düşmemek**. Zayıf hisse orada reddedilirdi; beklenen tepkinin gelmemesi kırılımın habercisi.
- [57:14] ARM short'unu 1 dk kırılımda kaçırdı, 9 EMA'dan uzaklaşınca kovalamadı. Stop'u %1 altında tutmaya çalışıyor.
- [1:03:27] Asıl neden para değil; para piyasanın geri bildirimi. Odak en iyi işlemi yapmak. İlerleme kaydettiği yıllarda bugünkünden daha mutluymuş.
- [1:13:06] Patla-bat'tan tutarlılığa: en büyük zayıflığı intikam işlemi. Düşüş hemen öz sermaye tepesinden sonra gelir; hisseler uzamış, kendisi gevşemiş, sonra kaybı çabuk çıkarmak için riski büyütür ve bunu tam kötü piyasada yapar. %15 düşüş %30 olur. Özel kuralı yok, farkına vararak kaçınıyor.
- [1:21:24] "Ya sıradaki kazanansa?" itirazına: büyük kazananları kayıp serisinin ardından gelmiyor. 15 ardışık kaybın ~10'u kötü/vasat giriş. Aynı gün 3 kayıptan sonra büyük kazanan çok nadir. 2-3 gün ya da 2-3 hafta ara vermek olasılığı düzeltir.
- [1:28:41] Gap'ler: düşüş trendinde altındaki sıçramada direnç, yükselişte destek. "Her gap kapanır" diye bir inancı yok (QQQ Ekim 2002 gap'i hiç kapanmadı).
- [1:33:26] Her yeniden giriş bağımsız işlem. [1:34:27] İlk kırılımı kaçırırsa gün içi AVWAP veya düşen 9/21 yeniden testinden girer (TSLA short'u).
- [1:37:50] Kazananlar birkaç güne kümelenir. Ders: kötü günlerde işlem sayısını azaltmak. İyi gün kendini belli eder: aynı anda 10-30 kurulum çıkar.
- [1:42:56] CBRS güçlü olduğundan bugün değil; ertesi gün saatlik 9/21 altına gap'lerse sıçramada.
- [1:48:41] QQQ haftalık 9 altında, IWM üç kez tutan günlük 150'de: güçlü devam inancı yok.
- [1:52:11] Tam zamanlı işlem sosyal hayat dengesi ister. Konser nedeniyle iki gün açılışta ekranda değildi, bir günde %4-5 kayıp yazdı.

## 15 Eyl 2026, Patience (1:18:46) (`E5h9Cam51OU`), tam

- [8:04] Darvas'ın kitabı en büyük etkilerden: New York'tan uzakken daha iyi işlem yapmış. Haberleri (ör. Anthropic CEO'sunun sözleri) hikâye sayar, karara katmaz; yarı iletken gap'inin nedenini bilmiyor.
- [10:08] TSLA short'u: önceki gün kapanan gap'e sıçramada, 15 dk mumunda, 60 dk EMA'lar toplanmışken. IWM uzamıştı ama yine de girdi.
- [11:13] Bellek short'u için bekliyor; IWM'nin aşağı uzaması nedeniyle kovalamıyor.
- [14:17] Neden RBRK/FTNT değil ALAB/AXTI/INTC short: sektör. Yazılım haftalık 9'a çekilmiş güçlü trend, yarı iletkenler bütün EMA'ların altında.
- [23:55] Bitcoin/Ethereum'da haftalıkta iki üst üste uzun üst fitil, başarısız kırılım. Plana uyup kovalamadığı için memnun.
- [28:19] Kuantum short'unda uyarı seviyesi: önceki günün tepesinin ve düşen 9'un geri alınması.
- [33:29] Gümüş short'u hesabın ~%35-40'ı, altın bunun iki katından fazla. [40:00] Gerekçe: yavaş hareket, bilanço yok, girişten hemen sonra lehine gitti; gecelik gap riski düşük.
- [37:48] Put/call gibi göstergelere bakmıyor, yalnız taramalar ve listeler.
- [42:15] MRNA'yı almaz: haftalık uzamış. Kısa tabandan uzamış kırılım yalnız Nisan gibi güçlü piyasada çalışır; şimdi daha uzun taban ister.
- [46:38] Kötü dönemi incelemek: kaybedenlerin ortak yönü (sektör, uzama, giriş ve stop yeri) ve pas geçilip çalışanların pas geçilme nedeni.
- [52:57] Güçlü günden sonra yazılımda 1-2 gün yatay beklemek daha iyi giriş verir.
- [1:08:21] İdeal zaman olmadığını bilerek SK Hynix'i shortladı: dar stop, temiz ret. Asıl fırsatın sıçramalarda geleceğini söylüyor.
- [1:16:02] 2026'da ortalama risk %0,3.

## 14 Eyl 2026, Another gap (33:10) (`rrTaA0m7WxA`), tam

- [4:33] Aşağı gap'ten yararlanamadı: cuma günkü güçlü sıçrama bazı short'larını stop etmişti.
- [6:35] Aşağı gap gününde yeni short yok; short yalnız sıçramada.
- [7:58] Teyit sinyali: güçlü yazılımın yukarı gap'i tutamayıp dönmesi genel düşüşü teyit eder.
- [12:29] Uzun fitilli, kırılım gibi kapanan haftalık mumdan sonra haftalık 9 altına gap: standart sahte kırılım (upthrust).
- [17:36] Bellek short'una bir hafta erken girdi; önce sahte kırılımı beklemeliydi.
- [21:03] Stop'u günün tepesine değil daha dar koyduğu için bir pozisyondan düştü, gap'i kaçırdı: çok dar stop'un bedeli.
- [30:58] Düşen yarı iletken liderlerini almaya ilgisi yok; long olacaksa yazılım.
- [32:31] İşlem yokken ekrana bakmak rastgele işlem yaptırır; 30 dakikada yayını kapattı.

## 10 Eyl 2026, Waiting for memory shorts (1:18:50) (`y5Cx9UfXgqs`), tam

- [8:02] SK Hynix ADR'si Kore hissesine göre ~%40-45 primli; ilginç buluyor.
- [10:10] Yine çok erken girdiğini, bedel ödediğini söylüyor. Gümüş short'u stop olduktan sonra ~%4 düştü.
- [21:34] İşlem günlüğü alanları: giriş tarihi, fiyat, adet, çıkışlar, yüzde ve toplam kâr/zarar. Bu kadar.
- [28:19] Uzatılmış seansta yalnız likit emtia ve kripto işler. [31:09] Stop: stop-limit; açılıştan sonra yalnız normal seansta çalışan stop'a çevirir. Mesafe: giriş mumunun veya önceki mumun ucu.
- [38:32] DUST long'u (altın madencisi short'u, 9 Eylül): "başarısız kırılım" bekledi; yukarı gap + dolmamış gap'e itiş, sonra açılıştan AVWAP kırılımı.
- [41:47] AXTI short'u: ATH'den ve son tepeden AVWAP'a hızlı sıçrama; yükselen EMA'lardan uzamış olması desteği uzaklaştırıp short'u iyileştiriyor. Küçük piyasa değeri + zayıf IWM.
- [44:53] ARM short'u: AVWAP'ı fiyatın geçmişte saygı duyduğu mumdan çapalıyor. Dolmamış gap + iki tepe + 50 EMA + haftalık 9/21. Hisse gün içinde güçlü görünürken önceden kurduğu plana güvenerek girdi.
- [50:16] Yarı iletken short'u 1-2 saat yatay gitti; fiyat tepeden AVWAP'ı geri alamadığı için çıkmadı.
- [54:21] IONQ: üç kuantum isminin en likiti ve o gün en zayıf kapananı. Üçünü birden almadı çünkü %20 civarı düşüşteydi: düşüşteyken masaya az koy.
- [56:26] Testere piyasada yukarı gap + güçlü devam günleri eskiden onu tuzağa düşürürdü; aslında en iyi short fırsatları.
- [59:18] Altın short'u: 4 saatlik 50 EMA + günlük 9/21'e itiş, sonra başarısız kırılım.
- [1:04:04] QQQ short'u: ilk dönüşü kaçırıp AVWAP + 15 dk 9 EMA sıçramasında. Hızlı düşüşler çoğunlukla genişliği daralan testere piyasasından sonra gelir.
- [1:10:39] SpaceX'i destekte (50 EMA) shortlamaz.

## 8 Eyl 2026, NO TRADE TODAY (1:10:09) (`asj4AsRSafk`), tam

- [4:40] "Bugün işlem yok" günü: hafta sonundan karar vermiş, çünkü son haftalarda fazla agresif ve kötü işlem yapıyordu. Amaç sabır antrenmanı.
- [8:57] Zor dönemi yönetmek kolay dönemden daha belirleyici; iyi sonuç için kusursuz olmak gerekmiyor.
- [11:36] Kuantum short'ları açılışta stop oldu. [26:53] Yarı iletkenlerde o gün "mükemmel short" var ama kararını bozmadı; bunu erken ve sabırsız girmenin cezası sayıyor.
- [25:48] Dip altına sarkıp dönüşte (undercut & rally) seviyenin geri alınmasını ya da kapanışı beklemez; 1/5/15 dk'da dönüş mumunu alır.
- [27:53] SpaceX short'u: EMA'ların üstünde, güçlü görünen hissede tepe yakınından short mümkün ama zor ve düşük isabetli.
- [35:59] **Geçmiş grafik çalışma yöntemi (JPM üzerinde canlı):** anlamlı trendleri seç; "en iyi risk/getiri girişi nerede, stop en dar nereye konur, tekrar eden ve gerçek zamanda tanınabilir mi?" diye sor. Kırılım günlerinin ortak kuralı çıkmadı; 9/21/50'ye fitil atan geri çekilmeler tekrarlandı. Pullback'e böyle geçmiş.
- [45:18] Bulduğu her kuralı karşı örneklerle sınıyor (pin bar sonrası kırılım elendi). Onlarca, yüzlerce hissede tekrar etmeli, tek hisseye özgü olmamalı.
- [1:00:57] Dipten %40 giden long (AEHR?): düşen 50 EMA'da en az %50'sini satardı; hisse EMA'ları tek tek destek bulmadan kaybetmişti, haftalık 9 da orada.

## 3 Eyl 2026, Semi undercut and rally (1:45:56) (`x_29NiEqP8s`), tam

- [9:52] Piyasa seçici/testere olabilir: bazı long, bazı short çalışır, çoğunda trend yok. Hâlâ short eğilimli ama açık fikirli.
- [21:27] Zor piyasayı gelişme için istiyor: zayıf yönleri orada ortaya çıkar.
- [31:34] Alım gücü bittiği için giremediği işlemler çoğunlukla zaten çalışmamış.
- [35:46] "Ne düşünüyorsun?" sorularını istemiyor: kendi görüşünü ve gerekçesini kur; isabetim ~%25, dört seferin üçünde yanılıyorum.
- [42:41] SNDK short gerekçesi yalnız grafik değil: SK Hynix zayıf, %7.000 koşudan sonra bir haftalık konsolidasyonla başarılı kırılım olasılığı düşük. Nokta-com örneklerinde ikinci düşüş hep boğa görünümlü formasyonun bozulmasıyla başlar (Cisco: önceki haftanın dibinin kırılması).
- [50:08] Yalnız 50 EMA'ya dokunuşta almada iyi değil; EMA'ların birbirine yaklaştığı yeri tercih eder.
- [52:10] Rutin: tarama ve plan Hong Kong sabahı, piyasa kapalıyken (30-60 dk), çünkü daha mantıklı düşünüyor. Açılıştan 30 dk önce hızlı kontrol. Ardından günlük.
- [59:00] Daralan aralıktan sonraki genişlemenin iyi işlem vereceğini düşünüyor (bellek, QQQ).
- [1:01:07] Short azaltma planı: QQQ 9, 21 ve gap seviyesi üstünde güçlü kapanırsa short'ların en azından çoğunu kapat. Bu, hemen boğa olmak demek değil.
- [1:07:11] Açılış aralığı kırılımı için ipucu yok; 1 dk aralığı <%1,5 ise alınabilir, %4-5 aralıklı ilk mum en zoru.
- [1:09:13] Listeler: 55 zayıf, 31 vasat, 46 lider. Günlük dolar hacmi ~200M $ altına düşen isim ikinci kademeye iner.
- [1:11:16] Pullback genellikle destekten hemen sonra yürür. On girişin 8-9'u hareketsizse ya piyasa testere ya da yanlış (trendsiz) hisse.
- [1:18:37] Gümüş/altın short'u için önce en az 15-30 dk'da 9 EMA altında kapanış istiyor.
- [1:25:33] Yeniden giriş ölçütü: stop'tan sonra fiyat eski tepeyi ve AVWAP'ı temizleyip gidiyorsa bırak; hemen geri dönüp uzun fitil bırakırsa yeniden gir.
- [1:32:51] Boyutu canlıda hesaplamaz: %1 stop için ve %1,5 stop için iki hazır pozisyon büyüklüğü var, ara stop'ta orantılar.
- [1:35:56] Getiriler tek başına karşılaştırılmaz; daha yüksek getiri daha yüksek düşüş demek.

## 2 Eyl 2026, Getting too bearish (1:53:20) (`SaofxooZc8Q`), tam

- [5:54] İki yönlü plan: sabah zayıflık gelirse bir kısmını kapatıp alım gücü aç, sıçrama gelirse DRAM/SNDK short'la.
- [6:55] Paniksiz, yavaş kanayan düşüş short için iyi, daha uzun sürebilir. Şelale tipi düşüş ise kısa vadede en iyi risk/getiri.
- [11:43] İki bellek hissesinden birini seçti: o gün daha zayıf olan MU. Önceki günün tepesini kırıp bütün AVWAP'ların ve 9'un altında, dibe yakın kapanış: en iyi short'lar en kandırıcı olanlar.
- [25:43] TSLA stop ettikten sonra düştü, yeni giriş bulamadı. [1:40:53] İnceleme: ilk giriş aşağı uzamış yerdeydi; doğru yer AVWAP ve saatlik EMA'lara sıçramaydı.
- [35:44] Alım gücü bitti, SNDK'nın hızlı düşüşünü kaçırdı; öncesinde erken girişlerden birkaç zarar almıştı.
- [50:47] Çalışan pozisyonu kapatıp yenisine yer açmak ("jonglörlük") ona göre değil: en iyi girişi kaçırınca kalan daha düşük isabetli olur.
- [1:27:33] 1 dk kırılımında "önceki mum": ilk 5 dakikada son kapanan mum; sonrasında seviyeye değen/yakın mum.
- [1:30:48] Seviyeye tam değmese de 5/15 dk'da yükselen diplerin ilk bozulması + <%1,5 stop geçerli short.
- [1:35:50] İsabet, ortalama kazanç gibi istatistikleri faydalı bulmuyor; günlük tutmak ise kârlılık için "%100 kritik". İlk yıllarda kayıplarına bakmaktan kaçınmış, asıl dersler orada.
- [1:48:36] LITE short'u: 9 EMA hâlâ 21'in epey üstündeyse isabet düşer; EMA'ların yakınlaşması beklenmeli.

## 31 Ağu 2026, Memory shorts (2:00:49) (`ECvUYIDbscQ`), tam

- [6:23] QQQ dolmamış gap'te reddedilip dibe yakın kapandı; cuma günkü short'ların çoğu çalışıyor.
- [10:19] AAPL short adayı: iki haftadır 9/21 altında, 21'den dönmüş, haftalık alçalan tepeler; yukarı gap girişi iyileştirir.
- [17:19] AXTI gibi günlük EMA'dan çok uzamış isimde saatlik 9 short'u düşük isabetli; yalnız güçlü trend piyasasında.
- [28:35] DELL'i bilançosu ertesi gün olduğu için atladı.
- [49:26] Emin olmadığı fikirde "hayali pozisyon": izleyip piyasadan bedava geri bildirim alıyor (PURR?).
- [58:10] PURR? short'u: %100 hareket sonrası uzun üst fitilli, yüksek hacimli, dibe yakın kapanan mum + ertesi gün saatlik 9/21'e gap. Olası trend değişimi.
- [1:05:20] **Neden birden short'a döndü:** izleme listesinde isimlerin lider → vasat → zayıf kayması; büyük şirketlerde de 9 EMA altında olanların çoğalması. IWM kırılımı yalnız teyit. 2021 sonu, 2024 sonu ve Ocak 2025'e benzetiyor.
- [1:10:29] Zayıf hisse mi eski lider mi shortlanmalı: kesin bulgu yok. Tahmini: zayıfta isabet yüksek, güçlüde risk/getiri potansiyeli yüksek ama isabet düşük.
- [1:15:47] Kademeli yüklenmeyi (progressive exposure) giderek daha az kullanıyor: piyasa hızlı, riski ve stop'ları daraltması düşüşü zaten sınırlıyor.
- [1:21:17] MMFI/S5FI gibi genişlik göstergelerini denemiş, kendi evrenini taramak kadar faydalı bulmamış.
- [1:32:02] Asıl tetik 27 Ağustos perşembe günkü yukarı gap: çok sayıda short girişi verdi.
- [1:43:03] Birebir aynı grafik bile piyasa bağlamına ve önceki koşunun boyuna göre long veya short olabilir. SNDK Haziran 2025 (dipten yeni çıkmış) ile Ağustos 2026 (%8.000 sonrası) kıyası.

## 28 Ağu 2026, Loading up shorts (3:04:39) (`ufN4u_ncWZg`), tam

- [4:07] Alım gücü az kaldığı için bir-iki short seçecek; long olarak yazılım iyi ama IGV uzamış.
- [28:24] CRCL ve PATH long'larını sattı, yalnız XYZ kaldı. Güçlü siber isimler dünkü kazancı bir günde geri veriyor.
- [30:55] Güçlü sektörde zayıf hisseyi shortlamak iyi fikir olmayabilir (RDDT).
- [1:02:41] 2008 sonrası QQQ'nun %15-20'den büyük her düzeltmesi önce IWM'nin göreceli zayıflığıyla başlamış (10'dan fazla örnek). Gerekli koşul, yeterli değil.
- [1:19:31] Yatırım sınırı: SNDK ve SK Hynix'i normalden büyük kurdu (~%26-27, yılın en büyükleri; ortalaması ~%20-25). İlk denemelerde stop ~%0,5, risk ~%0,15.
- [1:39:03] Endeks iyi, IWM kötü: 2021 ortası/sonu gibi seçici piyasaya benzetiyor (spekülatif isimler Şubat 2021'de tepe yaptı, QQQ yükselmeyi sürdürdü).
- [1:47:23] Uzama için gösterge kullanmaz, gözle: CRM 9 EMA'nın ~%25 üstünde; önceki benzer yerler tepe olmuş.
- [2:03:35] En değerli öğrenme yöntemi grafikleri elle geçmek; öğrenilen her şeyi grafikte doğrula. [2:05:50] İçerik üretenlerde en az 2-3 yıllık doğrulanmış geçmiş ara.
- [2:16:51] **Short'a dönüş nedenleri (27-28 Ağustos):** (1) long'larından kötü geri bildirim; (2) yazılım, metal, biyoteknoloji dışındaki temaların 50/150 EMA altına sarkması; (3) perşembe gap'inin zayıf isimleri aynı anda EMA, gap ve AVWAP direncine taşıması; (4) ilk short'ların hemen çalışması. 20-30 kurulum aynı anda çıkınca piyasa bir şey söylüyordur.
- [2:36:57] Başabaşa çekme kuralı yok. CRCL'de hesap düşüşte olduğu için stop'u yapısal seviyeye (gün dibi + saatlik 50 EMA) çekti.
- [2:46:31] Marj intikam işleminin zararını büyütür ama kök neden değil.
- [2:49:34] Yazılımın bir günde ~%8 yükselmesi kısa vadede olumsuz: duraklama ihtimali.
- [2:53:06] "Base hit" kurulumları: parabolik long/short, 1-3 gün. Sermayeyi döndürmektense kazananda oturmayı tercih eder.
- Hesap: yedi haneli dolar. Stop'lar son günlerde çoğunlukla %1-1,3.

## 27 Ağu 2026, Long softwares short semis (3:02:20) (`5ACCeRUiR2k`), tam

- [5:16] Yukarı gap günü: yazılım güçlü (OKTA, CRWD), zayıf isimler dirence gap'liyor (APLD, RDDT, BE, AAOI). Zihninin "daha açık" olduğunu söylüyor.
- [8:18] NVDA bilanço gap'i dirence: kovalamaz, tutunma mı "gap and fade" mi diye izler.
- [11:26] Aynı anda çok isim izlemek için ilk kez alarm kullanmayı deniyor.
- [42:23] Kuantum short'u; PATH'in bir kısmını güce sattı. [48:11] QBTS seçimi: önceki gün grubun en zayıfı.
- [51:05] Uzun yükseliş sonrası hacimli genişleme mumu duraklama işareti; o zaman daha çok satar. Tabandan ilk gün kırılımında ise bekler.
- [1:36:17] Alım gücü bitti, CRWV short'unu alamadı.
- [1:54:55] Planı AVWAP'ın hafif aşılmasıydı, gelmeyince girmedi: plan dışı girişe girmiyor.
- [1:57:03] Bilanço sonrası devasa gün içi mumlu hisseyi (HPQ) shortlamaz, bu mum tipini incelememiş.
- [2:01:00] AAPL short'unda fazla agresif girip stop oldu, asıl düşüşü kaçırdı; birkaç zarar.
- [2:04:44] "Güce biraz satmak asla yanlış değil." Duygusal gösterge: pozisyonunu başkasına anlatmak isteyecek kadar iyi hissediyorsan biraz sat.
- [2:09:40] DELL 9/21'i kaybederse kırmızı bayrak; yukarı sahte kırılım ("upthrust").
- [2:24:56] SK Hynix ~%1.000 yıllık koşu → ilk çekilme → ilk sıçrama → başarısız kırılım: nokta-com liderlerinin tepesine benziyor.
- [2:30:06] Yalnız işlem yapmak değerli olabilir; bir dönem Kristjan'ın yayınlarını kapatmış çünkü görüşü etkileniyordu.
- [2:54:15] SpaceX short'u 3. deneme; öncekiler %0,1-0,15 zarar. Küçük kayıp çok denemeye izin veriyor.
- [2:57:26] Açılış aralığı kırılımının başarı oranı düşük; hangi gün ve ortamda çalıştığı araştırılmalı.

## 25 Ağu 2026, C game (1:56:16) (`WjAbgRQCHZ8`), tam

- [4:00] Yarı iletken kaynaklı yukarı gap'e şüpheci: çoğu dirence gap'liyor. Zayıflık yarı iletken ve küçük/spekülatif isimlerde, perakende, biyoteknoloji, metal, savunmacılar iyi.
- [1:04:22] Birkaç stop'la kötü gün; siber isimler henüz destek bulmuyor.
- [1:07:50] PANW long gerekçesi: gerçek liderler yükseliş boyunca **haftalık 9 EMA**'dan döner; haftalık 9 yakınında dar riskli giriş arar.
- [1:16:20] Tarama sırası: önce günlük, günlük bozuk ama haftalık yükseliş sağlamsa haftalığa bakar.
- [1:20:09] MRNA'nın kaçan girişi: EMA'ların kümelendiği, AVWAP'ın hemen altındaki gün (12 Ağustos) ve XBI'nin 20 EMA çekilmesiyle aynı gün.
- [1:23:13] Parabolik short için ~%70 hareket yetmez: hacim genişlemesi ve saatlikte uzama yok.
- [1:25:24] Sektör gücünü önce tek tek hisselerden, sonra ETF'den teyitle buluyor; ETF'ler takip etmediği temaları yakalatıyor.
- [1:33:27] Altın short'u: kendi performansı iyiyse agresif, kötüyse günlük 9 altında kapanışı bekler.
- [1:41:12] Aynı sektörde birden çok iyi kurulum: önce dolar hacmi ve ADR, sonra ayrıntı (undercut & rally, inside day, daralma).
- [1:45:59] Eski kendine öğüt: daha az hata; rastgele işlem yapma, stop'a uy, riski artırarak intikam alma.
- [1:48:12] Önce aşağı yönü koru: gelişmek için zaman kazandırır. [1:54:07] Zamanın %95-99'unda stop'tan önce elle çıkmaz.

## 21 Ağu 2026, Reset (1:34:54) (`72SNbrYCpuA`), tam

- [6:17] İki gün konserde olduğu için açılışta ekranda değildi; yarı iletken düşüşünde çıkışı kaçırdı, ek %4-5 kayıp. Şikâyeti yok, bilinçli karardı.
- [11:34] **Ağustos düşüşü: tepeden ~%20-25.** Savunmaya geçti: daha az giriş, daha hızlı kâr alma.
- [13:40] İyi giderken A oyununda olunmuyor; geçen hafta alınan ders.
- [14:43] CRCL, MSTR, BMNR'yi güce sattı: Bitcoin üç günde ~%30, haftalık 50 EMA'da.
- [16:46] Kriptoya bir-iki hafta erken girdi, BMNR'den elle çıktı, stop günün dibinde kalsaydı hâlâ içeride olurdu; yazılım/YZ'ye odaklanıp geri almayı unuttu.
- [20:39] Her varlığın karakteri var: kripto dipten kilitli (lockout) ralliyle fırlar, hazırlık kırılımdan önce yapılmalı.
- [28:20] Altın/gümüş fikri: parabolik tepeden (1980, 2011) sonra haftalar-aylar yatay testere, haftalık EMA'ları geri alma, sonra 9/21'in kaybı ve asıl düşüş. Hatırlatma kuruyor.
- [41:53] **Ağustos dersi:** parabolik koşudan sonraki ilk sıçramanın V toparlanmaya dönüşme oranı düşük (QQQ 2021 örneği: ikinci bacak + 1,5-2 ay yatay). Yarı iletken long'larında bunu bildiği hâlde alması hataydı.
- [57:17] CRCL'yi saatlik 50 EMA / günlük 9 ile izliyor; tepeden AVWAP'ta veya yeni gap'te satar.
- [1:04:35] SpaceX short'unda saatlik 9'dan erken girme alışkanlığı; ertesi gün günlük 9 en iyi girişti. Alt zaman dilimine dayalı "vasat" işlemleri azaltıp günlük seviyeye odaklanacak.
- [1:23:18] Fazla kaldıraçlıyken iyi fırsatlardan (siber) vazgeçmek zorunda kaldı.
- [1:28:15] Düşüşü %20 altında tutmak istiyor; büyük pozisyonla uzun taşımanın bedeli büyük düşüş ve iyi isimlerden atılmak.
- [1:30:41] Giriş ertesi günü aşağı gap: açılışta stop çalışsın, yapacak bir şey yok.

## 17 Ağu 2026, Missed ONDS (1:49:30) (`28slvAelnSc`), tam

- [39:10] Alım gücü BMNR'ye gitti, INTC'yi alamadı. [58:37] ONDS'yi geç fark etti: 21/50 EMA, gap, eski tepe, haftalık 9 çakışması, dip altına sarkma. [1:00:41] Her fırsatı yakalamak mümkün değil; agresif kırılımı (AXTI) kaçırmaya üzülmez.
- [1:05:55] Düzeltmede çok düşen AXTI'yi neden izliyor: sıçramada herkesten güçlü (dipten 2 kattan fazla), haftalık 50'den dönmüş, 6 milyar $ piyasa değerine karşı günde >1,5 milyar $ hacim: spekülatif ilginin işareti.
- [1:09:00] Alarm değil "zihinsel alarm": güçlüleri ana listeye koyar, desteğe gelince elle fark eder.
- [1:10:29] IGV çekilme planı: günlük 9 + gap günü AVWAP. Ya hızlı sarkıp destek bulması ya da ertesi gün altında açılıp hemen geri alması.
- [1:14:40] RKLB: 1 dk açılış aralığı kırılımını tam kırılmadan, mum kapanışına yakın aldı. AAOI: 31 Temmuz çapalı AVWAP'a ikinci dokunuş (çapa 6 Ağustos'ta tutmuştu) + gap, 5 dk kırılımı.
- [1:22:38] CRCL stop'unu yükseltti: düşen 50 EMA'da gün içi zayıflık. Yeni yer: 15 dk 50 EMA ve açılış aralığının dibinin altı.
- [1:24:44] QQQ düzeltmeden yeni çıkarken pozisyonları daha uzun, "pozisyon trade" gibi taşımayı deniyor.
- [1:28:05] Kapanışı izlemediği için EMA'yı kapanışa göre değil sabit stop'la takip eder: ya EMA'nın (60 dk 150 ≈ günlük 21) biraz altına ya da EMA'nın altındaki bir mum dibine.
- [1:32:45] HPQ yeniden giriş: dipten beri günlük 9'dan şaşmamış, gap + eski tepeler.
- [1:39:10] Hangi ortalamayı (10 SMA/9 EMA) kullandığın değil, bunu kendin test edip nedenini bilmen önemli.

## 13 Ağu 2026, CBRS gap down (1:34:54) (`_GDlFxwuZXE`), tam

- [3:31] FCEL: çirkin ters mumdan sonra güçlü yeşil; hafta içeride (inside week) dar biterse en iyi senaryo.
- [4:36] CBRS bilanço sonrası ~%16 aşağı gap. [24:50] Pozisyonu olmasa bugün alırdı: gap AVWAP, yükselen 21/50 ve eski tepelere indi.
- [5:37] HPQ'yu yalnız çok dar gün içi giriş çıkarsa alır; limit emri nedeniyle yalnız 1/5 doldu, "piyasa emri vermeliydim".
- [31:02] Açılışın yeri belirleyici: INTC düşen 50'nin altına yukarı gap'ledi (reddedilme olasılığı yüksek), RKLB yükselen 9/21'e aşağı gap'ledi (dirence kadar yer var). Aynı üst direnç, farklı karar.
- [36:26] Küçük/mikro şirketleri artık nadiren işler; yalnız elverişli dönemlerde.
- [49:27] En iyi pullback: tek tip değil, 5-8 desteğin aynı yerde çakıştığı.
- [53:46] 1 dk girişte stop yerini çizginin biraz altına tıklayarak keyfî koyar; tam yer bazen şans.
- [59:25] IBKR gecelik marj farkı: tutulan hisselerin marj şartı ve son günlerdeki kayıplar alım gücünü düşürür (kendi gözlemi).
- [1:01:25] Piyasa öncesinde stop altına inse bile stop yalnız açılıştan sonra çalışır; bazen lehine bazen aleyhine.
- [1:06:21] Stop'u %3'ten %1,5'e daraltmak: kazanılan R artışı isabet kaybından fazla (kendi deneyimi, veri yok). İyi işlemler zaten girişten %1-1,5'ten fazla geri gelmiyor.
- [1:17:16] İkinci iş/okul varsa öncelik sırasını netleştir. [1:20:31] Az ekran süresi iyi olabilir: rastgele ve intikam işlemi azalır, pozisyon uzun tutulur (Darvas).
- [1:26:04] Discord/grup açmayacak: yazılanların ~%95'i gürültü.

## 12 Ağu 2026, Overexposure (2:14:40) (`1fkRKvTZJ8s`), tam

- [3:27] 30'dan fazla isim piyasa öncesi %6+ yukarı. Endeks 9 EMA'ya bile dönmeden yatay, "muazzam güç". Yine de biraz uzamış.
- [7:51] MSTR ve BMNR'yi 9 EMA kuralına göre sattı. [20:24] Alım gücü bitti.
- [45:12] Fazla yüklü müsün sorusuna: pozisyon sayısı önemsiz, piyasa bunu bilmez; genişlik ve hisse davranışına bakar. Tek uyarı: yarı iletken liderleri haftalık 50 EMA'nın ~%40 üstünde. [54:02] Yük ~%315. (**Sonradan:** birkaç gün içinde aşağı gap ve ~%20-25 düşüş; bkz. 21 Ağustos.)
- [51:26] Kaçırılan açılıştan sonra 5 dk'da AVWAP + gün içi tepelere çekilme düşük riskli giriş.
- [1:03:22] INTC'yi 50 EMA direncine rağmen izliyor: tepkisiz geçerse güç işareti. [1:23:54] Giriş kararı grafik değil: piyasa → sektör → hisse sırası.
- [1:05:04] SpaceX long'u uzay temasının gücüne dayalı, günlük EMA'lardan uzamış, "biraz agresif".
- [1:34:52] Her şey endeks/sektör değil: onlar zamanlama ve isabet için, hisse seçimi yine önemli (MU, SNDK'dan güçlü).
- [1:45:17] **Avantajını tanımı:** aralık genişlemesinden hemen önce en dar riskli girişi bulmak. Pullback yalnız şu an çalıştığı için tercih.
- [1:54:41] Silkelenmeyi öğrenmek: onlarca örnek incele; birkaç/10 saat sonra "oturmuyorsa" o giriş tipi sana göre değildir.
- [2:02:23] Bilançoya taşıma: kazancın zarara dönmesini veya %10-20 gap'i sindiremeyeceksen azalt; sektör sıcaksa ve hisse uzamamışsa daha az azaltır. Kâr tamponu belirleyici.
- [2:06:50] 5/15 dk aralığı genişse (%2,5-3 stop) 1 dk kırılımını kullanır.

## 10 Ağu 2026, Dot-com bubble charts (2:47:20) (`AntPf0JXhbw`), tam

- [2:55] Hafta sonu rutini canlı: önce mevcut listeleri gözden geçir, sonra taramalar. [49:48] Potent taramada 100. isim hâlâ %6'dan fazla yukarıdaysa önceki gün çok güçlüydü.
- [10:34] 2. kademe liste: 5 milyar $ altı şirketler, 200M $ üstü/altı hacim. Küçükler hızlı parlar, çok silkeler. Mega cap listesi (>100 milyar $) ayrı.
- [13:38] SpaceX karakter değişimi: 9 ve 21 üstünde kapanış + haftalık mum dipten tepeye kapanıyor.
- [35:38] Zayıflar düşen haftalık EMA'larda, liderler 9'dan uzak: kırılım günü değil, pullback bekle.
- [54:31] Hesap zirvedeyken düşük ikna işlemlerinden kaçınıyor: küçük kayıplar "zihinsel sermayeyi" yer.
- [1:22:15] 2024'ten beri açılış sonrası silkeleme belirgin arttı; bu yüzden açılış aralığı kırılımı yerine silkelenmeyi işlemeye geçti. Yöntem yine değişebilir.
- [1:35:56] Aynı anda çok fırsat varsa: girişi mum oluşmadan önce tanımla; bazılarını kaçıracağını kabul et.
- [1:40:20] B/C sınıfı girişler yalnız çok iyi piyasada çalışır.
- [1:53:46] **Nokta-com grafik incelemesi** (AMZN, CSCO, MSFT, ORCL, EBAY, NVDA, MU, YHOO, CMGI, SUNW). Bulgular: ralli iki aşamalı (Ekim 1998 kilitli ralli → 1999'da aylarca testere → son çılgın koşu). Liderlerin bir kısmı (AMZN, MSFT, YHOO) endeksten önce tepe yapıp göreceli zayıfladı. Tepeden sonra çoğu yeniden güzel haftalık taban/VCP kurdu ve kırılım **başarısız** oldu; asıl uzun düşüş oradan. Ara başarısız kırılımlar (Temmuz 1999) yanlış alarm da verdi.
- [2:07:36] Sonuç: parabolik ve uzun yükselişten sonra gelen kırılımda küçük boyut, dar stop, stop'a harfiyen uy. Formasyon değil bağlam.

## 6 Ağu 2026, Don’t worry be happy (1:51:00) (`DZNRjMvhFUw`), tam

- [3:04] QQQ aşağı gap; yarı iletkenler dirençte. Piyasa ona göre "50/50"; pullback günlerinde normalde bir eğilimi olur, bu kez yok.
- [23:17] Kritik seviye: yarı iletkenlerin 9 EMA ve gap üstünde tutunması; tutarsa alım, tutmazsa eski dibe dönüş.
- [36:53] FIGR?/"fake": bilanço gap'i günlük 50 + haftalık 9'a indi; 1 dk kırılımıyla dar risk makul.
- [44:00] Alımlar: NTAP (bilanço + göreceli güç), DELL, ARM (haftalıkta %300 sonrası ilk çekilme), BE. Tercih sırası: NTAP/DELL, sonra BE.
- [50:00] Dün aldıklarının çoğu tutmadı, bugünküler tuttu. Neden: dün endeks uzamıştı. **Pullback'in zamanı endeksin de çekildiği gün.**
- [55:35] 50/50 iken yine de girdi: gün içi destek kırılmadıysa fırsat almak risk almadan olmaz; 9/21 kaybedilirse vazgeçer.
- [1:02:42] Geç giriş çözümü: kırılımı alıp almayacağına mum **kapanmadan önce** karar ver; atladıysan sonradan FOMO ile alma.
- [1:22:16] Çok pozisyon sorusu: önce kök nedeni bul. [1:29:02] İntikam işlemini bitiren şey istatistik: en iyi işlemlerinin sıfırı o dönemlerden gelmiş.
- [1:33:57] Tam zamanlıya geçiş ölçütleri: farklı piyasaları kapsayan en az 2 yıl tutarlı sonuç, maaşın 2-3 katı kazanç, 6-12 ay gider birikimi. "Hazır mıyım diye soruyorsan değilsindir."
- [1:46:33] NET bilançosu: gap riskini baştan kabul etmiş, taşıyor.

## 5 Ağu 2026, Pushing at the wrong time (2:22:39) (`K5bjqj9GBUE`), tam

- [4:54] SPY'de art arda 4. yukarı gap; EP (bilanço gap'i) denemeleri. [49:24] Bilinen uzama nedeniyle günün işlemleri bitti.
- [1:03:08] ALAB çekilmesi teknik olarak iyi ama sektör ETF'si 50 EMA direncinde. Hisse ile sektörün **aynı anda** destekte olmasını istiyor.
- [59:05] Saatlik mumun kapanışına az kala girmez; sıçramanın mumun erken bölümünde gelmesini ve güçlü kapanışı ister.
- [1:13:34] İlk dakikada %10 giden EP: tek seçenek 2. dakikada AVWAP'a çekilme + yapısız yüzde stop (%1,5-2,5), düşük isabetli.
- [1:18:36] "Rakibin bilançosu kötü gelir, para buna akar" gibi mantık: piyasada benzer örnekle doğrulanmadıkça değersiz.
- [1:38:45] Yarı iletkenler düşen ortalamalara yükseliyor; short olabilirdi. [1:45:33] Genişlik iyileştiği için shortlamıyor.
- [1:31:14] AVAV? long'unda erken davrandı; AAPL long'unu "yapılmamalıydı" diyor.
- [1:54:34] İşlemden aldığı en büyük ödül zaman ve özgürlük, para değil.
- [2:00:37] Ortalama risk %0,3 (geçen yıl %0,5), çok iyi karar. Son dönemde kısmi satış nadir; tam pozisyonu 2-3 hafta tutmaya çalışıyor. [2:02:40] Stop'u başabaşa nadiren çeker.
- [2:13:09] Kötü dönemde riski %0,3'ün üstüne çıkarmaz. Tipik pozisyon %20-25, bu yıl %30'u aşmadı.
- [2:21:45] AAPL'de birkaç sentle stop olunca sinirlenmeden günü bitirdi.

## 4 Ağu 2026, Lockout rally again (2:04:33) (`z73SOenHQQA`), tam

- [3:06] Piyasa öncesi tarama çok güçlü; optik ve yarı iletkenler düşen 50'ye gap'liyor, fırsat görmüyor. "Kilitli ralli"de dışarıda kaldı.
- [11:28] Yükseliş için hedefi: en iyi girişleri beklemek, aradaki küçük kayıpları azaltıp alım gücünü ve zihinsel sermayeyi korumak.
- [40:54] İki kayıp; MSTR kaçınılabilirdi (5 dk EMA üstünde konsolidasyonu beklemeliydi).
- [1:03:58] Bilanço öncesi: DDOG gibi tamponlu ve yeni kırılmış pozisyonda bir kısmı tut; uzun koşular oturarak kazanılır. Stop'un üstündeki gap'te panik yapma. 2024'te +5-10R'de ~%15 azaltırdı, artık EMA'yla tam taşıyor.
- [1:18:33] Uzamış pullback yalnız çok dar stop'la; %2'den geniş stop'a değmez.
- [1:20:36] 29 Temmuz çarşamba semi long'ları stop, yalnız CRWD kaldı. Perşembe saatlik 9 üstüne gap daha iyi gündü.
- [1:26:51] HPE günlük 9'a yumuşak çekilme = güç. Aynı grafik zayıf piyasada (2025 başı) alınmazdı.
- [1:33:26] İzleyici kendi yöntemiyle %100, Martin'inkiyle %20 yapmış: kendi tarzına dön, kopyalama.
- [1:35:31] Siberi erken seçme nedeni: 2-3 aydır lider, zayıf piyasada yumuşak çekildi; endeksler de haftalık desteklerde (QQQ haftalık 21, SPY haftalık 21, IWM haftalık 9).
- [1:39:44] **Haftalık 9 kuralının kaynağı:** SNDK ~2 yıl boyunca haftalık 9 altında kapanmadan ~%5.000; QCOM 1999 aynı, ~%3.000. En dar stop oradan gelir; haftalık 9 altında kapanış trendin sonu ya da en azından duraklama.
- [1:46:42] Karar belirleyicisi önce hisseler ve genişlik; endeks grafiği yalnız zamanlama için.
- [1:54:31] PLTR ilk dakikada kaçtı: dar stop yönteminin bedeli patlayıcı açılışları kaçırmak.

## 3 Ağu 2026, Don’t buy family size chips (1:40:21) (`Flrm2Y_qB_M`), tam

- [6:18] Siber pozisyonları: CRWD (çarşamba; haftalık 9'a undercut & rally), NET (QQQ gün ortası dönüşünde 15 dk EMA'lar), PANW (perşembe, 60 dk kırılımı), FTNT (ilk giriş stop, cuma 15 dk kırılımı). Çarşamba semi ortalamaya dönüş denemeleri başarısız.
- [17:55] Yarı iletkenleri shortlamıyor: haftalık pin bar, yükselen haftalık 9/21/50'de destek. Short için 1-2 hafta, 50 EMA'yı geri alma ve **başarısız kırılım** bekler.
- [30:38] HPE: göreceli güç + 9/21 + sektörün gap desteği. Yanılırsan stop yapısal, haklıysan ödül büyük.
- [39:48] IPO tabanı kırılımlarını seviyor (CBRS).
- [49:40] Beta/ADR önemsiz: risk her zaman stop'tan hesaplanır.
- [53:41] Aynı temadan neden 4 hisse: "aile boyu cips alma". Birinin bilanço/kaza riski dağılır, hangisinin asıl kazanan olacağı bilinmez.
- [1:05:34] Herkes yarı iletkende ayı; ona göre normal düzeltme (SNDK tepeden ~%55 olsa da). Büyük koşudan sonra düz düşüş nadir; önce tepe yakınında yatay, sonra sahte kırılım.
- [1:16:45] FTNT'ye tekrar girmedi: 15 dk'da hiç önceki mumun tepesi aşılmadı.
- [1:18:58] Sektör gücü ölçütü: aynı sektörden 4-6 hisse birlikte iyi + ETF teyidi.
- [1:24:25] Son 1-2 yılda pullback'in üstünlüğü: destekten hemen fırlıyor, dar aralık oluşturup beklemiyor.
- [1:37:45] Endeksler dirence gap'lerse açılış kırılımı almaz.

## 28 Tem 2026, Locking in profits (2:10:02) (`fGPCqWLQ-Qk`), tam

- [4:25] Yarı iletken sektörü piyasa öncesi ~%4 aşağı gap. [6:41] Hisseler haftalık 21/50'ye geldi, 60 dk'da çok uzamış: short'ların bir kısmını kapatma zamanı.
- [11:09]–[36:11] Sırayla LITE, SK Hynix, SNDK (1100 altında), MU short'larını zayıflığa kapattı.
- [12:31] AMD short'u (dün) ~2 günde 12R: short'un üstünlüğü kısa sürede hızlı kazanç.
- [37:34] **Short kapatma mantığı:** "sağlam bir nedene gerek yok, zayıflığa kapat". Çoğunlukla yeniden ve daha yüksek fiyattan short fırsatı gelir. Endeks/sektör ne kadar uzamışsa o kadar çok kapat; sert sıçrama kârı geri alır.
- [44:36] Dibi al (ortalamaya dönüş) için yarı iletkende %7-8, QQQ'da %3+ düşüş ve tercihen **ertesi gün bir gap daha** ister; bugün erken.
- [46:44] Çizgi çizmez; hemen göze çarpmayan seviye önemli seviye değildir.
- [1:01:51] Aradığı şey asimetri: dar stop + girişten hemen sonra yönünde gidecek yer (trendin değiştiği nokta). Girişten sonra yatay giden giriş iyi değildir.
- [1:13:00] Yeni başlayana küçük risk. [1:14:00] 2024 yazı: %0,5 riskle bile 3 ayda ~%30 düşüş; nedeni aşırı işlem, kötü giriş, stop'u yok sayma, büyük boyut. Çıkış: ara ver, günlüğü incele, kazananları da incele.
- [1:19:26] DELL (10 Mart girişi, 15R+): piyasa oynak olduğu için 9 yerine 21 EMA ile takip etti; 9 olsa stop olurdu.
- [1:22:10] Kitaplar: Darvas (en sevdiği), Market Wizards, Livermore, Minervini (risk bölümü), Weinstein.
- [1:35:35] Dar aralık kırılımı bütün SNDK koşusunda 1-2 kez oldu; yalnız onu bekleyen hareketi kaçırır.
- [1:44:03] Siber haftalık 9'dan sert döndü (NET). [1:46:05] MSTR stop'unu bugünkü aşağı gap'in tepesine indirdi, sonra stop oldu.
- [1:50:51] RIVN long makul kayıptı, HOOD long **kötü** işlemdi: düşen 9'a ve eski tepelerin altına sıçrama aslında short girişiydi. [1:51:52] Stop olduktan sonra hissenin ne yaptığına da bakar.
- [2:03:54] WDC'yi de kapattı, short'lardan tamamen çıktı; yazılım/siber güçleniyor.

## 27 Tem 2026, TACO again (2:23:44) (`oXZRlT1bh1k`), tam

- [6:14] Hafta sonu sayımı: lider / orta / zayıf listelerindeki hisse sayısı iki haftada tersine döndü; long'a ilgisi çok az.
- [10:19] SK Hynix short'unu haber değil fiyat kapatır: gap/AVWAP aşılırsa stop.
- [24:39] AMD'de iyi short: ~%1 stop, düşen 9 EMA, günün tepesi. Yanlışlık hemen anlaşılır (9 geri alınırsa). Endeks 9'dan uzadıkça isabet düşer.
- [30:08] Kapanışa kadar izleyemez. Pullback short'un üstünlüğü: doğruysa gün dibe yakın kapanır, bu da gap riskine tampon olur. [32:51] Gece taşımak için tampon şart değil; uzatılmış saatte stop kullanmaz.
- [36:45] Bilançoya taşıma: kesin cevap yok, sonradan pişman olma.
- [51:02] Perşembe semi short'ları: SOXX tüm düşen EMA'larda, 50'nin kaybından sonraki **ilk** dönüş. Hangi hisseyi seçtiği önemsizdi, hepsi düştü.
- [57:16] Çok short adayında önceliği: temiz düşüş trendi olan, düşen 9'a gap'leyen; aylardır yatay olan (PATH) sonda. 60 dk 50 ile günlük 9'un çakıştığı yerde ret bekler.
- [1:01:36] Short'u tutar çünkü SPY/IWM henüz düşüşün 1. gününde; endeks uzadığında (17 Temmuz cuma) çoğunu kapatmıştı.
- [1:08:49] En çok düştüğü tuzak: genişlik bozulurken göreceli güçlü görünen "güzel" grafik.
- [1:12:47] Nötrden ayıya geçişi: iyi hisse sayısı az, yarı iletken sıçraması 21/50'ye bile varamıyor. [1:17:54] Haziran başı uyarısı: SNDK/MU ~%2.000 sonrası yüksek hacim, geniş mum, uzama.
- [1:29:41] MSTR'yi 21'e değmeden shortladı: kâr tamponu varken daha agresif; ekside olsaydı 5 dk kırılımı beklerdi. EMA çizgi değil bölge.
- [1:44:27] ORCL 34+ gün boyunca günlük 9 altında düşerek ~%45 kaybetti; ters çevirince siberin yükselişiyle aynı.
- [1:52:02] EMA'lar sıkıştığında yön: fiyat hangi yönden geliyorsa o yön; 21'in 50'ye göre yeri belirleyici.
- [2:08:23] %0,5 risk düşük isabet + çok dar stop'la ona fazla geldi; düşürmek psikolojiyi rahatlattı.

## 24 Tem 2026, Verify with the market (1:57:57) (`Oac266pBZMY`), tam

- [4:52] SNDK short'unda stop oldu, günlük 21 / 60 dk 150'de 15 dk kırılımıyla yeniden girdi. Dün erken saatlerde fazla kayıp; ama kayıptan sonra **boyut büyütmedi**.
- [8:05] Hedef WOLF; dünden ders, ilk 5 dk dönüşünü almayıp bekledi, sonra düştü.
- [14:34] MARA stop ettikten sonra düştü: doğru fikir + iyi uygulama da para kaybettirebilir.
- [26:16] SNDK trend boyunca 50 EMA'yı korudu; kaybından sonraki ilk düşen 50 dönüşü en iyi short anı (dün).
- [28:26] Güçlü trend "her dip alınır" alışkanlığı yaratır; düzeltmede en çok bu can yakar.
- [36:27] 2022'yi ~%4-8 kârla kapattı; short'larının neredeyse hepsi başarısızdı. En iyi işlemi BOIL (doğalgaz): 9 EMA ile takip, güce kademeli satış; 9'dan ~%17 uzayınca Kullamägi "kapanışı beklemeden güce satabilirsin / 60 dk 9'la takip et" demiş.
- [59:29] Kullamägi'yi seçme nedeni: yöntemin sonucu kanıtlıydı. [1:06:43] 2023-24'te kırılımların kendisini stop edip sonra gittiğini fark etti → gün içi silkelenme/pullback girişine geçti.
- [1:15:12] Kırılımın ve pullback'in özü aynı: riski dar tanımlamak + isabet + yüksek ödül.
- [1:27:12] İsteğe bağlı işlemci, kontrol listesi yok; sistematik de olur, mizaca bağlı.
- [1:47:00] Çarşamba 5-6 long'u gün ortası kapattı, SK Hynix short açtı; perşembe 6-7 short. [1:50:05] Bu hız yılın üç haneli kâr tamponu sayesinde.
- [1:52:09] İki yön işlemek zayıflığı erken gösterir; yatay piyasada ise iki yönden testere olur.

## 23 Tem 2026, Many losses at the open (2:22:59) (`0AZFeoV6ikY`), tam

- [2:59] Dün (22 Temmuz) tüm long'ları kapattı, SK Hynix short açtı. [5:30] Neden: IGV kırıldı, REDDIT/RBLX/fintech zayıf, yarı iletken sıçraması cansız, long'lar (RIVN, HOOD) stop, siber 21'i kaybediyor.
- [9:37] Stop'un gelmesini beklemedi, "yanlış görünüyor" diye elle kapattı. İyi dönüş hızlı ve güçlü olmalı; 50 EMA çevresinde oyalanan sıçrama kötü.
- [1:00:56] "Haftaların en çılgın günü"; tam dönüş noktasını yakalamaya çalışırken art arda stop oldu. [1:05:19] Stop'lar yüzünden alım gücü bitti; MSTR, COIN, WOLF kaçtı.
- [1:08:32] Güzel görünen inside-day kırılımı tutmazsa daha iyi short olur (sıkışan alıcılar).
- [1:23:06] SpaceX parabolik short'unu kaçırdı: IPO sonrası 60 dk 9'un ~%17 üstünde + gap + %12 daha genişleme.
- [1:27:59] **Aldatıcı sıçrama** (LITE short): hisse gün içinde çok güçlü ama aylardır zayıf; piyasadan önce tepe yapmış (Mayıs ortası), 9<21<50, sıçrama eski satış bölgesine. Eşi: OPEN, Ekim 2025 – Ocak 2026 (~%1.700 koşudan sonra).
- [1:48:59] CIFR farkı: öncesinde yatay dönem yok. Piyasa düşerken EMA üstünde kalırsa tersine long adayı olur; hızla kaybederse ayı tuzağı.
- [1:55:15] Genişlik ağır hasarlı: uzay, kuantum, nükleer, enerji bitik. QQQ'da haftalık 50'ye (~%15) düzeltme olası diyor.
- [2:09:34] Net düşüş trendinde de tercih pullback short: en yüksek isabet ve ödül.
- [2:20:03] Yeniden boğa olma şartları: genişlik artışı + kırılımların devamı + long işlemlerin kazandırması + QQQ'nun düşen 9'u geri alması.

## 22 Tem 2026, Study the charts (2:57:39) (`OTJ1GjZ8rAc`), tam

- [3:08] FCEL?: yutan ayı mumunun ertesi günü güçlü yeşil + piyasa değerinin %10'undan fazla günlük hacim = iyi işaret. [7:00] Veri merkezi hisseleri taramada topluca (5-6 isim) çıkıyor: yeni lider tema böyle bulunur.
- [23:19] Ne long ne short tarafında belirgin üstünlük görmüyor; zayıflar haftalık 21/50'ye uzamış, güçlüler henüz kanıtlanmamış.
- [25:35] Pozisyonlar: NET, PANW (yeniden giriş), kripto (MSTR, BMNR, COIN pazartesi). HOOD ve RIVN gün içinde stop.
- [1:06:36] Kripto gerekçesi hafta sonu çalışmasından: BTC/ETH yükselen 9/21'de tutundu, haftalıkta 2021 tepesine silkelenme + geri alma.
- [1:18:45] RIVN'e yeniden giriş: günün dibini alıp dönen sahte kırılımlar son yıllarda çok arttı.
- [1:29:13] **Hangi sıçrama shortlanır, hangisi atlanır** (LITE, 20 Temmuz pazartesi örneği). Aralık 2025'teki %26 düşüşün bir nedeni de buymuş. Atlama nedenleri: (1) QQQ ve SOXX düşen 9'a bile varmamış, aşağı uzamış; (2) haftalıkta trend hâlâ yukarı, yükselen haftalık 21'e **ilk** çekilme; (3) bir önceki gün (cuma) dipten tepeye güçlü kapanış. Ertesi gün endeks ve sektör 9/21'deyken short çok daha iyiydi.
- [1:35:31] Düşen 9'dan short en düşük isabetli olandır: fiyat 21'e, hatta 50'ye çıkabilir.
- [1:45:46] 2022 farkı: 50<150, üç ay düşüş, çoğu hisse 4. evrede; orada düşen 9/21 dönüşü shortlanır.
- [1:57:45] "Model cevap yok", kendi sonucunu çıkar. [2:00:33] QCOM ödevine 27 bin görüntülemede 11 cevap: başarı oranının neden düşük olduğunu bu açıklıyor.
- [2:11:06] **QCOM 1999-2000 tepesi:** (1) tepede rekor haftalık hacim, ~20 milyar $ = piyasa değerinin ~1/4'ü (SNDK Haziran 2026'da ~yarısı); (2) lider endeksten önce tepe yaptı (Ocak / Mart 2000); (3) bütün koşuda haftalık 9 altında hiç kapanmadı.
- [2:25:54] MSI?: trend başlarken ve konsolidasyonda oynaklık sabit; tepeye doğru iri kırmızı-yeşil mumlar.
- [2:38:16] SNDK haftalık 9'u ilk kez geçen hafta kaybetti. QCOM'da kayıptan sonra asıl düşüşe ~3 ay geçti.
- [2:55:21] Birkaç gündür long tarafta karşılık alamıyor: "az, çoktur".

## 15 Tem 2026, SKHY short and many takeaways (2:23:00) (`BRht1eWBAIY`), tam

- [3:19] AAOI: çapalı AVWAP + 150 EMA'da karar noktasında; sıçramasız kaybı büyük zayıflık olurdu.
- [12:54] 1999 benzetmesi: kilitli ralliden sonra 9-10 ay zayıf, testereli yükseliş; QCOM'un 2. evresi tam o sırada başladı. Sonraki 10 katlık hisse hâlâ radar altında olabilir.
- [20:30] Aynı anda long + short yönetmekte iyi değil; tek yöne odaklanmak daha kolay (kişisel).
- [24:42] DELL: önceki tepeye başarısız kırılım + dünkü dibi alan yutan mum. Uzun yükselişten sonra ilk alçalan tepe trendin sonunu gösterir ("%90+", kendi tahmini).
- [26:44] Short ve long'da aynı boyut hesabı.
- [40:07] Boş gap seviyelerini sonradan, gözlemle öğrendi.
- [51:59] **SK Hynix short'u adım adım (yılın en iyi girişlerinden):** sektör zayıf → 50 EMA kaybı sonrası ilk dönüş → düşen günlük/haftalık 9 → 188,5 gap'i → 5 dk mumda ivme kaybı → 1 dk'da AVWAP'a dönüşle giriş. 1 dk AVWAP tekniği Kullamägi'nin parabolik short'larından. 5 dk kırılımı beklense stop ~%2 olurdu.
- [1:01:14] Formasyon en önemsiz şey: bugünün mumu öncesinde grafik boğa formasyonuydu (morning star).
- [1:18:11] Kapatma planı: SOXX 555 civarı. [1:23:33] Düşüş ne kadar hızlıysa o kadar çok kapatır; yavaşsa takip eder.
- [1:29:25] TSLA long'unda stop olunca yönü short'a çevirdi: işlem sonuçları en iyi piyasa göstergesi.
- [1:42:51] Ortalamaya dönüş long'u yalnız tek dev kırmızı mumla haftalık 21'e çöküşte; düzenli düşüşte almaz.
- [1:56:05] Getirisinin nedeni: önce şans (piyasa stile uygun), sonra dar stop.
- [2:12:43] Risk %0,5 → %0,3 düşüşleri kontrol etti; dar stop zaten yeterli boyut veriyor.
- [2:16:58] Testereyi erken sezme: 10-20 art arda kayıp. Dar stop'un yan faydası: daha sık işlem = daha hızlı geri bildirim. Mevcut kazananlar bu uyarıyı gizleyebilir.

## 14 Tem 2026, Software strength and semi weakness (2:01:28) (`3ELOuIvRims`), tam

- [4:10] Kırmızı günden sonra yukarı gap; QQQ AVWAP + 9/21'de, IWM düşen 9'da. Zayıf hisseler düşen EMA'lara gap'liyor: short bölgesi.
- [5:12] Güçlü IWM, QQQ'da %15'ten büyük düzeltme olasılığını azaltır (tarihsel veri; yalnız referans).
- [29:00] SNDK, MU, NBIS, LITE short denemeleri; WDC'yi sektör yükü fazla diye atladı. [33:28] LITE'ı birkaç kez deniyor.
- [34:53] 50 EMA'ya en uzun süre saygı duymuş hissede kırılımdan sonraki **ilk** 50 dönüşü en iyi short.
- [44:43] "Biraz fazla işlem yapıyorum" deyip PLTR'yi atladı.
- [50:03] Boyut hesabı: risk tutarı ÷ stop yüzdesi (10 bin $ hesap, %0,3 = 30 $; %1 stop → 3.000 $, %1,5 → 2.000 $). Zihinden, elle; kısayol/script yok.
- [58:13] Stop emrini girişin hemen ardından koyar. Girişlerin ~%90'ı piyasa emri; stop'lar hep piyasa emri (stop-limit değil).
- [1:03:30] Ters kaldıraçlı ETF kullanmama nedeni: likidite + dayanağı ayrıca izlemek gerekir.
- [1:07:01] Gap kaybı: tipik olarak planlanan riskin ~2 katı; geniş stop da gap riskini azaltmaz.
- [1:20:08] Açılış yeri zamanlamayı belirler: endeks dirençte açılıyorsa ilk 15-30 dk'da short; zayıf açılıyorsa sıçramayı bekler.
- [1:29:20] Kaldıraç ayrı bir karar değil: risk stop'la sınırlı. Ortalama pozisyon ~%25; son rallide 10'dan fazla pozisyon. Büyük kârın önemli kısmı kaldıraçtan.
- [1:34:30] Zaman dilimleri çelişirse yönü günlük/haftalık verir, düşük dilim yalnız uygulama içindir.
- [1:43:40] Gün içi girişi kuralsız: "dar stoplu bir giriş bul". Yeni başlayana daha sistematik olmayı önerir.
- [1:48:54] Short'u long'dan kısa tutar (birkaç gün); IONQ/quantum short'unu erken kapattı, %10 daha düştü.
- [1:54:25] Testerede yeni başlayan: hayali işlem yapıp fiyatı izle.

## 13 Tem 2026, Declining breadth (2:37:15) (`F_Xw70m9jeA`), tam

- [4:34] Malezya tatili haftasında: long'ları kapattı, short'lara başladı.
- [6:38] HOOD salı güce satıldı (60 dk 9 altı kapanış): kripto devam etmedi, önünde direnç, genişlik düşüyor. CRWD/FTNT/NET cuma, günlük 9 altında, kapanışı beklemeden satıldı.
- [9:41] Kuantum short'larını salı haftalık 50 civarında kapattı, düşüş sürdü.
- [11:44] Yön değişimi kendi işlemlerinden: kapattığı long'lar düşüyor, short'lar çalışıyor. QQQ güçlü görünse de hisseler 50 EMA'yı kaybediyor.
- [28:01] LITE short: Mayıs ortasında tepe, "yuvarlak tepe"; ama gerekçe formasyon değil, sektör + göreceli zayıflık.
- [39:55] DELL çarşamba-perşembe hızlı long; 9 kaybı tehlikeli. [43:08] MXL: güçlü kırılımdan iki gün sonra 9/21'i kaybeden dev kırmızı mum; yeni trend düşük olasılık.
- [47:40] AMD iyi pullback, ama zayıf genişlik nedeniyle almadı.
- [54:19] Short'a geçiş işaretleri: Haziran ortasından beri yeni long'lar çalışmıyor, geniş mumlar ve gap'ler art arda, "orta" listesi iki katına çıktı, AAOI ve GLW önce kırıldı.
- [1:06:02] Hacmi kitaptan değil kendi incelemesinden öğrendi: 2025-26'nın en güçlü rallisi **düşük** hacimle yürüdü; "hacimli kırılım şart" diyen kaçırdı.
- [1:23:41] GLW'nin son hızlanması (2 haftada ~%50) + çöküş bütün grup için uyarı.
- [1:30:44] QQQ short'u SQQQ ile, kaybı ~%0,15. [1:40:13] Endeks EMA'ları geri alırsa hemen long'a dönmez, kenarda bekler: aynı taşa (Aralık 2025) iki kez takılmamak için.
- [1:46:59] En zor dönemi: 2024 yazı, ~%30 düşüş + stajla birlikte kariyer kararı.
- Kitap: *Peak Performance* (Stulberg, Magness).

## 2 Tem 2026, Semis breakdown (1:38:53) (`r2MFu0mC6jI`), tam

- [2:46] Dün stop olduğu QBTS'te bugün **short**. MU, INTC, GLW ve yarı iletkenlerin tamamını dün sattı. Neden GLW: güçlü trendde 9 EMA'dan hemen sıçramalıydı, sıçramadı.
- [6:49] Uyarı sırası: geri alma + kırılım gap direncinde takıldı, sonra AVWAP ve 9 ile birlikte kırılım gününün dibi kayboldu.
- [59:06] İlk 15-30 dk'da birkaç kayıp; sektör aşağı gap'liyken short için sıçramayı beklemeliydi. [1:25:23] Bu kayıplar RKLB short'unu almasını engelledi (zincirleme etki).
- [1:07:40] Yön değişiminin nedeni tek kural değil, "örümcek ağı": art arda stop olan iyi girişler + lider (GLW) tepkisi + MU'da iki gün ~100 milyar $ hacim + AAOI/AXTI/veri merkezi hisselerinin önceden kırılması (IREN, CRWV). LITE 3 ay yatay, başarısız kırılım.
- [1:21:10] Özeleştiri: MU'nun bir kısmını hacimli tepeye satmalıydı, perşembe yarı iletken yükünü azaltmalıydı.
- [1:26:26] QBTS long'u kötü işlemdi: sektör 50 EMA altında, 9'da reddedilmiş; aslında pullback short'tu.
- [1:31:45] Uzun ralliden sonra oynaklık artışı dağılım demektir (2021 sonu, 2025 başı).

## 1 Tem 2026, Clean (33:05) (`bKkGWr8uCgE`), tam

- [4:10] Pazartesi-salı bilerek ekrandan uzaktı. QBTS girişi yerine QNT daha iyi olurdu (tema lideri).
- [12:28] Girişler: açılışta, önceki günün dibi / 60 dk 50 EMA bölgesinde. [24:08] Dört yeni pozisyon, henüz stop yok; endeks 9/21 ve AVWAP üstünde yatay kalması yeterli.
- [25:08] Agresif olunacak yer: destekte yatay veya undercut & reclaim günleri; tepede uzamışken değil.
- [29:47] RDDT seçimi: önce tema (yazılım göreceli güçlü), sonra EMA'lar üstünde inside day'ler, uzun taban, haftalık undercut & rally.
(Not: ertesi gün, 2 Temmuz'da yarı iletkenleri satıp savunmaya geçti.)

## 26 Haz 2026, Go big or stopped out (1:36:54) (`mbNrtjYog_U`), tam

- [2:59] Büyük aşağı gap; "bu çekilmede fazla boğa oldum". Uyarılar: kuantum haftalık 9'da tutunamadı, BE yeni tepede sert ret, AAOI/AXTI (~%7.000 sonrası 50'nin ilk kaybı), LITE iki aydır yatay.
- [8:28] Buna rağmen satmıyor, stop'lara bırakıyor: SPY 50'de, IWM 9 üstünde. [11:34] "Stop olduysam oldum, ego yok."
- [45:05] Yalnız iki işlem: FTNT ve NET (göreceli güç, siber). [1:02:34] NET stop oldu; risk %0,1-0,15 ile girmişti çünkü düşen 9/21 altındaydı.
- [58:32] Özeleştiri: çarşamba dip alımları erken ve önlenebilirdi; perşembekileri yine alırdı.
- [1:04:20] Bu yılın en büyük gelişimi kazananı tutmak. K/Z hedefi yok.
- [1:11:34] 5R kârın sıfıra dönmesi: girişin yerine bağlı. 50 EMA'dan alınan pullback tam taşınır (CIFR +%25'ten geri döndü); 9 EMA'dan/tepeye yakın alınan daha çok güce satılır, çünkü 21/50'ye derin çekilme olasılığı yüksek.
- [1:33:29] GLW'yi piyasanın "çıpası" olarak izliyor. En kötü senaryo: Kasım-Aralık 2025 gibi testere.

## 25 Haz 2026, Buying into the weekly 9 (2:06:05) (`OBQEWy8PAck`), tam

- [3:02] Dün bütün yeni girişleri stop; QQQ haftalık 9'dan (704-705) döndü. Yine erken davrandı, ama eski pozisyonları tuttu.
- [6:03] Yukarı gap'lerde ilk 15 dk kovalamaz. SNDK dün stop etti, bugün %20 yukarı: "oyunun parçası".
- [24:48] En iyi pullback girişi: gap + sıkışmış yükselen EMA'lar + piyasa sert düşerken.
- [57:05] NET düşen 9/21'de, bekliyor. FTNT, CRWD aldı. [1:10:45] Beş yeni pozisyondan sonra açık risk yeter diye MRVL'yi atladı.
- [1:09:14] Dönüşte 5 dk kırılımı yeter, günlük EMA'nın geri alınmasını beklemez.
- [1:20:40] Stop'unu en son 2023'te genişletti. [1:23:02] Aşırı işlemi tamamen bitiremedi (~5 yıl); en çok endeks uzamışken ve testerede yapıyor.
- [1:35:03] MU bilançosu: kapanışta stop'a ~%8 tampon kaldığı için taşıdı; 980 altında kapansa satardı.
- [1:36:04] **Haftalık deneme (ENPH):** haftalık 21/50 + eski tepeye çekilmede haftalığı günlük gibi işliyor. Hesap büyüdükçe pozisyonu 3'e bölmeyi (her biri %0,1 risk) deniyor: haftalık çekilme, günlük çekilme, kırılım.
- [1:43:36] %0,5 riske 2023-24'te geçti; sonuçlar o zaman düzelmeye başladı. Baştan başlasa %0,3 kullanırdı. Geniş stop + yüksek isabetle risk artırılabilir.
- [1:49:17] Stop uzaktaysa kapanışı izlemeden uyur; yalnız kritik günlerde kapanışa kadar kalır.

## 24 Haz 2026, Flawed plan with perfect execution (2:37:06) (`tx321OQ8iD0`), tam

- [2:59] QQQ düşen 9/21'de reddedildi; daha aşağı, haftalık 9'u bekliyor. IWM göreceli çok güçlü.
- [8:10] İlk 15 dk bekler. [14:52] Plan: hiçbir şeye elle dokunma, stop'lar çalışsın; başarısız aşağı kırılım (failed breakdown) ara.
- [38:38] FLEX aldı; STRL'yi geniş makas (spread) ve dolmayan emir yüzünden bıraktı. IONQ günlük 50 + haftalık 9'da denendi. Alım gücü yine bitti.
- [1:24:22] QQQ 20 EMA altındayken neden bu kadar yüklü: tek göstergeye bakmaz; hisselerin çoğu yükselen EMA'larda destek buluyor, IWM güçlü (genişlik bozulmuyor), liderlerde toplu kırılma yok.
- [1:34:04] Piyasa artık tabanda oyalanmıyor, kilitli ralli yapıyor; bir iki gün kaçıran dışarıda kalır.
- [1:46:28] Günün dibi yerine kırılım mumunun (5/15 dk) dibine stop: isabet düşer, boyut ve R artar; stop olursa yeniden girer.
- [1:49:29] Düşen bıçağı almaz: önce destekte ilk 5/15 dk kırılımını bekler.
- [1:54:05] Bütün stop'lar aynı gün gelse ~%25 düşüş olur; olasılığı düşük görüp baştan kabul etmiş.
- [1:58:15] Büyük trendi yakalamak için çirkin kırmızı günlerde oturmak gerekir; eskiden ilk üçte birde satıyordu.
- [2:03:39] Minervini'nin "endekse bakma" ve "piyasa hiç değişmez" sözlerine katılmıyor.
- [2:19:42] Kötü işaret: QQQ destekte hızlı sıçramadan yatay kalıyor. [2:24:11] İşlem sayısı geçen yıla göre ~%15-20 az.

## 23 Haz 2026, Don't panic (2:11:15) (`Z2PyXDLCRaM`), tam

- [3:01] QQQ %3, SPY %1,5 aşağı gap; Ekim 2020 çift dip senaryosu. "Önce panik yapma": liderler yükselen 9'a geldi, açılışta satmaz.
- [17:03] Haziran ilk haftasında satıp bugün tutma farkını kendisi de net açıklayamıyor.
- [27:20] IONQ: ilk girişi kaçırınca 1 dk kırılımı + gün AVWAP'ı; stop oldu, [2:09:40] sonra yeniden girdi. Kuantum gerekçesi: 8 aylık taban, haftalık 9, günlük 50'ye ilk çekilme.
- [38:20] 10-14 pozisyonun hepsi stop olsa ana sermayeden ~%4 (gerçekleşmemiş kâr hariç).
- [43:40] Yılın ilk 3 ayı ve 2025'in son 2 ayı stiline çok ters; Mart sonundan beri kolay.
- [57:04] Aşağı gap günlerinde 1 dk açılış kırılımı: 12 hisseden yaklaşık 10'u çalışmış (kendi hızlı göz taraması, tek gün).
- [1:23:58] Kırmızı günde tutma cesareti: defalarca erken silkelenmiş olmanın tecrübesi + genişlik kontrolü.

## 22 Haz 2026, Weekend scan (1:59:13) (`Q1Deuj_Rkso`), tam

- [2:52] Japonya tatilinden döndü; geçen hafta CRWD ve GLW aldı. ALAB stop'unu günün dibi yerine daha yukarı koyduğu için stop oldu: dar stop'un bedeli.
- [7:48] 2022'den beri neredeyse hiç işlem günü atlamamış; sürdürülemez diyor. Ekrana bakmamak pozisyonu tutmayı kolaylaştırdı.
- [17:20] Küçük şirkette aradığı: piyasa değerine göre çok yüksek hacim + güçlü hareket (QUBT?, PENG).
- [18:59] Mega yarı iletkenlerin eğimi dikleşiyor; yeni semi girişinin isabeti düşer.
- [51:00] TE (güneş/veri merkezi) aldı, kalan 1/4'ü AVWAP'a çekilmede tamamladı. INTC, HOOD uzun tutmak istediği girişler.
- [1:05:56] Aynı hissede tepeden değil küçük geri çekilmede almak stop'u yarıya indirir; uzun vadede büyük fark.
- [1:18:24] Kurulum kalitesine göre risk az değişir (%0,2-0,3), yarıya/iki katına nadiren.
- [1:20:30] Boyutu gerçekleşmemiş kârın yarısını sayarak büyütür (10 bin → 20 bin olduysa 15 bin üzerinden).
- [1:24:44] Ekim 2020'de başladı, küçük hisse/SPAC'lerle hesabı üçe katladı, Şubat 2021'den sonra ~%50 düşüş.
- [1:39:15] IWM'in önce tepe yapması genişlik için olumlu. [1:49:19] Day trade ve opsiyon denedi, uymadı.

## 12 Haz 2026, Shopping spree (1:37:19) (`HnKJ8ZCARwE`), tam

- [4:23] Dün QQQ başarısız aşağı kırılım yaptı, 60 dk 9/21'i geri aldı; aynı mumda HOOD ve INTC aldı. Dünün hareketi "teyit".
- [38:49] Bugün "alışveriş çılgınlığı". [47:22] İki günde ~%50 short'tan ~%250 long'a; risk işlem başı %0,2-0,4, stop ≤ ~%2.
- [42:08] Aralık içinde almayı sever: en dar stop orada. [43:14] ENPH 9/21 altında ama haftalık 9 + eski tepe için erken aldı.
- [50:28] Agresiflik gerekçesi: IWM gücü, SNDK'nın temiz kırılımı, küçük-orta-büyük her grupta lider var.
- [51:30] **Progressive exposure eleştirisi:** V tipi dönüşlerde kademeli yüklenmek geride bırakır; uzun tabandan (Kasım-Ocak gibi) çıkışta ise mantıklı.
- [57:38] Sohbette kimse dip alımından söz etmiyor; tepede herkes soruyordu (karşıt duygu işareti).
- [1:03:34] Kesinlik arama; kırılımdan sonra bile bilemezsin.

## 10 Haz 2026, Too volatile (1:23:02) (`E24lil89pj8`), tam

- [3:02] QQQ haftalık 9 + günlük 50'ye döndü. OKLO ve MRVL short; bugün yeni işlem yok.
- [11:43] Dün SQQQ long, SOXL short, QBTS short; hepsini gün dibinde kapattı. [1:01:32] Gerekçe: AVWAP + 30 dk 50'ye yükseliş, hisseler düşen EMA'larda.
- [28:20] Orta vadede boğa, kısa vadede bekliyor: 60 dk 9 altı, oynaklık yüksek. Long için önce oynaklığın düşmesi ve 60 dk 9'un alınması.
- [33:46] Stop'u nadiren oynatır; stop gap/kara kuğu için koruma, satış ise isteğe bağlı.
- [46:30] QQQ EMA'ların arasında "ortada kalmış" ise hisse grafiği iyi olsa da short'tan kaçınır.
- [51:15] Çalışmayı hafta sonu yapar, en çok kayıplara bakar. Son günlerde ~20 kayıp işlem onu perşembe boyut küçültmeye itti.
- [57:50] Zirveden ~%20 düşüştü; dünkü short'larla ~%6-7'ye indi.
- [1:04:17] SOXL short'u tercih nedeni: ucuz SOXS'ta makas geniş, yatayda kaldıraçlı long ETF'nin erimesi short'a yarar.

## 5 Haz 2026, Holiday time (1:21:56) (`4anepWcpjKw`), tam

- [3:36] QQQ 9 EMA altına iniyor, ivme kayboluyor. [7:31] Long'dan hemen short'a dönmek istemiyor: Aralık'ta iki yönü oynayınca ceza gördü.
- [22:43] "En iyi gösterge" arama; %80 fiyat, %20 hacim.
- [24:50] Uyarılar: MRVL +%30 gap ve dev hacim, ARM ve MU 50 EMA'nın ~%50 üstünde. "En erken liderler ~%2.000 yaptı, sonraki çekilme gerçek dönüş olabilir."
- [34:50] Düzeltmede dayanan hisseleri not et (MRVL Mart'ta öyleydi).
- [52:36] Sohbet dipte sessizdi, şimdi herkes çekilme almak istiyor.
- [1:02:13] OKLO'yu shortlar: haftalık 9<21<50, eski tepelerden ret; piyasa uzamışken geride kalan hissenin kırılımı alınmaz.
- [1:09:20] NBIS kalan yarısını 9 EMA altı kapanışta satar, 200'e kadar geri vermez.

## 4 Haz 2026, Reducing exposure (1:03:02) (`95WOMXyL0aU`), tam

- [3:23] İlk gerçek satış: NVDA kırılım günü dibi altında; MRVL günlük hacmi 35 milyar $, piyasa değerinin 1/10'undan fazla, 50 EMA'nın ~%50 üstü. ONDS/ASTS'te büyük yeşilin ardından aynı boyda kırmızı mum.
- [9:54] Panik satış yok: açılış sıçramasını bekleyip zayıfları (QBTS, IONQ, IREN) sattı; güçlüleri (SNDK, MU) 9 EMA ile taşıyor.
- [10:55] "Kilitli düşüş" olasılığına hazırlık. [32:44] ARM'ın Nisan'daki bir aylık yatayı da mümkün.
- [34:54] Fark: yükseliş 2 aydır sürüyor, güç başka sektörlere yayılmıyor.
- [37:42] Altın/gümüş short'u için düşen 50 EMA'ya sıçrama bekliyor.

## 2 Haz 2026, Sizing up (1:54:30) (`HM79DK83psE`), tam

- [3:50] Dünkü ayı görüşü yanlış çıktı; "ayı hissetmeye başladığımda hep erken davranırım".
- [16:59] Kovalamaz, 5 dk çekilme bekler. RGTI ve diğer kuantumlarda birkaç stop.
- [43:37] MRVL iki dağılım günü sonrası +%25 gap: fiyat haklı.
- [51:25] Uzamış liderler ana listede değil, takip listesinde; ana listeye yalnız işlem yapılabilir olanlar girer.
- [1:31:49] **Boyutu yavaş büyütme:** hesap 10 bin → 12-13 bin olunca risk hâlâ 100 $, sonra 110; 20 bin'de 200 değil ~150 $ (%0,75). Neden: en iyi girişler hareketin başında; sonrakiler daha kalitesiz. Ayrıca düşüşte küçültmek kolaylaşır. Eski en büyük hatası düşüşte boyut küçültmemekti.

## 1 Haz 2026, Too early to short (1:13:38) (`NEKGnleAErc`), tam

- [13:05] QQQ/IWM çekilme günü: IWM günlük 9 + eski tepe + gap'te. Amaç yeni pozisyon değil, yönetimi göstermek.
- [15:17] Liderler çok uzamış: DELL 50 EMA'nın ~%50 üstü, ARM düz yukarı. Siberi tümüyle kaçırdı.
- [18:19] TSLA (9 altı) ve GFS'yi kapattı, MU'nun bir kısmını güce sattı; pozisyonları teker teker azaltıyor.
- [46:54] OKLO kırılımını almaz: aynı grafik yükselişin ilk haftalarında alınırdı.
- [57:43] ARM short denemesi küçük kayıp; RGTI Ekim 2025'te erken shortlama dersini hatırlatıyor.
- [1:03:25] Güce satıp gerekirse yeniden almak, 9 altı kapanışı bekleyip ~%20 geri vermekten iyi (kaldıraçlıyken bütün pozisyonlar birlikte düşer).

## 28 May 2026, Another up day (1:57:34) (`KIConi96jLo`), tam

- [3:05] NBIS yükselen trend çizgisi/9'dan yeni zirveye; UMAC 1,5 yıllık tabandan EP tarzı gap: uzun taban kırılımını seviyor. INFQ'ya alım gücü kalmadı.
- [59:03] EP dahil her kurulumda stop %1-2: günün dibi, mum dibi veya AVWAP altı.
- [1:09:52] Kısmi satış mı, tam taşımak mı: yazı-tura at, sonra değerlendir. Silkelenen biri için güce satış daha iyi.
- [1:19:47] Hızlı hissede limit emir + %2 altına stop da olabilir.
- [1:27:26] En iyi dönemde olabildiğince agresif ol; "tepe tahmini yerine fazla boğa olmayı tercih ederim".
- [1:35:18] 1998-2000 karşılaştırması: QQQ 150 EMA'nın ~%15 üstünde; Ekim 1998'den sonraki ilk bacak %26-27'de, balon tepesi ~%28-30'da bitti. Sonrası %80'lik, 2+ yıllık düşüş: hazırlıklı ol.
- [1:43:38] Başka işlemcilerin yorumlarını okumak işlemini belirgin bozmuş.
- [1:49:42] Kazananı tutmak 1-2 günde öğrenilmez: beşte birini tutmayı başarınca önemi anlaşılır.

## 26 May 2026, Chasing the gap-up (2:23:33) (`yvaMXQfOEWI`), tam

- [4:21] Yine yukarı gap; toplu coşku yok, sosyal medyada şüphe var. "On yılda bir gelen piyasa olabilir."
- [40:52] AAOI ve MXL stop; yukarı gap gününde giriş zor.
- [1:00:49] Yukarı gap'i **bilerek** kovaladı: kâr tamponu var, 1-2% toplam riskle düz yükselişi yakalama denemesi. İsabeti pullback'ten düşük, biliyor.
- [1:18:21] QCOM rallinin ilk lideri değildi, 1999 başında sonradan katıldı ve bir yıldan kısa sürede ~%2.000 yaptı.
- [1:38:32] FLY cuma girişi örnek: dar ve güçlü kapanış, önceki günün tepesine yakın açılış, 1 dk AVWAP geri alması.
- [1:57:44] Aynı temada çok pozisyon: şirkete özgü riski dağıtmak için.
- [2:01:04] 2025 kaldıraçsız ~%300-400 olurdu; kazancın yarısından fazlası kaldıraçtan. Hareket sonunda ~%300-350 yüklü. Alım gücünü zorlamak genelde hareketin sonuna denk gelir.
- [2:05:02] Yeni pozisyon boyutunu eski boyutta tutar, gerçekleşmemiş kârla büyütmez: (1) geç girişte isabet düşer, (2) dönüşte kayıp büyür, (3) büyük yeni kayıp eski kazananları panikle sattırır.
- [2:12:03] 10 kayıp üst üste: 1-2 gün ara, küçük başla (%0,3 ile 10 kayıp ≈ %3). Düşüşte risk artırmak 2024'teki en büyük hatası.

## 22 May 2026, Be open-minded and curious (1:03:37) (`tbiHNd4CNRk`), tam

- [13:16] QBTS, GFS ve altyazıda adı anlaşılmayan bir hisseden (?) %15'er güce sattı; yeni işlem yok (ilk kez tüm gün).
- [27:44] Kırpma: tam ya da kısmi ikisi de doğru, sonradan değerlendir. 9'dan çok uzayanda %20 geri çekilmeyi taşımak zor, kırpmak gemide tutar.
- [31:57] Pullback teyidi için 60 dk 9 EMA; 30 dk/2 saat de denenebilir.
- [33:58] En iyi ödül destekte ilk dokunuşta; güçlü hisse desteğe "dokunup gider". EMA çevresinde günlerce oyalanıyorsa güç kaybı.
- [43:07] Rallinin ilk günü yeterince pozisyon aldıysa 3-4. gün ekleme yapmaz.
- [47:43] IPO'lar duygu göstergesi: PLTR'nin %300'lük IPO koşusu (2021) tepeyi işaret etti; IPO sonrası düşüş/taban (CBRS) boğa için iyi.
- [52:42] Yöntemi geliştiren iki özellik: açık fikirlilik, merak.

## 21 May 2026, Kristjan influence (2:14:38) (`-5l8H8TBF5s`), tam

- [5:29] Endeks aşağı gap, hisseler yeşil: 1 dk/açılış kırılımının isabeti yüksek gün. [42:16] Endeks destekte açıldığında sıçrama hisseyi de taşır.
- [13:46] QBTS piyasa emri ~%4 kaymayla doldu; stop günün dibine, istemeden %1 risk.
- [27:40] Kriptodan ilgisini kaybetti: çoğu düşen 9/21'e dönüyor.
- [52:51] CRWD'de geriye bakış: en iyi üç giriş (21 + haftalık 50; 60 dk EMA'lar + AVWAP; 9 + eski tepeler). Düz yükselişte her günün dibi öncekinden yüksek: gün içi giriş + stop günün dibi alternatif (INTC'de de).
- [1:02:18] Dibi tahmin etme, destekte tepki ver. [1:06:49] Seri yeşil günlerin en iyi girişi 1-3. günde; 4. günden sonra istemez.
- [1:20:30] **Kullamägi'den aldıkları:** (1) girişten önce stop'u belirlemek ve sıkmak (%5-8'den ~%3'e), (2) likit, hızlı, düzenli hisse, (3) tema, (4) 10/20 EMA takip çıkışı, (5) parayı yüzdeyle düşünmek: hesabı büyütemeyenler rakama takılır. Herkesten bir iki şey al, kopyalama.
- [1:34:06] Boyut güncel hesaba göre, gerçekleşmemiş kâra ~%10 indirim. Yük ~%250. Hacim eşiği 200 M $ (3-5 gün ort.).
- [1:50:20] ENPH'yi bulma yolu: önce grup (FSLR, SEDG) güçlendi; ENPH ~%90 düşmüş ama hâlâ likit. CVNA 2023 örneği aynı: dipte likit kalan ezilmiş hisse sert döner (kesin kural değil).
- [2:11:35] Stop'u yıllar içinde %7 → 5 → 3 → 2 → 1'e, giriş becerisiyle birlikte sıktı.

## 20 May 2026, Aggressive exposure (2:18:20) (`603RKPXwd3Y`), tam

- [3:40] Geçen hafta hastaydı; AEHR kârı sıfıra döndü, pozisyonların çoğu stop. Pazartesi 21'den aldığı ARM'ı salı panikle sattı.
- [11:30] Altın/gümüş haftalık düşen 9/21'e sıçrarsa short adayı.
- [14:34] ENPH silkelenmesi: kırılım yerine pullback'e odaklanma nedeninin bir örneği.
- [46:10] IREN, CIFR haftalık 9/21'e çekilme. [52:42] Endeks düşerken hisse kırıyorsa (büyük resim boğa) gir. [1:10:30] Gün boyunca ~8 pozisyon, "çok agresif".
- [1:14:16] **Düşüşün dersi:** ralli boyunca neredeyse hiç güce satmadı; geri çekilmede kârın büyük kısmını verdi, iyi girişleri de panikle sattı. Karar: bir kısmını güce sat, kalanını çekilme boyunca tut. Bu hem alım gücü hem zihinsel sermaye bırakır.
- [1:26:25] V dönüşlerde progressive exposure eskisi kadar uygun değil; günde 2-3 yerine 4-5 pozisyon, daha küçük riskle.
- [1:37:51] Bugünkü bütün stop'lar ≈ hesabın %4'ü.
- [1:44:59] QQQ yükselişten sonraki **ilk** 50 EMA çekilmesi en güçlüsü. Alımlar hemen stop olursa tepe olasılığı artar.
- [1:52:30] Pozisyona ekleme yapmada kötü: ortalama maliyet yükselir, %25-30 pozisyon zaten büyük.
- [2:08:20] Seçim: ideali günlük 500 M $+, piyasa değeri 10 milyar $+; sonra haftalık grafik.

## 12 May 2026, Finally (1:55:22) (`RA5jmPfRk8k`), tam

- [3:41] İlk çekilme günü; FLY'yi 9 + AVWAP'ta (36) aldı, stop oldu. [22:53] MU/SNDK'nın yatay kalması parabolik olmasından iyi.
- [38:59] Çekilme günü panik değil, göreceli güçlü hisseleri ve destekleri bulma günü. [48:55] QQQ 9'a gelirse giriş arayacak.
- [54:00] Gerçek coşku grafikten değil **hikâyeden** anlaşılır ("herkes bu şirketi kullanmak zorunda" tarzı).
- [57:49] Emirleri tek parça verir; hesap büyürse yarı yarıya bölmeyi düşünüyor.
- [1:03:18] Hesaba eklediği para: 1K + 5K dışında ~6-8K (USIC için 20K eşiği).
- [1:19:35] CRWV'yi alım gücü yetmediği için kaçırdı.
- [1:30:41] O gün hesap ~%10 aşağı; [1:34:59] sakin kalmak deneyim işi. Eski büyük hareketlerin hepsinde iğrenç kırmızı mumlar var (OPEN, MSTR).
- [1:41:17] Kâr tamponu varken geri vermeye razı; düşüşteyken güce satışta daha agresif olur.
- [1:46:30] Aynı gün çok kurulum varsa: işlem başı riski düşür, girişi hassaslaştır. 5 girişin 5'i de stop olursa bu alarm.
- [1:51:20] Destekte açılan hissenin desteği yeniden test etmesini istemez; hemen uzaklaşmalı.

## 11 May 2026, Free money market (2:10:21) (`NhlSoNsb5vg`), tam

- [7:39] Kripto haftalık 9 üstünde ilk kapanış + ertesi gün hafif çekilme = giriş zamanı. ENPH/güneş grubu güçleniyor.
- [33:50] APLD örneği: 9 EMA + 60 dk EMA + eski tepe, 1 dk kırılımı, stop ~%1-1,5.
- [44:51] En boğa senaryo: liderler tepede yatay kalıp 9/21'i bekler, geride kalan sektörler yetişir.
- [49:23] **Yılın büyük hatalarından:** ARM'ı (?) 215'te "yavaş" diye sattı, sonra hızlandı. 27 Nisan'da neredeyse her şeyi sattı. Neden: uzama korkusu + yüksek yük + o günlerde açtığı yeni işlemlerin üst üste stop olması. Ders: yeterince yüklüyken yeni işlem açmayı azalt. Tek yararı alım gücünün açılması oldu.
- [56:03] Silkelendiği hisseyi daha yüksek fiyattan geri almak sorun değil.
- [1:05:29] ~10K HKD ile başladı; ilk üç yıl hesap <5K $; öz sermaye zirve yapınca 2023-24'te ~10K $'dan biraz fazla ekledi. [1:08:32] Şubat 2021 zirvesinden %50 düşüş, geri dönüş ~2 yıl / ~500 işlem günü.
- [1:10:41] İlk 6 ayda gün içi işlem denedi, olmadı.
- [1:18:10] "Tracking" listesi: en popüler/lider hisseler (piyasa göstergesi olarak) + haftalığı iyi, günlüğü henüz hazır olmayanlar.
- [1:25:38] Kırılımdan pullback'e geçiş kademeli: 2024'ten beri piyasa hızlı, dar taban azaldı; dar stop da pullback gerektiriyor.
- [1:33:16] Kitaplar: Peak Performance (Stulberg/Magness), Minervini, O'Neil, Darvas, Reminiscences, Brian Shannon.
- [1:47:49] Pullback'te hangi ortalama değil, **kaç desteğin üst üste geldiği** önemli; hisse ortalamalara gerçekten tepki vermeli, çok fitilli/kesik hareketli (FSLR) olmamalı.
- [1:56:22] İşlemlerin ~%95'inde boyut stop'tan; ~%5'inde yüksek inançla daha büyük risk: altın/gümüş short'unda hesabın %1-1,5'i.
- [2:07:38] Kendi tepe işareti: "bu 1.000'e, 2.000'e gider" demeye başlaması; yat/süper araba konuşmaları, yeni kaldıraçlı ETF'ler.

## 8 May 2026, Not euphoric enough (2:02:35) (`HbBRhvwW6tM`), tam

- [8:44] AAOI'yi bilançodan önce kapattı: tampon yetersizdi. Ertesi gün +%10 açıldı.
- [15:15] MSTR ve CRCL'yi sattı: BTC haftalık 21'den dönüyor gibiydi, ETH günlük 9 altında; hızlı itiş istiyordu. [1:03:24] Kripto toparlanınca "belki silkelendim"; kurulum oluşursa geri girer.
- [45:54] MU/SNDK'da art arda 2-3 yukarı gap olursa kısa vadeli tepe için temkin. [47:57] QCOM 1999: hacimli çift gap'ten sonra bile 9'a çekilip +%100 daha yaptı. "Ayı olabilirsin ama erken short'lama."
- [1:13:55] TSLA planı: 4,5 yıllık taban, haftalık yükselen dipler, EMA'lar sıkışık, günlük undercut&rally sonrası ilk yüksek dip. EMA sıkışması → trend başlangıcı.
- [1:20:32] Sosyal medyaya işlem sırasında bakma; hafta sonu dönüp kendi görüşünle karşılaştır.
- [1:34:10] Yükselişin başında az kırpar. Kırpma yerleri: günlük/60 dk aşırı uzama, doldurulmamış aşağı gap (TSLA ~470). İlk birkaç kazananda biraz satıp tampon kur, sonra daha büyük tut. Uzun tabandan yeni çıkan daha çok, %60 yapmış bayraktan alınan daha az tutulur; short'lar çabuk kapanır.
- [1:45:20] Pozisyon çoğunlukla %25-28, TSLA ~%30-35; ekleme çok nadir.
- [1:46:21] Kayıp serisi sonrası: Aralık'ta %26 düşüş yaşadı (o sırada risk %0,5), Ocak'ta %0,2-0,3'e indi; 2-3 pozisyon stop'tan hızla uzaklaşınca normale döner.
- [1:49:56] Ralliyi düşüşteyken kaçıran: önce ara ver, çekilme bekle. Düz/hafif artıdaysa seçici işlem yapabilir.
- [1:54:08] Çıkış kuralı işlemden **önce** konmuşsa erken çıkış hata değildir; sonradan kural iyileştirilir.
- [2:02:22] QQQ mart dibinden +%25: ne çok boğa ne çok ayı; yeni gap'lerde boyut küçült.

## 5 May 2026, Back on margin and many yapping (2:14:03) (`cu2qxjXIfPc`), tam

- [3:07] Perşembe-cuma-pazartesi yeniden kaldıraçlı yüklendi (~%200+). Baş fikir TSLA: ortalamalar sıkışık; 150/AVWAP altında kırılım yerine 9 EMA çekilmesini bekledi. AVWAP/410 üstüne gap olursa EP gibi alır.
- [14:12] İlk 15 dk'yı atladı; CIFR'de çekilme bekledi.
- [35:48] Girişler: MSTR (BTC haftalık 9 üstünde kapanış, günlük 9'a çekilme, 60 dk 9 üstü kapanış); MRVL (QQQ gün içi kırarken dar iki mumun kırılımı); AAOI (AVWAP + 9, 5 dk mum); NBIS (AVWAP + eski tepe, 60 dk 9 üstüne gap, açılış tepesi); QBTS (önceki gün üst fitilinde açılış, önceki tepe kırılımı); AFRM (9'da undercut & rally, 5 dk).
- [55:12] INTC'de erken girip stop oldu, sonra +%30: yarı iletken ETF'nin 9'a gelmesini beklemeliydi.
- [57:16] Liderler dinlenirken diğer sektörler tutunuyor mu: asıl sağlık testi.
- [59:49] AVWAP çapaları: (1) uzun tabanın tepesi, (2) son küçük tabanın tepesi, (3) son yükselişin dibi. (1) ve (2)'nin üstüne çıkmak "iki aşamalı doğrulama"; iki AVWAP + eski tepe üst üste binerse güçlü giriş.
- [1:18:49] Bilançoya taşıma: stop'a göre ~%5 tampon, küçük şirkette ~%10 veya önce biraz sat; hissenin eski bilanço tepkilerine bak.
- [1:22:15] Yükseliş başında nadiren kırpar, kırparsa %15-20, kural yok. Rallinin ileri aylarında (Eylül 2025 gibi) güce satışta çok daha agresif.
- [1:36:07] USIC hedefi: 5 yıl üst üste katılmak, mümkünse her yıl üç haneli; şans olmadığını göstermek ve hesap vermek için.
- [1:46:20] Üç haneli getiriye geçişin nedenleri: risk yönetimi, kendi işlemlerini inceleme (giriş sonrası lehte mi, çıkış sonrası aleyhte mi gitti), körü körüne kopyalamama. Önce tek tarzda kârlı ol, sonra diğerini ekle.
- [2:07:28] Kaldıraç toptan değil kademeli: 3-4 işlem çalışınca 2-3 tane daha.
- [2:11:32] Traction sonrası endeks uzamışken açtığı işlemlerin isabeti düşük; yeterince yüklüyse ekrandan uzaklaş.

## 29 Nis 2026, No trade (1:17:26) (`vN8yKUoA7gs`), tam

- [4:39] Petrol yükselirken EP kırılımlarını kovalamadı; bütün gün izledi. Aralık'ın dersi: zor dönemde az işlem, short'ta erken davranma.
- [17:00] Hacim alt sınırını 100 M $'dan ~200 M $'a çıkarmak istiyor; 1 dk mumlar düzgün olmalı; ADR <%4 istemez.
- [25:32] Aynı bull flag iki hafta önce alınırdı: grup (HOOD, yazılım) zayıf, haftalık 21'den dönüyor.
- [52:05] Zayıflığa satışın kötü örneği (YSS): 9 altı ilk kapanıştan önce ~%20 verilir; küçük şirkette güce satış tercih.
- [58:38] Uzun tutma kararı = kalan yukarı potansiyel / verilecek kâr oranı; karar çekilme **başlamadan** verilmeli.
- [1:05:49] Zirveden düşüş %10-15.
- [1:13:13] IWM, büyük düzeltmelerden önce QQQ'dan önce zayıflar (2024 sonu-2025 başı örneği); yine de ağırlık QQQ'da.

## 28 Nis 2026, Dip buys not working (2:26:42) (`p59drmcumy4`), tam

- [2:52] Dün her şeyi satıp nakde geçti; bugün 9 EMA'ya ilk çekilmeyi almayı denedi, 5'ten çok stop (ONDS birkaç kez, FSLY, IONQ).
- [3:57] Altın/gümüş short'unda 50/150'nin yaklaşmasını beklerken kaçırdı.
- [1:03:12] Risk %0,3-0,4, bazen daha az; pozisyon tavanı %30-35.
- [1:06:35] Kâr büyüyünce yeni boyutu hesabın %80-90'ı üzerinden hesaplar.
- [1:22:00] Düşüş olağan hâldir (NVDA da yıllarca zirvesinin altında kaldı). Güce/zayıflığa satış dengesi kişiliğe göre.
- [1:29:28] Büyük kârdan sonra düşüşü hemen geri kazanma isteği yılı bozabilir. 5+ stop = birkaç gün az işlem.
- [1:49:30] 2024'teki %35 düşüş: düşüşteyken riski **artırdı**, intikam işlemi yaptı.
- [1:58:47] Kurulumdan çok tema + genel piyasaya bakıyor; tarzı giderek takdire dayalı.
- [2:13:36] Kaldıraçlı tek hisse ETF'si kullanmaz: dar stop'u mümkün kılmıyor.
- [2:18:58] İyi giriş testi: stop olduktan sonra fiyat aleyhte devam ediyorsa stop işe yaramıştır. [2:22:07] Gap gününde ilk düşüş satış değil alım fırsatı olabilir.

## 27 Nis 2026, Short term extension and oil strength (1:25:26) (`297D7gVsLY4`), tam

- [1:08] Kripto 150'den döndü; MSTR'yi sattı. [30:00] Yarı iletkenler mart dibinden +%50, haftalık çok uzamış; kâr alma haftası dedi, birkaç pozisyonu daha kapattı, üçünü tuttu. "Belki 2026'nın en büyük hatalarından olur" (11 Mayıs'ta öyle saydı).
- [36:10] 1998 benzetmesi: 3 ay yatay, sonra 9 üstünde 3 aylık, endekste %70-80 kilitlenme rallisi.
- [49:21] Bir hisse saatler içinde ~%50 düştü: küçük/mikro şirkette gap riski, rastlantısallık.
- [1:00:16] Petrolde boğa ama almadı: hedef getiri küçük, hisse long'larıyla birlikte yönetmek kararları karıştırır.
- [1:02:18] Zaman dilimleri: günlük yön ve uzamayı söyler; short/ortalamaya dönüş girişi 15 dk'da 9 EMA reddinden.
- [1:11:08] Fikirleri genelde günler-haftalar erken; haftalıkta önceki mum tepesinin aşılıp geri dönmesini (overshoot) görmek ister.

## 23 Nis 2026, Halted (1:47:07) (`ooGFDI2AZ0M`), tam

- [1:49] CAR: ders kitabı gibi parabolik son (dev hacim, son gün yukarı gap, düz dönüş). Short'u alamadı. Parabolikte en güvendiği gösterge hacim.
- [16:00] İlk 15-30 dk beklemeyi kendine hatırlatıyor; o dilimde isabeti düşük (NOK stop).
- [24:47] Yavaş kazananı satıp hızlı yeniye geçmek: [47:37] deneyimine göre çoğu kez eski pozisyon yürür, yenisi stop olur. Elindekini tutup yeniyi kaçırmak daha az pişmanlık.
- [33:08] INTC bilanço sonrası aşağı gap yaparsa 21'de pullback alımı.
- [38:22] CAR'da parabolik **long** için aradığı: 1/5 dk'da hacimli, %5-10'luk ivmelenen son düşüş, tercihen 250 veya altı. Gelmedi, sürekli devre kesti; "beklemeye değmez" deyip işlem yapmadan bıraktı.
- [59:57] EMA'ların birbirine çok yakın olduğu tabanları sever (COIN).
- [1:04:44] Küçük kayıplar alım gücünü de tüketir.

## 22 Nis 2026, Manchester is green (1:31:45) (`70HSadiCjPw`), tam

- [8:32] CAR'da ödünç hisse yok, short açılamadı.
- [29:27] COIN ve BMNR'yi 1 dk kırılımıyla aldı (COIN 21 EMA çekilmesi).
- [43:25] Bir hisseyi 7 haftadır tek adet satmadan tutuyor; yılın en büyük gelişmesi sayıyor. [44:59] AAOI'yi eskiden satardı, şimdi bekliyor.
- [46:15] Adet yerine **dolar hacmi**: aynı adet hacimde CAR 8 milyar $, XNDU ~600 M $.
- [55:27] 2021 MARA anısı: stop emri koymadı, kayıp planlananın 2-3 katı oldu.
- [1:00:08] Nisan V dönüşü: kötü piyasada büyük düşüş yaşayan ya da bırakan bu dönemi kaçırdı; hayatta kalmak ödüllendirilir.
- [1:15:17] Altında neden short: ~2 yıllık yükselişten sonra ocak sonunda doruk, tek günde ~%10 düşüş (ADR ~%3). BTC örneğinde de benzer dorukların ardından ~3 yıl zirve görülmedi. 150 EMA'nın yaklaşmasını bekliyor.
- [1:24:33] Yarın da yukarı gap olursa güce satıp yeni pozisyonları finanse etmeyi düşünebilir.

## 21 Nis 2026, CAR absolute cinema (2:00:58) (`px4qapfqQ9E`), tam

- [4:48] Günün tek fikri CAR short'u. 7 Nisan'dan beri yeşil günler hep aşağı/yatay açılışla başlamıştı; bugün ilk yukarı gap = ivmelenme.
- [11:51] Aradığı teyit: 5 dk mumda >100 M $ hacim. [30:35] 5 dk mum tepesi stop; marj yüzünden pozisyon ancak ~%15.
- [38:06] Kâr hedefi sırasıyla saatlik 50, günlük 9 EMA.
- [1:00:14] Devre kesme yüzünden stop emri çalışmadı. [1:20:54] Yanlışlıkla al tuşuna bastı, ~%0,4 kayıpla kapandı; iki kez daha denedi, stop. Hisse iki gün sonra çöktü (yön doğru, zaman erken).
- [7:33] NET ve CRWV'yi dün 9 EMA / saatlik 50 çekilmesinden aldı. CRCL: dolmamış gap'i doldurup geri alma.
- [12:54] Kendi girişinden şüphe duymaya başlaması dönüşün yaklaştığının işareti olabilir (yarı şaka).
- [45:28] QQQ iki haftada +%12.
- [53:39] BMNR'yi cuma sattı (en zayıf kripto + endeks uzamış), COIN stop'unu başa başa çekti.

## 15 Nis 2026, Sit-out power (involuntary) (1:54:38) (`6jYbU2k6gBc`), tam

- [35:15] Risk geçmişi: 2020-21'de ~3.000 $ hesapla %1-2; 2022-23'te %0,5. Stop %5-7'den daraldıkça %25 pozisyonu daha az riskle kurabildi. [39:30] 2025'te ~1.100 işlem.
- [30:00] Düz yükselişten sonra EMA'ların yetişmesi için 1-2 hafta gerekir.
- [45:47] Spekülatif/düşük fiyatlı hisseler rallinin **son** döneminde iyi çalışır (RGTI Aralık 2024); en az 300 M $ hacim.
- [1:07:26] Ekleme yapmada rahat değil: eklemenin stop'u ilk pozisyonu da erken sattırıyor.
- [1:21:55] Seçim sırası: sektör/tema (grafikten önce gelir) → ADR → likidite.
- [1:26:34] Zihinsel sermayeyi koruyor. Aralık'ın %26 düşüşü yüzünden Ocak başındaki SNDK kırılımını kaçırdı.
- [1:33:38] "Hacimsiz yükseliş tehlikeli" tezine katılmıyor; geçmiş dip dönüşlerine bakıp kendin doğrula. Kırılım alırken hacme bakmıyor.
- [1:37:25] **MRVL long gerekçesi (mart sonu):** piyasa aşırı düşmüş, IWM haftalık 50'de, petrol tepe yapmış → dip arıyor; MRVL bilanço sonrası yükselen diplerle göreceli güçlü; haftalıkta uzun tabandan kırılıp 9/21'e silkelenme; >1 milyar $ hacim. Giriş günlük 9 EMA çekilmesi.
- [1:50:12] Marj yüzünden CAR short'u açılamadı; almış olsa stop olurdu.

## 14 Nis 2026, Selling into strength (1:35:39) (`auNHhMtknWw`), tam

- [5:43] MRVL 9'un ~%15 üstünde: %15 satmayı planladı; [35:19] NBIS'ten %15 sattı, MRVL'yi kırpmayıp taşımaya karar verdi. Amaç en az 5 hafta tutmak; 2024 SMCI'yı erken satıp +%100'ü kaçırmıştı.
- [10:03] MSTR stop'una çok yakın açıldı: ilk 30 dk bekledi, zihinsel stop ile kabul ettiği kayıp %0,3 yerine %0,75. Geri aldı, tuttu. (İstisnai karar.)
- [14:12] GLXY kovalama: ilk çekilme gelmedi, 5 dk mum kırılımı, stop %1,3; +%20 gitti. ARM: açılış tepesi 1 dk.
- [22:31] Yeniden girişe sayı sınırı koymaz; duygu/breadth bozulmadıkça.
- [37:24] V dönüşte 9 EMA çekilmesi eninde sonunda gelir: sabır.
- [55:20] **Pullback short eleştirisi (izleyicinin SIMO işlemi):** (1) dönüş mumundan sonra hisse 9'u geri almaya çalışıyordu, dirençten hızla uzaklaşmalıydı; (2) haftalık güçlü yükselişte olan hisseyi short'lama; (3) en güçlü sektörde short isabeti düşer; (4) endeks 9'u undercut & reclaim yaparken short zamanı değil, 21 üstünde başarısızlık bekle.
- [1:16:40] BE örneğiyle ekleme ölçütü: maliyetin ne kadar aşağıda, mevcut pozisyon yüzdesi (%30'daysa ekleme yok), toplam yük (kaldıraçlıysa ekleme yok). EP gününde satmaz.
- [1:33:28] Küçük kayıplar bir sonraki çekilmedeki kararları bozar; "az çoğu kez çoktur".

## 9 Nis 2026, Premarket routine (2:07:53) (`4Kt7AtQ4Dto`), tam

- [3:05] Açılış öncesi rutini: taramalar → izleme listesinde olmayanları tek tek gözden geçir → soğuk sektör, dalgalı ya da az likit olanı ele; kararsız kaldığını (50/50) eklemez. Sonra üç liste (lider/orta/geride) baştan sona. [19:57] Orta listeden lidere terfi çoksa breadth iyileşiyor.
- [12:08] NIO 2020 örneği: uzayan daha da uzar; haftalık 9 EMA ile izlense hareket boyunca stop olmazdı. Zirveden sonra −%94.
- [22:52] CAR: stop'u dün saatlik mumun tepesine indirdi, küçük kayıpla kapandı.
- [33:56] UMAC (?) gibi ince/küçük hissede boyutu düşürür. [1:07:21] FSLY'de 9 altı undercut'ı beğenmedi; stop.
- [1:16:25] Petrol günlük 9'u geri alırsa piyasa için olumsuz.
- [1:54:17] Weinstein: 2. evrenin son bacağı en hızlısı.
- [1:57:26] Düzeltmeden yeni çıkılan dönem büyük boyutla uzun tutmanın en iyi zamanı; hiç satmadı.
- [1:59:42] ~%90-95 teknik; temelden yalnız tema/sektör.

## 8 Nis 2026, Huge gap-up and CAR short (1:55:53) (`oxkdLQZoef0`), tam

- [3:30] QQQ ~+%3 gap; açılış öncesi %5+ gap'li hisse sayısı rekor civarı. Gap gününde alım yok; dün (7 Nisan) alım günüydü.
- [5:41] Petrol: önceki tepeyi (116-117) kırma denemesi başarısız, 9 altı kapanış → USO short'u 5 dk mumda, ~10-15 saatte kapattı.
- [10:59] COIN stop'a ~%0,1 kaldı, dokunmadı: stop'a sadık kalmanın değeri.
- [13:12] Kripto 4 saatlikte 50'nin altına sarkıp mumu üstünde kapattı: mum **kapanmadan** karar verme.
- [16:53] ~%200 kaldıraçlı. [18:09] CAR short: 5 dk hacim 2021'den beri en yüksek; üç stop, dördüncüde tuttu. [1:00:52] En iyi yer AVWAP'ı ikinci kez test/aşma.
- [47:36] NBIS girişi: 113 civarı gün içi yatay kırılım + petrol 15 dk dönüşü + QQQ 9'da; %1 stop. Grafik kusursuz değildi, temaya öncelik verdi.
- [54:09] Marj ayrıca planlanmaz, 4-5 × %25 pozisyon kendiliğinden kaldıraçtır. [55:09] Haber/açıklama takip etmez; önceden bilinen olay çoğunlukla fiyatlanmıştır. Kötü habere rağmen düşmeyen piyasa boğadır.
- [1:13:14] Yeni trend yükselen 9'da destek bulmalı; bulmazsa düşüş/yatay olasılığı artar. [1:20:39] Alt zaman dilimi önce destek bulur, sonra üst.
- [1:33:20] Aynı fikirde deneme sayısına sınır yok; önemli olan girişin yeri. FOMO ile alçakta short açmak, üç doğru yerli stop'tan kötü.
- [1:52:54] İyi piyasada fikir değil alım gücü biter; FOMO'ya gerek yok.

## 7 Nis 2026, WTI potential double top (1:56:01) (`wTbuVPT4hc0`), tam

- [2:58] Aşağı gap; amaç long, ama kurallı stop'larını kaldırmadı. FSLY, DRIP, COIN/MSTR, SOLS stop; bazılarına 15 dk kırılımında tekrar girdi.
- [28:50] FSLY stop'unu günün dibi yerine fazla dar koydu, silkelendi: "açgözlülük".
- [44:13] "Doğru hisseyi hep nasıl buluyorsun" sorusuna: çoğunda yanılıyor.
- [52:58] İlk 15 dk makas geniş, sonra belirgin daralıyor: beklemek için ek neden.
- [1:15:57] Lider hisseler sağlamken 9'a çekilme günü long için iyi, daha çok deneme yapar.
- [1:24:56] Petrol short fikri: çift tepe + yeni zirve denemesinin saatlikte başarısız olması.
- [1:40:43] Hepsi stop olursa gün −%5; [1:44:09] bu onun tarzında olağan, −%10'da riski küçültür. Düşüşteyken güce satış artar ([1:35:24]).
- [1:51:15] Short'ta zayıflığa satış (kâr alma) her zaman iyi.

## 6 Nis 2026, Cryptos quietly setting up (1:50:05) (`SRbfFeUeWeY`), tam

- [4:17] Kripto 9/21 üstünde kapanıp silkelendi, kimse konuşmuyor → odak. 2022-23 örneği: iki kapanış, sonra 9/21'e çekilme, sonra düz yükseliş; ilk günlerde girmeyen giriş bulamaz.
- [21:14] Üç kripto pozisyonu (her biri ~%25-27, risk ~%0,3).
- [30:32] 2 Nisan perşembe planlanmış işlemleri: GLW (AVWAP + 21 + gap, 5 dk kırılım), FSLY (QQQ günün tepesini kırınca), DRIP (petrol/XOP short: düşen AVWAP'a gap). IWM'in göreceli gücü büyük düzeltme olasılığını azaltır; DELL ve MRVL kârda olduğu için long tarafa güven.
- [59:13] Güce satış aynı gün değil: kısmi satış, tutma becerisi gelişene kadar iyi eğitim aracı; hareketin 1-3. gününde tut.
- [1:17:10] Kırılımdan pullback'e geçiş: 2024'te fark etti, 2025'te uyguladı; hisseler destekte vakit geçirmiyor.
- [1:24:48] Küçük risk, gap'te 2-3 kat kaybı bile %1-1,5'te tutar.
- [1:27:17] Küçük hesap: aynı hisseler/girişler; <10K'da daha az işlem, %1-2 risk, yalnız en iyi fırsat olabilir.
- [1:33:14] İşleme girince sonucu kabul et; rahatsızsan riski küçült.
- [1:36:48] DELL'i haftalık 9'un altına/önceki hafta dibine stop koyarak uzun tutuyor. MRVL'de ise günlük 9 altı kapanış çıkış.
- [1:48:08] Değerli maden short'u için 9/21'in ikinci kez kaybedilmesini bekleyecek.

## 1 Nis 2026, A lot of talking (1:52:13) (`bhc3JMtKB9Q`), tam

- [7:03] Önceki cuma short'ların çoğunu kapatıp tatile çıktı, 3-4 küçük kayıp. [10:48] Dün (31 Mart) MRVL'yi aldı: yukarı gap'ten 9 + eski tepeye gün içi dönüş, 5 dk mum kırılımı; stop'a 4 cent kaldı.
- [12:48] DELL'i 10 Mart'tan beri tam pozisyon tutuyor (sabır eğitimi).
- [20:49] Tampon yoksa düşüş trendinde beklemek de doğru. Short'ların yararı: sonraki yükseliş öncesi tampon.
- [27:22] Heyecanlanma: 2022'de de sert tepkiler gelip tuzağa çevirdi. "Düşündüğünü değil gördüğünü işle"; long'lar stop oluyorsa zaman yanlış.
- [38:43] Uzun tabandan çıkanı, düz yükselen hisseye (CIEN) tercih eder.
- [40:45] Endeksin 9'a çekilmesini beklediği için GLW'nin 1 dk kırılımını almadı.
- [48:40] Kripto için önce günlük 9/21 üstünde kapanış şartı.
- [53:00] Küçük hesap bile günlük en az 50 M $ hacimli hisse seçmeli.
- [1:01:52] Neden long: IWM'in göreceli gücü + kurulumunu koruyan çok hisse. Zayıfları short'lamak da kârlı olabilir.
- [1:21:15] Düşüşte büyütme "ölüm sarmalı". Yöntem: en iyi işlemlerin hangi piyasada geldiğine bak; düzeltmede gelmediğini gör, beklemek kolaylaşır.
- [1:27:21] Kârlı olması ~2,5 yıl; ilk dönem gösterge/ICT videolarıyla zaman kaybetti.

## 21 Eki 2026, I missed (2:07:57) (`D6QDpPb2Pvg`), tam

- (Altyazı yok; metin yerel ses tanımadan, hisse adları hatalı olabilir.)
- [2:37] Yukarı gap; kripto short'u stop olacak gibi. Belirgin yön görüşü yok: yazılım, kripto, biyoteknoloji güçlü; yarı iletkenler düşen EMA'lara gap yapıyor. [9:43] QQQ için direnç 727 / saatlik 50, günlük 9 ve boş gap.
- [28:45] SOXX endekslerden çok zayıf; yarı iletken short'unda (izleyicinin sorusuna göre SOXS) gün içinde iki stop, sonra üçüncü deneme. [45:38] En iyi yer: AVWAP'ın 5 dk'lık aşılması (overshoot).
- [53:46] Stop yeri: 5 dk mumun tepesi; aynı mum 15 ve 30 dk'nın da ilk mumuysa daha anlamlı. Dar stop + küçük risk = kolay yeniden giriş. Çok dalgalı günde seri kayıp bedeli var; yeniden girişte iyi olmayan daha geniş koysun.
- [1:01:32] Durumsal farkındalık: sosyal medyayı/haberi kapat; her gün izleme listesini terfi/tenzil et. Şu an listesinin ~%50'si "geride" listesinde: endeks bunu göstermiyor.
- [1:23:06] Düşen 9/50'ye sıçramayı beklemek daha iyi giriş, ama hiç gelmeyebilir: takas.
- [1:25:17] Üçüncü denemeyi, hisse AVWAP altında kaldığı ve sektör anlamlı sıçramadığı için yaptı; tepeye sert itseydi yapmazdı.
- [1:45:15] "Bugün biraz zorluyorum"; [2:02:32] yine erken ve sabırsız olduğunu kabul etti.
- [1:59:13] Kripto için ideal: haftalık 9/21'e çekilme, sonra kırılım.

## 13 Mar 2026, No panic yet (1:20:21) (`0bvjF-T_3UE`), tam

- [3:51] Yalnız üç fikir: PG short, LITE short, UVXY long. Endeksler saatlik 9'a sıçrıyor; VIX 30 altında, tam temizlik için 40-50 bekliyor.
- [17:50] UVXY ilk deneme stop; ikinci de olmazsa üçüncüsü yok, çünkü zor enstrüman (getirisi ters ETF'den yüksek).
- [42:15] Destekten çekilmede iyi tepki hızlı V dönüş ve 9'un geri alınmasıdır; AAOI'de bu yok. DELL'i salı alma nedeni: 9 EMA çevresinde önceki mum diplerinin altına silkeleyip sert dönmesi.
- [48:45] Aralık/kanal içi al-sat tarzını incelememiş, bilmiyor; işlediği tek ortalamaya dönüş paraboliklerdir.
- [55:52] Petrolün tepe yapması piyasa dibinin işareti olabilir (105 ve 120 seviyeleri).
- [1:05:04] 2020'den beri bu kadar kesik (choppy) piyasa görmedi; 2022'de en azından çok günlük devam vardı.
- [1:08:25] Böyle piyasa hataları gösterir. Short sevmeyen yapmak zorunda değil; işlem yapmamak da seçenek, kendisi "kronik aşırı işlemci".

## 12 Mar 2026, Watchlist rules, AVWAP, GLD SLV shorts and more (1:59:34) (`ZBJU2uGgrg0`), tam

- [3:52] Kapanışlar: SOXS ve adı altyazıda anlaşılmayan bir short açılışta; SNDK saatlik 9 üstü ilk kapanışta (~555), WDC/STX 9 civarında; altın cuma, gümüş pazartesi (9 üstüne kapanış).
- [6:53] DELL long: 9 ve EP dibi bölgesi, 1 dk kırılımıyla girdi, stop oldu; AVWAP ve 1 dk 50'den sonra tekrar aldı. HPE'yi güce sattı: devamlılık az.
- [12:40] Çarşamba short'ları: IONQ (9 EMA), RGTI (21 EMA, ayı bayrağı), ASTS (tepe AVWAP'ı). [35:46] DELL'i stop'a kadar tutacak. [39:43] Altın ve gümüş short'una tekrar girdi (4 saatlik: ilk alçak tepe reddi).
- [59:30] Artık günlük tutmuyor, yalnız Excel. [1:03:19] YZ'yi sektör taraması için denedi, hisseleri yanlış sınıfladı; listeyi elle yönetmek daha bilgilendirici.
- [1:08:28] Yılbaşından beri ~+%40.
- [1:11:33] **Liste kuralı:** lider = fiyat > 50 EMA ve 50 > 150; geride = tersi; orta = arada. Kapanış sonrası (HK sabahı) hazırlanır: piyasa hareketsizken en rasyonel.
- [1:20:03] Kırılım ne zaman tutar: önce genel piyasa, sonra sektör, sonra hissenin EMA dizilimi, dağıtım izleri, haftalığı.
- [1:30:51] Altın/gümüş short tezi: ocak sonundaki hacim rekoru + parabolik dönüş; örnek 1980 gümüş/altın, VW 2021, BTC: ilk düşüşten sonra 9 altı kapanış ve 9'a her sıçrama giriş, 9 üstüne geçiş iptal.
- [1:40:17] 9 altında kapanışı bekleyip sıçramada mı gireyim: beklersen kaçırabilirsin, beklemezsen daha çok stop.
- [1:44:54] AVWAP fiyatın üstündeyse nereye konursa konsun dirençtir; altındaysa destek.
- [1:47:12] Pozisyon genelde %25-30; ADR ve küçük şirkette gap riski için daha az.
- [1:51:10] En etkili ders kendini tanımak; stop'u %5-8 → 3-5 → <%2-3 (2023-24), performans bundan sonra sıçradı.

## 5 Mar 2026, Should have skipped the first 15mins (1:31:33) (`WwGjyp-XC4I`), tam

- [3:13] Hazırlıkta biraz boğaydı (DELL iç gün, SOLS, PL) ama IWM −%1 gap ile açıldı; odak AVGO/SOXX short.
- [9:37] Dün IONQ short'unu kapattı, short'ların çoğunu tuttu; "bir yıl önce panikle kapatırdım".
- [27:01] AVGO short, [34:29] stop; [42:39] ikinci deneme de stop; [48:21] PL long stop; [49:34] NVDA short. İlk 15 dk'da fazla agresif, üç kayıp.
- [1:01:53] Az sayıda ortalama seç, onlarda kal; çok gösterge karar bozar.
- [1:14:58] Altın/gümüş short inancı eski paraboliklerin incelenmesinden geliyor: 1980 altını (+%350 vs bugünkü +%236), AMD 2024; hepsi düşüşte 9 EMA'ya sıçrayarak indi. 9 üstüne geçiş = tez bozuldu.

## 4 Mar 2026, GLD SLV pullback short (1:34:34) (`OaX6WjZhFaw`), tam

- [4:12] Yatay dikdörtgen içinde, yukarı gap; yeni işlem yok. [6:12] Altın/gümüş: ilk deneme gece seansında stop, 50 EMA'ya sıçrama + 15 dk kırılımında yeniden girdi. "Stop olsam da mutlu olurum, karar sağlam."
- [18:10] CRCL: bir ayda +%110, 150 + AVWAP'a gap: uzun pozisyonu burada satardı. Pozisyon **açmak** için direncin biraz üstünü bekler, **kapatmak** için daha gevşektir.
- [29:48] EP'de açılış aralığı kırılımından uzaklaştı, 5/15 dk'yı bekliyor. [34:09] EP tanımı: açılışta zaten +%5 gap; açıldıktan sonra yükselen EP değildir. [46:53] AAOI EP: 1 dk mumda %5 stop, ilk çekilmeden sonraki 5 dk kırılımı en iyisi.
- [1:07:48] Kapanış güçlü olursa stop'a gelmeden bir kısım short'u kapatacak.
- [1:22:08] NVDA 184-185 (gap/50 EMA) üstü kapanış, odağı long'a çevirir.
- [1:29:37] Düşen EMA'lara tek günlük sıçramayı pek short'lamaz; sıçrama genelde 2-3 gün sürer.
- [1:31:54] Aralık'ta long-short arası sürekli geçmek performansı öldürdü: şimdi bir tarafta kalıp teyit bekliyor.

## 3 Mar 2026, No idea (1:20:32) (`XKO5J22-_O8`), tam

- [4:11] QQQ −%2, IWM −%2,5 aşağı gap; dün güçlü kapanış çok kişiyi tuzağa düşürdü.
- [8:22] Metaller planladığı gibi kırılıyor; düşen 9'a sıçramada büyük short planı (bir aydır bekliyor).
- [20:10] WDC short'undan ~%25 kapattı. CRCL short'unda birkaç stop; [1:04:16] "biraz erken".
- [30:21] AMD short incelemesi: cuma günü EMA'dan uzakta girdi; bireysel hisse, sektör ETF'si gibi davranmayabilir. Girişi beğenmediği için kârda olmasına rağmen kapattı.
- [37:55] Açık short'lar: QBTS (haftalık 9), CRWV (bilanço aşağı gap'i, haftalık 9 kaybı), IONQ (50 reddi), ARM (?) (haftalık 50), WDC/STX/SNDK (9 kaybı + AVWAP reddi).
- [42:05] SNDK: bilanço sonrası yüksek hacimli doji ve haftalık 21'e bile çekilmemiş uzama. YZ/bellek hisselerinin bir kısmı yükseliş boyunca 50 EMA'ya hiç dönmedi, bazıları +%1.500'ü aştı; breadth daralıyor → şüphe.
- [46:28] "İşlemleri günler önceden planla": beş adım önde ol.
- [1:19:53] Önceki mum tepesi/dibi kırılınca kapanış beklemeden girer.

## 2 Mar 2026, Memory shorts (1:42:49) (`f2cY0ph_0FE`), tam

- [3:30] QQQ 150 EMA, SMCI/SMH (?) haftalık 9'da: sıçrama bekliyor, kısmen short kapatmayı düşündü. AAOI iki günde +%100 (optik).
- [10:11] Aynı anda long ve short yönetecek kadar iyi olmadığını düşünüyor: short'a odak.
- [14:05] MSTR, CRCL (?) short stop. [32:26] STX/SNDK short: 5 dk 9 + AVWAP reddi. [1:15:59] NVDA short açtı (182 bölgesini izliyordu).
- [57:12] IGV rekor hacme rağmen önceki hafta tepesinin üstünde kapanamadı: hacim büyük, ilerleme yoksa zayıflık.
- [1:02:07] 9/21/50/150'yi deneme-yanılmayla seçti.
- [1:17:46] Günlük zihinsel sınır yeni işlemlerde −%3 (0,3 × 10). Asıl izlenen hafta içi sonuçlar ve zirveden düşüş.
- [1:22:00] Aralık'ta bile gün başına en çok 6-7 kayıp; düşüş arka arkaya günlerde birikti, iki yönde de.
- [1:30:55] ~%300 short. [1:40:16] Yarın +%2-3 gap olursa portföyde <%10 düşüş tahmini.

## 27 Şub 2026, IWM weakness (2:06:53) (`e0nRvaK2uUg`), tam

- [4:43] Sabah taramasında boğaydı, piyasa aşağı gap yaptı; kesik piyasada iki yöne de hazır, endekse takılma.
- [11:06] Taramaya "fiyat > 50 EMA" koşulu ekledi.
- [14:33] Son haftalarda çalışan: düşen EMA/AVWAP'a **yukarı gap** yapanı short'lamak.
- [22:30] Dönüş short'u: 9 altında açılış → 9'a ilk sıçrama; agresifse aynı gün girilmeli, ertesi gün fırsat gelmeyebilir.
- [27:26] Bilançosu birkaç gün sonra olana (CRCL) girmez.
- [1:05:13] Birçok küçük short, her biri <%0,3 risk; STX ve ARM stop; QBTS'yi kısmen kapattı.
- [1:11:03] İdeal pullback short: önce haftalık 9/günlük 50 kaybı, EMA'ların kesişmesi, sonra sıçrama; RCAT (?) bu yüzden ideal değil.
- [1:36:53] Block'u atladı: sıçrama 50 EMA'nın üstüne taştı. [1:44:29] SNDK'yı ana karakter sayıyor: yönü piyasa havasını belirler.

## 26 Şub 2026, Chop chop chop (1:31:16) (`2TKdfQC8V2M`), tam

- [1:59] Nakitte; şubatta short'a ağırlık verip ilerleyemedi. Dün taramada 376 hisse: genişleme işareti, ama tampon yokken agresif değil.
- [21:21] SOLS, NVDA long stop. [32:44] QQQ haftalık 9'dan döndü: "boğa tuzağı olabilir".
- [52:19] SNDK'da aralık başından beri ~7 short denemesi, çoğu başa baş/küçük; bu sefer içinde değilken düştü. Yükselişte short'ta stop'u normalden çabuk başa başa çeker.
- [1:00:48] Short'ta hep erken: bekle.
- [1:06:26] QQQ hacmi Nisan 2025'ten beri en yüksek. [1:08:07] Kesik piyasa sabrı ve aşırı işlemi terbiye eder; trendli piyasa kötü alışkanlığı da ödüllendirir.
- [1:24:47] Düşüş sınırlamada kendini kötü buluyor; 2025'teki en büyük gelişme kayıp serisinde boyutu büyütmemek, tersine küçültmek.
- [1:28:35] Endeks direnci ile hisse direnci aynı anda olunca short olasılığı artar.

## 23 Şub 2026, No trade (1:00:10) (`J7kSj5ah2wQ`), tam

- [4:31] SNDK yine stop; SMR'yi önceki gün tepesine koyduğu stop'la kapattı. [8:48] Kararsız piyasada short'a eğilimli; yükselişler birkaç gün sürüp büyük kırmızı mumla bitiyor.
- [18:31] Yarı iletken bayraklarına güvenmiyor: haftalık 21/50'ye hiç dönmeden uzayan trend. Sağlıklı yükseliş arada 21/50'ye çekilir.
- [24:58] Günün dibine dar stop olmayan girişte mum içi stop kullanılır ama isabeti düşer: takas.
- [39:05] Devamlılık 2-3 gün: gün içi girişle birkaç günlük, çabuk kâr alınan işlem şart.
- [55:20] Geride listesi sert düşüyor, IWM hâlâ 50 üstünde. **İşlemsiz gün**; 2026 hedefi işlem sayısını azaltmak.

## 18 Şub 2026, Wait for the close (1:15:12) (`wiyv0ISHiHk`), tam

- [4:13] Endeksler 150 EMA/önceki dipten sıçrıyor; sektörler ayrışıyor. LYFT (?) short adayı, TXN/ASML long fikri.
- [11:58] NBIS short stop, küçük kazanç; SMR dışında devamlılık yok. [14:23] SNDK short'u için 9 altında 2-3 gün kapanış istiyor.
- [15:24] **2026'da işlem riski ~%0,3**'e indi: kayıp serisi daha rahat, zihinsel sermaye korunuyor; çok sayıda giriş yapan tarzına uygun.
- [26:40] İlk 15 dk izle. [38:14] STX short stop, long'a dönmedi.
- [50:27] İyi günün kapanışına kadar güvenmiyor: güçlü kapanırsa long arar.

## 13 Şub 2026, 2 cents (2:50:41) (`gpNtx3ZOZ-w`), tam

- [3:18] Uzun hafta sonu öncesi short eklemedi: pazartesi kapalıyken çıkamaz.
- [6:51] SMR short: düşen 9 + AVWAP'a gap. Altın/gümüş short'unu haftalık 50'ye kadar tutma niyeti.
- [11:16] FSLY EP: hacmi piyasa değerinin ~%70'i, haftalık 150'nin ve eski gap'in üstünde açılış. [21:53] ANET (?) EP'si için: geçen yıl mayıs-haziran olsa alırdı, bugünkü zayıf piyasada almıyor.
- [38:09] AVWAP'ta OHLC/4 mü HLC/3 mü fark etmiyor.
- [45:42] Duyguyu yok etme, tanı ve karara karıştırma: coşkuda kovalama, kayıpta stop genişletme/risk artırma.
- [51:22] Tavsiye isteyenlere: endeks ETF'i al, 10 yıl tut; çoğu işlemci endeksi geçemez.
- [53:25] Trend çizgisini nadiren kullanır; altın/gümüş zirvesinde 15 dk'da giderek dikleşen üst çizgiler parabolik işaretiydi.
- [1:18:30] Hafta sonu gap riski kabul edilir; ekstra getirinin bedeli.
- [1:24:45] Paraboliğin ardından genelde ilk düşüş, sonra **alçak tepe** gelir; asıl düşüş oradan (1980 altını, PLUG 2021).
- [1:50:14] 2020'den beri en uzun kesik dönem (Ekim 2025 sonundan beri, 3+ ay).
- [2:14:24] Alım gücü bitince STX short'unu kaçırdı. SNDK beşinci deneme; 5 × %0,3 = %1,5 kayıp kabul edilebilir.

## 11 Şub 2026, Watchlists (2:00:58) (`h9QSoeXx7eM`), tam

- [3:54] Sıkıcı hafta; SNDK ve altını short'ladı. Sabahki gap'leri seviyor: düşen EMA'lara yaklaştırıyor. Liderlik savunmacı sektörlerde.
- [7:01] Geçen cuma altın/gümüş güçlü kapanınca short'u kapatmıştı.
- [11:32] **26 Aralık'ta −%26 düşüşten sonra 2-3 gün işlem yapmadı**, küçük başladı. Aşırı/intikam işleminden kurtulmak birkaç düşüş alır.
- [21:50] Endeksinden çok güçlü hisseyi (SHOP) short'lamadı; hisse gün içinde +%9'dan −%10'a döndü.
- [34:33] İlk 15 dk oynaklığı 2023'ten beri belirgin; makas geniş.
- [55:58] Stop'u başa başa, 9 EMA giriş fiyatını geçince (genelde ertesi gün) çeker; hisse destekteyse çekmeyebilir.
- [1:13:50] Liste kuralı: lider = 50 üstü ve 50 > 150 (TTR yazısındakinden sade). Hisseler listeye girişten haftalar sonra kurulum verir.
- [1:24:00] Yükseliş trendindeki hisseyi short'lamak zor, önermez; altın sıra: dağıtım hacmi + dirençte giriş + zayıf piyasa.
- [1:35:43] Aralık'ta kazanma oranı ~%22-23. Short'ta kârı daha çabuk alır.
- [1:46:30] Tarihteki parabolikler çoğunlukla haftalık 50 EMA'ya döndü: hedef orası.

## 5 Şub 2026, SNDK LoD (1:37:46) (`4i0leXxP5zk`), tam

- [5:40] Piyasa kırılıyor; liderler savunmacı. İkinci katman listesinden günlük <50 M $ hacimlileri siliyor; "geride" listesi ~iki katına çıktı.
- [14:20] PLTR short: ~160'tan geç girdi, göreceli güçlü görünüp stop'a gelmeden kapattı; ardından bir günde −%13. En pişman olduğu şey stop'a uymadan çıkmak (~7R kaçtı).
- [18:58] TSLQ: gap + günlük 9 + AVWAP'a dönüşte short, kusursuz giriş. OKLO short'unu günün dibinde güce kapattı: pişman değil.
- [24:18] **Gümüş/altın:** düşüşten sonra zirve AVWAP'ı + 21 EMA'ya sıçramada, 5 dk reddinde girdi; hedef haftalık 21, sonra 50. Önceki short'u hedeften önce kapatmıştı.
- [32:40] QQQ düşerken düşen EMA'lara sıçrama short yeri. [53:07] SNDK: "dayanamadım", küçük short, stop: aşırı işlem dersi.
- [1:10:24] Teyitsiz öncü giriş (anticipation) yapacaksan riski yarıya indir.
- [1:23:47] Piyasa koşulu kurulumun güzelliğinden önemli; yalnız düşen 9'dan short'un isabeti düşük.
- [1:31:24] ONDS'yi %30 kapattı: şiddetli tepki ihtimali.

## 30 Oca 2026, Once in a decade (1:33:18) (`aSOA8pW_GHc`), tam

- [5:40] Ocak zor: 6-7 günde 4-5 işlem, çoğu kayıp. RR (?) long +%40'tan geri döndü, kârın ~2/3'ünü geri verdi. LMND iki günde stop.
- [10:28] İlk 15 dk'da makas geniş, hareketlerin çoğu sahte; gerçek hareket 30-60 dk sonra.
- [13:35] Short girişlerini kaçırıyor: Aralık'taki stop'lar güvenini kırdı. Aşırı işlemin gizli maliyeti = kaçan fırsatlar.
- [15:41] **Altın/gümüş short'u** dün açılış aralığı kırılımıyla açıldı (ocağın en iyi işlemi). Gümüş haftalık 50 EMA'nın ~%50, altın ~%30 üstünde; hedef önce günlük 50, haftalık 21/50 mümkün. Pazartesi gümüş denemesi başa baş çıkmıştı.
- [25:09] Saatlik düşen 21'e/önceki dip bölgesine sıçrama yeni short fırsatı; "on yılda bir".
- [54:19] Altın girişi: AVWAP ve gün içi VWAP yeniden testi + mum kırılımı, çok dar stop. Yüksek inançla bu ikisinde %0,5'ten fazla risk aldı.
- [28:18] SNDK short denemesi, biri stop. [50:11] OKLO daha küçük boy (haftalığı SMR'den güçlü). [59:43] SMR tercih: 50 < 150, haftalık EMA'lar düşüyor.
- [1:01:42] Çıkış esnek, piyasaya bağlı; short'u sıçramada değil hızlı düşüşte/aşağı gap'te kapatır.
- [1:12:35] Sabit günlük zarar sınırı yok; günde 3-5 kayıp makul sınır.
- [1:17:14] Başarının yarısından fazlası piyasa ortamı. [1:20:26] Son 10 girişin 8-10'u stop olduysa bu geri bildirim her göstergeden doğru: zorlama.
- [1:09:32] Kârlılığa 2-3 yılda ulaştı; 2021'de %50 düşüş yaşadı. [1:24:07] Kitaplar: Darvas, Livermore (Reminiscences), Minervini, Peak Performance.

## 20 Oca 2026, Buy pullbacks and Greenland (1:56:06) (`VZnilD2O7N4`), tam

- [2:38] Büyük aşağı gap (Grönland haberi): QQQ bütün EMA'ların altında, SPY 50'de, IWM 9'da. Aşağı gap'te short açılmaz; düşen EMA'lara tepki beklenir.
- [5:40]-[9:38] Altın/gümüş short için 1-2 gün daha hızlanma istiyor (~4.900-5.000). Hong Kong'da kuyumcu kuyrukları = tepe işareti.
- [10:40] RKLB: ilk kısmi satış geçen cuma ~97-98. GLXY: ~26 kırılımı, birkaç günde satıp ~%60 kaldı.
- [13:46] ASTS: çarşamba stop, aynı gün endeksler 21/50'ye değerken 15 dk kırılımından yeniden aldı; güce sattı. İşi yapan kurulum değil piyasa koşulu.
- [47:20] USAR (?) long: açılış aralığı, 1 dk mum dibi stop, %0,3 risk "başlangıç".
- [1:02:29] **2026'da işlem riskini %0,3-0,4'e indiriyor:** çok işlem yapıyor, kayıp serisi olasılığı yüksek.
- [1:05:05] Genelde +3-5R'de kırpar; erken kırpmak iyi işlemin getirisini çok düşürür. Kademeli maruziyet: ilk gün 1-2 yeni pozisyon, tutarsa 4-5.
- [1:20:21] Oynaklık artsa da dar stop arar; giriş piyasa emriyle. Kazancın çoğu long'dan. [1:22:25] Bir kazananı 1-2 ay tutmak istiyor (yarı boyutla).
- [1:26:21] Temelden yalnız temaya bakar.
- [1:34:45] HUT: stop'u mum dibine yükseltince küçük kazançla çıktı.
- [1:47:30] 1. yıl tavsiyesi: işlemleri, özellikle kayıpları incele; stop'a uy; parayı düşünme. 2025'te bulduğu hata: kayıp serisinde riski büyütmek.

## 9 Oca 2026, AEVA $30 (1:29:08) (`t8DxEdoPhXE`), tam

- [2:59] RIVN kapanıştan önce stop. ASTS'nin 9 EMA'yı beklemesini istiyor.
- [4:33] AEVA: AVWAP altında ama 9 üstünde, dev hacimli gap sonrası **çift iç gün**; [49:23] "30'a gidebilir".
- [33:53] Teknoloji dışına rotasyon sağlıklı boğa işareti.
- [36:45] OKLO gap'ini atladı: AVWAP'a gap yapıyor ve tabanın sağ tarafı kısa. İlk çekilmeyi bekler.
- [46:53] LUMN 50/50: bayrak tabanın üst bölgesinde (~9 $) olmalı. Bu yıl 50/50 işlem almıyor.
- [50:56] 9'dan uzamış kırılım yalnız çok güçlü piyasada, daha küçük boy/riskle. [54:05] U (Unity): dünkü mum çok geniş, 1-2 gün yatay beklesin.
- [59:16] Gümüş geçmiş koşularda +%300-600 yaptı; 9 altında kapanış olmadan short yok.
- [1:06:26] Saatlikte pullback'i 9/21 üstünde almak ister. [1:08:31] A+ örnek: geçen cuma SNDK (dar bayrak, temiz kırılım); kaçırdı.
- [1:22:23] EMA'lar yükselirken açılışta short zor; önce yukarı sivrilme, sonra dönüş ister. MSTR/CRCL short fikri, ama işlem sayısını azaltmak için almadı.
- [1:27:09] Düzenli hareket ile darlık birlikte gelir.

## 8 Oca 2026, IWM outperformance (1:22:14) (`_ko_4ity85A`), tam

- [33:32] RKLB: önceki tepe + 1 saatlik EMA'ya çekilme; göreceli güçlü, daha uzun taşıma niyeti.
- [41:30] RIVN aldı (B kalite): [52:49] 20,01'den 1 dk açılış aralığı, stop ~%1,2; günlük 9 + saatlik 50/21 + önceki tepeler. Günün tek işlemi.
- [47:45] Endeksler EMA üstünde ve IWM güçlüyken short yok; hedef daha az işlem.
- [58:01] **Ayı piyasası çalışması (≥%15 düşüşler):** kendi sayımına göre 2008 öncesi 10'da 8'inde QQQ önceden geride kaldı; 2008 sonrası neredeyse hepsinde (biri berabere) IWM geride kaldı. Ocak 2026'da IWM güçlü: temkinli iyimser. Geçmiş gelecek garantisi değil.
- [1:16:22] Yukarı zaman dilimi trendi alt zaman diliminde kırılımla başlar; pullback alımında 5 dk kırılımı sağlam. Stop gün dibi veya kırılım mumu.
- [1:18:39] Bu işlemde risk %0,3; bu yıl %0,5 yerine 0,3-0,4. Stop ~%1 olduğundan pozisyon boyutu benzer kalır.

## 7 Oca 2026, 26% Dec drawdown (1:55:37) (`IgiOMLGVD_A`), tam

- [10:25] 30-40+ hissenin bir günde >%10 yükselmesi nadir: genişleme. Ama çoğu üç günde uzamış, yeni giriş az.
- [38:34] AEVA: açılış aralığı girişi stop, 1 dk kırılımından tekrar, yine stop. QBTS: güç görüp rastgele girdi, memnun değil. HUT: haftalık iç mum + gap. RKLB: AVWAP + günlük 9 çekilmesi, 1 dk kırılım, ~%1,5 stop.
- [56:36] FIGR: saatlik EMA düşerken ve 50'ye yakınken kırılım = B; pazartesi gap'i daha iyi, stop <%2-2,5.
- [1:07:23] **Aralık 2025: −%26 düşüş** (yıl hedefi %20 içinde kalmaktı).
- [1:10:29] **74 işlem: 9 kazanan, 65 kaybeden** (~%12). İşlemlerin %46'sı rastgele (C), %34'ü B, %20'si A. Neden: performansı fazla düşünmek, short stop olunca long'a atlamak.
- [1:13:39] 2025 sonucu +%969. İkinci neden: 11 Aralık'tan sonra fazla ayı görüşlü; işe yarayan short'larda kârı erken almadı.
- [1:16:48] Örnekler: QBTS short (A, yine kayıp), CRCL short (orta), UUUU (?) long düşen 50 altında (hata), PL short EP gününde (rastgele).
- [1:22:58] Rastgele kayıplar güveni tüketti → cuma günü A+ SNDK'yı alamadı (3 günde +%40).
- [1:26:22] Ayı yanlılığının kaynağı: mikro/küçük şirket listesine fazla bakmak.
- [1:34:06] Aralık'ta boyutu artırmadı, düşürdü; sorun işlem sayısıydı. CSIQ'da kayma planlanandan büyük kayıp verdi.
- [1:39:24] Rahat günlük kayıp ~%2 (= 4 × %0,5). 2026: işlem riski %0,4 hatta %0,3; ayda 10 işlem yapan %1-2 alabilir.
- [1:41:24] Boyut = hesap × risk ÷ stop yüzdesi.
- [1:43:45] 2025'te ~1.100 işlem; 2026 hedefi <800, sonra 500.

## 15 Ara 2025, Short the bounce (1:23:43) (`YDDP_Wswt_Q`), tam

- [3:25] Yukarı gap'e heyecanlı değil: ARKK, SMH, XLK günlük 9 altında, 21 50'yi aşağı kesiyor. Kripto short'u arıyor.
- [11:40],[46:25] Cuma TSLA'yı "panikle" sattı, bugün yükseliyor: pişman ama hüsranlı değil; satış nedeni yeni long'ların tutmaması ve dirençten güçlü dönüşlerin çokluğu.
- [14:44] IRBT (?) −%70 gap: <2 milyar $ şirkette küçük boyut + daha erken kâr alma.
- [24:14] Temiz EMA reddi short'larını kaçırdığına Tesla'dan daha çok üzülüyor. Aynı anda long+short taşımayı denedi, iyi yapamıyor.
- [44:19] ~20 dk mikrofon kapalıydı (içerik yok). [45:21] Yeni açılan short'larda kâr yastığı yokken düşerken eklemez.
- [49:31]-[58:59] **Derin çalışma yöntemi:** hisseyi sola kaydır, "geriye bakarak en düşük riskli giriş nerede olurdu" diye sor; yalnız kusursuz kurulumlara bakma; 100-500 örnekle hangi tetiğin (saatlik kırılım, 15 dk, 21'e çekilme) öne çıktığını bul. Çoğunlukla 1 saatlik grafikle.
- [57:52] Aşağı gap'li tek günlük tepki sonrası short yapılabilir ama isabeti, 3-4+ günlük küçük taban/bayraktan sonraki redde göre düşük.
- [1:09:46] 9 21'in altındayken 21'e, daha iyisi 50'ye sıçrama short'u yüksek isabetli.
- [1:12:52] SNDK (?) short: cuma 9/21 ve taban dibi kaybı, pazartesi güçlü yeşil mumun hemen ardından dev kırmızı 1 dk mumla girdi.
- [1:18:28] Kararsız piyasada kârı daha saldırgan korur.

## 12 Ara 2025, Panic sell (1:42:27) (`BSfQZcij4yo`), tam

- [7:06] RIVN'den dün stop oldu; bugün açılıştan sonra +%16 gitti. Kârlı işlemin başa başa dönmesine izin veremediği için stop yakındı: "oyunun parçası".
- [14:47] Sabah long'a eğilimli: AMD, HUT, CIFR'de alttan silkeleme + EMA geri alımı. [22:12] Dip değil, dipten sonraki kırılımı alır: risk tanımı kolay.
- [40:33] JOBY: tabanın sağ tarafı sol tarafa göre yeterince uzun değil, satış baskısı sindirilmeli. [53:30] İstisna: sol taraf hızlı çöktüyse sağ taraf da hızla çıkabilir.
- [50:28] Yeni pozisyonların isabeti geçen hafta ve bu hafta düşük; düşüşü sınırlamak istiyor.
- [1:19:11]-[1:28:34] **"Panik satış":** TSLA'yı ve ardından PATH'i 9 altı kapanışı beklemeden kapattı. Gerekçe: yeni long'lar çalışmıyor, zayıf piyasa, kapanışı izleyemiyor.
- [1:29:35] Son iki haftada short'lar long'dan daha çok devam ediyor. [1:35:51] Yastık yok → short'ta da saldırgan değil; nakit de pozisyondur.
- [1:37:46] Hazırlıkta long, açılışta tersi: açık fikirli ol. [1:41:47] Kaybı çabuk kes, ortalama düşürme.

## 2 Ara 2025, Waiting (1:43:47) (`uN-4AR4OKYU`), tam

- [2:58] 21 Kasım'dan beri süren tepkiyi sevmiyor: breadth düşük.
- [3:58] RIVN: 5 dk çekilme kırılımından aldı; saatlik EMA'lar + AVWAP yakınsıyor, haftalık yapı güçlü. Stop olursa yeniden deneyecek.
- [7:15] TSLL (2x): 1 dk kırılım, stop ~%2 (ideali ~%1,5). [12:28] Sektör gücü yeterli değil, şart da değil: gerçek liderler sektörden önce gider.
- [13:34] LMND ikinci çekilmeden, 5 dk; yayında stop. CSIQ ve ONDS stop. [1:10:01] ONDS (?) tekrar, %2 stop.
- [18:40] NVDA/AMD düşen EMA'lara gap: reddedilirse piyasa için kötü. [23:01] Aşağı gap gününde short açmayı sevmez.
- [1:13:07] MDB EP'sini almadı: hissenin geçmişinde gap sonrası devam yok.
- [1:20:39] Günün kapanışı belirleyici; güçlü kapanırsa sonraki çekilmelerde saldırganlaşır.
- [1:30:22] Açık pozisyon sayısı yastığa ve trendin evresine bağlı. [1:32:26] Kurulum ve taktik değişir, **risk yönetimi değişmez**: giriş öncesi risk belli, sert stop; ileride %0,3 ya da daha az olabilir. Stop emriyle girer. Kapanışı izlemez.

## 25 Kas 2025, Oct trades (1:13:03) (`56ECvN_79n0`), tam

- [2:45] Geçen hafta hastaydı. Piyasa 9'u geri aldı ama 21 altında; yüksek dip bekliyor. İşlem yapmama becerisi geliştirmek istiyor.
- [18:36] İzleme listesine günlük >100 M $ hacim; gap taramasında 50 M $. Üç tarama: gap, "potent" (dünün büyük yükselenleri), hafta sonu lider taraması.
- [29:18] TSLA: 4 yıllık taban, haftalık VCP (−%75, −53, −23, −17). RIVN: 2 yıllık yatay, haftalık EMA'lar dönüyor.
- [35:50] **Ekim 2025 işlemleri** (kârın ~%80'i 1 Ekim civarı long'lardan): ACHR (?) saatlik mum kırılımı, stop ~%1,5; AMD 2x ETF 1 Ekim, ~%30 gap, 10 Ekim'de çıktı; ASTS "handshake" (gap up → AVWAP/önceki tepeye geri çekilme → 5 dk kırılım, stop <%2); RGTI 2 Ekim açılış aralığı, güce sattı; RCAT 3 Ekim biraz kovalama.
- [44:13] Uzamış (9'un %15 üstü) ve piyasa aylardır çıkmışken 9 altı ilk kapanışı beklemedi.
- [49:35] **DUST (altın madencileri short ETF'i):** ~20 Ekim'de parabolik tepede; ilk deneme stop, aynı gün ikincisi tuttu, 28 Ekim'de kapattı. Yılın en iyi işlemlerinden; altını bütün ay bekledi.
- [59:21] Kurulum ikincil; önce büyük resim: momentum, yükselen dipler, hız, likidite.
- [1:06:11] RIVN'yi 5 dk 9'a çekilmede denemeyi düşündü. Haberi bilmeden alır.

## 4 Kas 2026, Flipped long (1:04:15) (`NUT6d6Hvbmw`), tam

- [2:59] Aceleyle birkaç long planı. [6:51] Kripto haftalık 21/günlük 150'de undercut + geri dönüş; kripto için çok aylık yükseliş mümkün diyor.
- [22:42] Hâlâ kesik piyasa: bu yalnız düşüş içi tepki olabilir; bazı short'ları tutuyor (aynı anda long + short).
- [27:35] Altın/gümüş short'unu kapattı: başarısız ayı bayrağı/VCP yukarı kırıldı, aşağı uzamıştı. BE'yi başa başta kapattı.
- [31:12] **Özeleştiri:** sabahki aşağı sarkmada (QQQ 50 EMA, SOXX haftalık 50) short'ların bir kısmını kapatmalıydı.
- [33:27] İlk güçlü mumla 21'e gelen altını short'lamaz; 21 civarında birkaç gün yatay bekler.
- [36:19] CRWD long: teknoloji içinde güçlü yazılım → siber güvenlik → en güçlüsü; 50 EMA + haftalık 9 desteği. [43:57] En iyi giriş 1 dk dip kırılımıydı; kaçırınca 1 dk'da 9 üstü kapanış, sonra yükselen 9'a çekilme.
- [48:03] COIN: 2,5 yıllık destek + haftalık 21 geri alımı. [51:10] TSLA: pazartesi planlanan işlem; haftalık EMA yakınsaması, çok yıllık taban, göreceli güç; daha büyük almalıydı.
- [52:23] Fiyat okumayı kitaptan değil grafikten ve günlük deneyimden öğrendi. Haberle (seçim) ilgilenmez.
- [59:03] Ardışık gap ve geniş kırmızı mumlardan sonra short risk/ödülü kötü: kapatma zamanı.

## 3 Kas 2026, Adding shorts again (2:35:48) (`enPWrvGoE60`), tam

- [5:56] Oynaklık ve geniş mumlar daha fazla düşüş riski; [7:57] ayı piyasası başlangıcı olabilir: zayıf breadth, uzama, 3-4 yıldır ciddi düzeltme yok (2021-22 benzetmesi).
- [13:58] Petrol pozisyonunu saatlik 9 EMA civarında kapattı; en iyi çıkış olmadığını söylüyor. [20:25] SK Hynix short (?): endeksler 9'dan uzakta; pazartesi erken short açma hatasını tekrarlamak istemiyor.
- [34:21],[1:08:44] "Aşırı işlem yapıyorum" ama çok dar stop'la, işlem başına ~%0,02 riskle birkaç deneme; toplam kayıp ~%0,05. [1:49:42] Bugünkü short'ların hepsi <%20 boyut.
- [38:25] Çalışma: haftalık/günlükte 1-3 haftalık patlayıcı ya da 6+ aylık trendleri bul; QQQ/SPY bileşenlerini tek tek; sonra kendi işlem gördüğü hisseler.
- [44:34] Sohbet odası gürültü; işlem grup projesi değil.
- [1:29:18] 2020'de ~1.000 $ ile başladı, 3 yılda ~13.000 $ ekledi; USIC için en az 20.000 $. Amaç 5-10 yıllık sicil.
- [1:42:45] Kaldıraçlı ETF: analiz dayanak üzerinde, stop ETF'in kendi grafiğinde; girişten sonra stop oynatmaz.
- [1:46:52] İlk dakikalarda +3R olunca kısmi satmaz: hızlı lehte hareket uzun tutma işareti.
- [2:07:28] Yarı iletken ETF'ini (3x long) bilanço öncesi tutar: yastık var, ETF tek hisse riskini azaltır.
- [2:11:11] 5 dk 9 altı, AVWAP reddi, 1/5/15 dk kırılım hepsi geçerli tetik; tetik sabit değil. Geniş stop'lu (%2-4) için 15 dk.
- [2:21:36] AVWAP çapasında günlük esas; saatlik ile haftalık farkını aralık gibi görür. [2:26:51] Önce tepki verilmiş AVWAP tercih.
- [2:29:35] SNDK short: önceki dipte 1/3 kapattı, ertesi açılışta kalanı; COIN bilanço gap'inde. Short'ta düşüşe satar, 9/21 kapanışı beklemez.

## 23 Ara 2026, EP117 (1:57:31) (`g42IpMGXQtA`), tam

- [5:16] Aralık 2026 sakin; "ANT" (altyazı; hisse adı kesin değil ?) short'u önceki tepe AVWAP'ından. Short yanlılığı yüzünden yükselişi kısmen kaçırdı.
- [10:00] Endeksler yükselen 9/21 üstünde: açık fikirli. Tatilde likidite düşük; pazartesi SOXX short'larının çoğu kapanıştaki son 5 dk sıçramasında stop oldu.
- [49:36] SOXS/MU yine stop olursa yeniden girmeyecek. [56:19] ANT'de art arda üç stop; sistematik giriş AVWAP altı kapanış + AVWAP'a sıçrama olurdu.
- [59:20] Short gerekçesi: yarı iletken zayıf, QQQ zirve AVWAP'ı + haftalık 21/günlük 50'de, breadth genişlemiyor.
- [1:09:11] Haftalık EMA'lardan uzamış sıçramayı short'lamaz. Trendsiz piyasa işareti: hem long hem short'un tutmaması; amaç öngörmek değil erken fark etmek.
- [1:16:56] Gelişme aşamasında sosyal medyayı kapat. [1:19:11] Geriye dönük test yapmaz; örüntü tanıma + işlem incelemesi.
- [1:23:29] İzleyicinin MU çekilme alımı teknik olarak güzel ama haftalık 21 reddi + zayıf sektör yüzünden kötü: bağlam şart.
- [1:30:42] Risk küçülünce arka arkaya stop sakin karşılanır; tez bozulmadıkça (SOXX önceki gün tepesinin altında) dener, her işlem bağımsızdır.
- [1:37:17] Stop'lar yalnız normal seansta tetiklenir.
- [1:43:06] Getiri artırma: devam var mı, erken mi çıkıyorsun, kurala uyuyor musun diye katman katman teşhis.
- [1:49:57] RGTI short en temizi: önceki dip/tepe + haftalık 21/150. [1:53:11] Gap riski önlenemez: büyük şirket seç, küçükte boyutu azalt.
- [1:56:16] 2027'yi, hacmin dönmesini beklemek daha iyi olabilir.

## 17 Eyl 2026, LOCKED IN (2:41:46) (`soTk48wKouE`), tam

- (Altyazı yok; metin yerel ses tanımadan, hisse adları hatalı olabilir. 5:57-2:09:25 arası kayıtta neredeyse tamamen sessiz.)
- [5:57] Büyük yukarı gap short'lar için "felaket": SPY/QQQ 9 ve 21 üstüne çıkıyor, IWM 150 EMA'dan güçlü sıçradı. Açık fikirli kalıp kuantum short'larını açılışta kapatmayı düşündü.
- [2:09:25] Zor gün: long'a döndükten sonra 3-4 stop. [2:11:33] INTC kırılımını ve SMCI'nin AVWAP çekilmesini kaçırdı; SpaceX uzamış, aşırı işlem olur diye almadı.
- [2:13:02] Kriptoda sakin kalıp çekilmeyi bekledi. [2:16:06] Aynı gruptaki hisseler farklı davranıyor (INTC gidiyor, MRVL gitmiyor): seçici piyasa.
- [2:17:08]-[2:19:41] Gap riskine karşı özel yöntemi yok, yalnız boyut: tüm pozisyonlar <%25, çoğu %20-25. MSTR stop'u ~%0,75 iken bile %20-23 (teoride %35-40 olabilirdi).
- [2:20] Güce alım yapmaz; yarı iletkenlerde çekilme bekler (saatlik 50, günlük 9).
- [2:26:34] Önceki yıllar %25-30 (nadiren %35) boyut ve %0,5 risk; bu yıl %20-25 ve %0,3. Kesik piyasada işe yaradığını düşünüyor.
- [2:28:37] Yukarı gap'te long sevmez: fiyat EMA'dan uzak, normal çekilme bile stop eder. İstisna: gap EMA'ların hemen üstünde ve EMA'lar sıkışıksa.
- [2:30:54] Gümüş short stop olunca altını da kapattı (korelasyon). Zayıf piyasada bu kadar güçlü sıçrama nadir: tez zayıfladı.
- [2:32:15] Kaymayı ayrıca hesaba katmaz; küçük boyut ve küçük risk kaymayı da karşılar.
- [2:39:15] Getiri düşükse kendi işlemlerini incele: boyut mu küçük, tereddüt mü, erken satış mı?

## 11 Eyl 2026, Continuing chop (1:47:35) (`I8QnaZwg7Qw`), tam

- (Altyazı yok; metin yerel ses tanımadan, hisse adları hatalı olabilir. Yayının büyük kısmında konuşmuyor.)
- [3:35] Beklediği yukarı gap geldi: sabır ödedi. Gün içi AVWAP'ı açılışa veya günün tepesine çapalar.
- [59:08] Short gerekçesi (hisse adı anlaşılmıyor ?): düşen haftalık 50 ve 21'e **ilk** sıçrama + AVWAP + endeksin EMA'lara gap'i.
- [1:02:00],[1:15:06] Bellek short'u için ilk 9 altı kapanışı "yeşil ışık" sayıyor, henüz agresif değil. [1:12:16] WDC'yi kaçırdı, kovalamadı.
- [1:17:19]-[1:22:09] **SpaceX short'unda zaman dilimi zinciri:** günlük 9 kaybından önce 60 dk 9 kaybı gelir; o yüzden 60 dk 9 altı kapanış → 15 dk'da EMA'ların aşağı kesişmesi → düşen 15 dk 50 EMA/AVWAP'a ilk sıçramada giriş. Daha güvenlisi günlük 9 altı kapanışı beklemek.
- [1:23:32] Stop <%1, risk ~%0,15: dar stop denemeyi ucuzlatıyor.
- [1:27:43]-[1:31:46] Aynı gün aynı hissede art arda stop genelde girişin kötü olduğunu gösterir: zayıflığa short/güce long kovalanmış demektir. Sıçramaya short, dar stop'la daha isabetli.
- [1:31:46]-[1:39:56] SpaceX'te 7'den fazla deneme olmuş; geçmiş stop'lar yeni girişin geçerliliğini değiştirmez. Ama iki günde yedi stop aşırı işlem ya da kesik piyasa demektir.
- [1:42:22] İzleyicinin gözlemi: 4. evre hissede 50 EMA'ya sıçrama 10/20'den isabetli. Katılıyor ama ASTS'de iki yönde örnek gösterip "ayırt eden etkeni kendin araştır" diyor.

## 4 Eyl 2026, Wrong time (2:13:21) (`ghIBr65FY_I`), tam

- (Altyazı yok; yerel ses tanıma, hisse adları hatalı olabilir. Az konuşuyor.)
- [3:06] Sabah daha iyimserdi; tarım dışı istihdam verisinden sonra IWM zayıfladı. [7:35] Bellek güçlü ama WDC/STX zayıf: iki yönde de inanç yok.
- [9:18] Hafta boyu ayı eğilimliyken piyasa tutunuyor; "hislerimin tersini mi oynasam" diyor ama net plan yok.
- [24:49] Belirleyici: IWM saatlik 9/21'i geri alıp üstünde yürürse long işareti; şu an her şey dirence geliyor.
- [33:39] IOT (?): EP sonrası önceki tepeye çekilme, düzgün pullback; piyasa içine sinmediği için almadı.
- [1:28:18],[1:36:07] SOXS long ve DRAM short açtı. AXTI short'u aleyhte gidip dirence gelince kapatmak yerine **eklemeyi** düşünüyor; kapatma planı yok.
- [1:45:10] Yazılımda art arda iki yönlü dev gap'ler: oynaklık. [1:57:33] Short için zor gün, kesik ve seçici piyasa.

## 26 Ağu 2026, Too early on cyber longs (1:57:09) (`EhTGyU44w9M`), tam

- (Altyazı yok; yerel ses tanıma, hisse adları hatalı olabilir. Az konuşuyor.)
- [3:04] QQQ dün 9/21'de reddedildi, bugün aşağı gap. SpaceX short'unu düşünüyor: düşen haftalık 9 + AVWAP.
- [5:59] Düşüşten sonra ilerleme yok; long'a odaklı kalmalı mı, emin değil. [9:57] Siber güvenlik long'larında birkaç stop: erken.
- [1:09:18] Büyük şirketler çok zayıf ama SPY/IWM günlük 21 ve haftalık 9 üstünde → short'ta agresif değil. Akşam NVDA bilançosu.
- [1:13:19] Yazılım güçlü, yarı iletken zayıf: işlenmesi zor ayrışma.
- [1:16:49] CRWV (?) short adayı: sıkışan EMA'ların kaybından sonra 50 + haftalık 9'a ilk sıçrama.
- [1:27:25] Kırılım alımlarının sonucu son dönemde kötü; kırılımdan sonra günlük 9'a çekilmeyi bekler. Günlük 9'dan alınan, zaten kırılım mumunun dibinden alınmış olur.
- [1:30:46] Birçok stop'tan sonra FTNT/PANW'de tetiği çekemedi, doğru giriş kaçtı. [1:33:59] Ders: saatlik EMA yerine aşağı gap/sabah flush'ında günlük-haftalık seviyeden al.
- [1:40:17] CRCL'i kapatıp kapatmama: önceden planladığı saatlik 50'ye bağlı kaldı.
- [1:56:04] Fikri yokken ekrandan uzaklaşmak en iyisi; ara vermeyi hâlâ öğreniyor.

## 24 Ağu 2026, Not gaining much traction (1:45:11) (`G3oc-Dv6Izs`), tam

- (Altyazı yok; metin yerel ses tanımadan, hisse adları hatalı olabilir.)
- [4:35]-[6:46] Yarı iletkenler boş gap'e, zayıfları 150 EMA'ya, güçlüleri 50 EMA'ya açılıyor: short günü değil. Plan: güçlü sektör yazılımda, aşağı gap gününde pullback long; açılış aralığı kırılımı.
- [59:52] Birkaç stop; açık pozisyonların hepsi stop olsa ~%2,5 kayıp.
- [1:07:49]-[1:12:19] Zayıf günde neden long: zayıflık yarı iletken kaynaklı, yazılım 9 EMA + gap AVWAP'ında duruyor, SPY/IWM 21 üstünde. "En iyi düşük riskli girişler kırılım gününde değil düşüş gününde gelir."
- [1:15:55] Günlük ~5 M $ hacimli hisseye uğraşmaz. Bilançoda yastık yetersizse yarısını satar ya da belirgin azaltır.
- [1:17:37] LLY pullback'i iyi: günlük 9 = saatlik 50, önceki tepe, boş gap.
- [1:19:05]-[1:22:28] Temmuz başındaki short'tan farkı: o zaman patlayıcı yükselişten sonraki **ilk** kırılımdı (yüksek inanç); şimdi AVWAP'a sıçrama sonrası ikinci bacak, haftalık 21 desteğinde. Short için yeni sıçrama veya tabanın üst bölgesinde başarısız kırılım bekler.
- [1:27:28] RGTI long: gerekçe cuma dibi + beklenen piyasa sıçraması; "belki çok iyi giriş değil", hafta sonu değerlendirecek.
- [1:38:49] PLTR EP'si güçlü ama haftalıkta uzamış; günlük 9'da giden kısa bayrak yerine haftalık 9'a / günlük 21'e çekilmeyi tercih eder.
- [1:40:26] HPQ (12 Ağustos'tan beri tam pozisyon): bilançoya taşımak için %7-8 yastık ister, yoksa bilançodan önce satar.

## 18 Ağu 2026, Negative expectation breaker (1:39:12) (`DaHgSqj8AWA`), tam

- (Altyazı yok; metin yerel ses tanımadan, hisse adları hatalı olabilir.)
- [2:52] Portföy dünden beri ~%8 aşağıda. [6:43] Geçen haftanın hatası sabırsızlık: endekslerin 9 EMA'ya çekilmesini bekleseydi bugün çok daha iyi girişler olurdu; oysa kayıplar ve fazla pozisyon var.
- [8:00]-[10:44] SOXX %4 aşağı gap: günlük 50 + dip AVWAP'ı, ama 60 dk EMA'ların hepsinin altında; hızlı toparlanma yerine uzun konsolidasyon daha olası.
- [11:52] Tekil hisselerde tepe işareti (hacim/oynaklık patlaması) görmüyor; piyasayı hâlâ sağlıklı sayıyor.
- [24:43] Açılıştaki sıçramaların hepsini kaçırdı. [26:00] Lider tanımı katı değil: piyasadan derin düzeltse de güçlü trend + dev yeşil mum yeter (FSLY).
- [54:54] Stop'u kaldırmak: "asla", emniyet kemeri gibi. [1:00:42]-[1:04:15] Bu yıl açılışta stop kaldırdığı belki bir kez; kaygan zemin: 5 dk → 15 dk → 30 dk.
- [1:08:42]-[1:25:30] **Kârı geri verme teşhisi:** neredeyse tüm kâr hep geri veriliyorsa sorun çıkış değil **giriş** (hareket 3-5 günlük; o en az 1-2 hafta hedefler). Sattıktan sonra trend sürüyorsa sorun plan dışı panik satış.
- [1:26:41] Sabit satış kuralı yok, nadiren kırpar; kırparsa hacim artışı + 9 EMA'dan uzama gününde. EMA'ya satmak kendi alım stratejisiyle çelişir. "Güce kısmi satış asla yanlış değil."
- [1:32:55] Liderlerde zayıf sıçrama; kapanış 9 altında kalırsa (DELL/CRDO çapa) yarın zayıf yarı iletkenleri satacak.
- [1:35:30] RGTI ve ONDS pullback'leri stop: 60 dk'da EMA'ların altındaki hisseyi sevmez. Bunu yavaşlama uyarısı sayıyor.

## 7 Ağu 2026, 350% long (2:02:19) (`oaftA_3Hsu4`), tam

- (Altyazı yok; metin yerel ses tanımadan, hisse adları hatalı olabilir.)
- [36:55] SOXX gap'i saatlik 9'a geri geliyor; bellek hariç yarı iletkenler iyi, sıçrama bekliyor.
- [54:46]-[57:26] Bugüne kadarki en yüksek pozisyon sayısı (izleyiciler 10-15 tahmin ediyor); her biri %20-25, hâlâ alım gücü var. %25'i artık büyük sayıyor.
- [59:04]-[1:03:26] **Küçük boyutun nedenleri:** (1) sabit boyut kullanabilmek, ~%15 düşüşe kadar küçültmemek; (2) kaymayı karşılamak; (3) iyi piyasada alım gücünün bitmemesi. İki gün önceki 4-5 kayıp ("çoğu gereksiz") bu sayede az etkiledi.
- [1:07:30] Örnek: DELL %22 boyut × %1,2 stop = ~%0,26 risk.
- [1:11:14]-[1:21:47] **CBRS long, adım adım:** (1) sektör alçalırken haziran sonundan beri yükselen dipler; (2) 9/21'i güçlü mumla geri alma; (3) 9'un 21'i yukarı kesmesi; (4) yükselen 9/21'e **ilk** çekilme; (5) saatlik 50 + QQQ/SPY/IWM aynı anda destekte; (6) 5 dk mum tepesi kırılımı, stop ~%1,6 veya daha dar. Yanılırsa trend zaten başlamıyor demektir.
- [1:23:58] En çok pozisyonu genelde yükselişin sonunda taşıyordu; bu kez başında olduğunu düşünüyor, "erken konuşmayayım".
- [1:30:35] AAOI uzamış, yalnız saatlik 9 + önceki tepe: düşük isabeti bilerek deniyor, hisse çok hızlı.
- [1:34:12] EP seçimi: TWLO (haftalık EMA'lar yükseliyor, önceki tepeye yakın) > TEAM (haftalık 150 altı, eski taban içinde).
- [1:43:55] 2026'da stop'u başa başa nadiren çekiyor. [1:45:17] ADR %13-14 ise boyutu küçültür.
- [2:00:06] "Tohum ektim, hasadı bekleyeceğim"; oturmak en zoru.

## 6 Mar 2026, QBTS stop setting (1:13:22) (`0txFOZX96Hg`), tam

- (Altyazı yok; metin yerel ses tanımadan, hisse adları hatalı olabilir.)
- [4:17] Büyük aşağı gap: IWM iki kez destek bulduğu haftalık 21'in çevresinde, short'ların bir kısmını zayıflığa kapatma günü. Piyasada düşüş trendi olasılığını testereden yüksek görüyor.
- [5:46]-[8:56] Dün yayın sonrası SOXX short: AVWAP + 50/150 EMA, 15 dk'da bütün EMA'lar sıkışık ve aşağı; QQQ aynı anda aynı dirençte. Öncesinde NVDA short'u stop olmuştu.
- [18:31] İlk 15 dk bekleyecek (dünkü hatadan ders).
- [27:31] PLTR örneği: düz short'un ~%38 kazancı ters ETF'de bileşik etkiyle ~%51 olurdu; likidite, makas ve masraf ayrıca hesaba katılmalı.
- [30:25]-[37:24] Sert aşağı gap'te yeni short açmaz: gerçek düşüş olsa bile düşen 9 EMA / boş gap'e (SPY 676-677) sıçrama gelir.
- [42:24] Grafik güzel olsa da endeksle birlikte değerlendirilmeli.
- [1:03:48] Kapanışa kadar (05:00) uyanık kalmayı yalnız ara sıra yapıyor, sürdürülebilir değil.
- Yeni kural yok; mevcut short kurallarını doğruluyor.

## 29 Tem 2026, Bleeding slowly (3:10:28) (`xZ5LigAsWec`), tam

- (Altyazı yok; metin yerel ses tanımadan, hisse adları hatalı olabilir. Tanımanın takıldığı iki bölüm yeniden döküldü.)
- [0:14] İzin planını bozdu: siber güvenlik en güçlü sektör, haftalık 9'a çekilme + dünkü alt fitilli dönüş; piyasayla birlikte long. ETH, BTC'den güçlü.
- [30:06]-[35:22] SNDK 1.000 $ bölgesine yaklaşıyor. Short'u tam dipte kapatmak mümkün değil; kapattıktan sonra düşmeye devam etmesi olağan.
- [41:52] IBKR ayarı bazı girişlerde istediği boyuta izin vermedi.
- [46:44]-[55:32] **SK Hynix parabolik long:** ilk kez gece seansında. Kore grafiğinde dikleşen düşüşten sonra 5/15 dk sıçraması; grafiğin 20 dk gecikmeli olduğunu sonradan fark edip en iyi girişi kaçırdı. Yükselen 5 dk 9'a çekilmede aldı, stop ~%2 (aylardır en geniş), planın ~2/3'ü doldu, risk ~%0,5.
- [59:36]-[1:00:10] Uzama kısa vadeli sıçrama olasılığını artırır ama yeni yükseliş başlatmaz; sektörün taban kurması zaman alır.
- [1:09:49]-[1:12:13] QQQ/SOXX 150 EMA'ya ve hızlanan düşüşü bekliyor; "sıçramanın önüne geçmeye çalışma".
- [1:27:50] **Parabolik long için üç şart:** giderek dikleşen eğim, genişleyen kırmızı mumlar, artan hacim. Bugünkü sıçramada yok.
- [1:48:45] SNDK (?) zayıf giriş, stop'u sıkı tuttu. [2:20:12] Hızlı flush gelmezse işlem yok.
- [1:53:21] SNDK'da yılbaşı AVWAP'ı fikri iyi: fiyat daha önce iki kez saygı göstermiş.
- [1:53:21]-[1:55:48] Piyasayla uyumluyken 6-7 pozisyonu birden açabiliyor; "beni kopyalamayın".
- [2:03:58] En büyük düşüşler en iyi dönemlerin ardından gelir; Aralık'taki %26'yı da buna bağlıyor.
- [2:23:51] Pozisyondan yalnız normal seansta çıkar. [2:25:49] İlk yılları tek başına çalıştı; topluluklar çoğunlukla katkı vermiyor.
- [2:38:21] 2024'teki 3 aylık düşüş: stop'lara uymama, kayıp serisinde boyut büyütme, intikam işlemi. Toparlanmada eylül rallisi de şans oldu.
- [3:10:04] Flush gelmedi, yeni işlem açmadan kapattı.

## 21 Oca 2026, Almost there (59:10) (`f6w0PgDU8Rk`), tam

- (Altyazı yok; metin yerel ses tanımadan, hisse adları hatalı olabilir. Az konuşuyor: aynı gün ~4 saatlik Richard röportajı vermiş.)
- [2:52] **Altın/gümüş short günü:** dün "bir gün daha yükselsin" demişti; bugün ilk aşağı kırılımdan sonra düşen EMA'ya çekilmede short açtı. Tutmazsa gün içinde yeniden dener.
- [5:07] USAR long stop oldu: 1 dk mum dibi, ~%1 stop çok dardı; %2 olabilirdi. Hisse sonra ~%12 yükseldi.
- [13:14] Gümüş altından zayıf. [16:15] 15 dk zayıf kapanışı iyi giriş sayıyor; alım gücü bitti.
- [19:26] Metal short'una büyük yüklendi, bugün yeni long yok.
- [26:15] OKLO pullback'ini almadı: haftalık 9/21 altında, endeksler de düşen EMA altında.
- [29:44]-[38:04] IWM çok güçlü. Yukarı gap sonrası bir pozisyonun (ALAB ?) stop'unu günün dibinden başa başa çekti.
- [41:37]-[50:50] Hisseler artık dar aralık kurmadan EMA'ya değip aynı gün fırlıyor, dar aralık kırılımı işlemek zor. 2000'lerin NVDA/emtia grafikleri 9 EMA üstünde dar mumlarla beklerdi: "A+ beş yıldız". Bu yüzden haftalığı da seviyor.
- [45:55] **Metal short hedefleri:** ilk 21 EMA, 50 EMA'da tamamını kapatır.

## 11 Ara 2025, Skip (1:18:28) (`5bvxZzfFS3Q`), tam

- (Altyazı yok; metin yerel ses tanımadan, hisse adları hatalı olabilir. FOMC ertesi gün.)
- [3:06]-[6:56] Dün QQQ/IWM ~%2 yukarı, bugün vadeli %1,5 aşağı. HOOD long: zirve AVWAP'ı + önceki tepeye çekilme.
- [8:28] Piyasa kutuplaşmış; aynı anda iki yönde işlemde kötü olduğu için tek yöne bağlı kalıyor.
- [10:32] IREN tam 50 EMA'ya sıçrayıp reddedildi: temiz short örneği (sonradan bakınca).
- [15:32] Uzay ve güneş enerjisi taramada öne çıkan temalar.
- [38:59]-[40:21] RIVN stop'unu 28 Kasım mumunun dibine çekti, 21 EMA ile izliyor.
- [33:07],[1:02:18] QQQ 9 EMA'yı tutmazsa ~600'e, Ekim 2020 gibi çift dip/yükselen dip olasılığı; IWM daha güçlü.
- [54:05]-[59:52] Plan "hiçbir şey yapma" iken dayanamayıp PL short açtı, hızla stop oldu: "bu aşırı işlem".
- [1:10:33]-[1:16:28] Bir kayıptan sonra plana döndü; hisselerdeki sıçrama endeksinki kadar güçlü değil, yeni işlem yok.

## 17 Kas 2025, One more try (2:18:37) (`j-aVxAC5bWo`), tam

- (Altyazı yok; metin yerel ses tanımadan, hisse adları hatalı olabilir.)
- [4:47]-[10:57] Küçük şirket listesinin %90'dan fazlası 9/21/50 altında; endeksi dev şirketler tutuyor: sağlıksız, kolay para ortamı değil.
- [15:41]-[17:36] Short için ideali düşen EMA'ya **yukarı gap**; aşağı gap'te asılı duran hisseye short'un isabeti düşük.
- [19:46]-[21:01] **Short long'dan hızlıdır:** düşüş trendinde uzun taban olmaz, 1-2 günlük sıçrama sonrası iner; bu yüzden short girişinde daha agresif, long'da daha seçici.
- [23:42] Piyasa ortamı formasyondan önemli: düşüşte hisselerin %80-90'ı endeksi izler; GRAL güzel göründüğü hâlde almadı.
- [43:45] Düzeltmede işlem yapmamak da endeksi yenmektir.
- [50:40]-[57:12] Dört işlem (QUBT, BE, NVTS ? short + UVXY long), toplam risk ~%2 veya altı; eski short'ların kâr yastığı var. HOOD short'u kapandı.
- [58:52]-[1:00:05] Short'lar tutmazsa geri çekilip long arar ya da bekler.
- [1:04:35] SNDK'yi 9 EMA altı kapanıştan önce short'lamaz.
- [1:13:02] AMD short'u (cuma): ilk 15 dk 9 altı kapanış → düşen 5 dk 9'a geri test.
- [1:18:50] İşlem riski <%0,3, stop %1,3-1,4. [1:32:11]-[1:34:53] Tekrar giriş sınırı yok, ama yalnız yastık varken; art arda stop'ta bırakır. IONQ/QUBT'yi defalarca denedi.
- [1:29:05] Gerçek dipte 60 dk 9 geri alınınca birkaç gün kaybedilmez; kaybediliyorsa dip değil.
- [1:35:54] 2025'te 900'den fazla işlem. [2:00:21] En uzun kayıp serisi 18, belki 20'den fazla. Yıl içinde birkaç ~%15'lik düşüş, ekim ortasında ~%20.
- [2:04:19]-[2:06:00] Ekim dersi: hem güçlü long'lar hem kırılımlar varken yalnız short'a saplanıp aşırı işlem yaptı; rahatsızsan az işlem yap.
- [2:11:06]-[2:14:12] Bilançoda ~%5 yastık varsa bir kısmını satıp kalanı taşır. Ekimdeki şok günde long'lar stop: bir günde ~%10-12. Kuyruk riski yüzünden aşırı kaldıraç yok.

## 14 Kas 2025, Chilling (1:32:34) (`LcGmyo5ASt4`), tam

- (Altyazı yok; metin yerel ses tanımadan, hisse adları hatalı olabilir. 26:00'dan önce konuşma yok.)
- [26:00]-[28:55] Çarşamba günkü ilk yayını düzeltmenin başına denk geldi. HOOD short'unu haftalık 21 civarında kapatıyor.
- [28:55]-[33:03] CRCL ? ve CLSK ? parabolik long'larını atladı: her hareketten kazanmaya çalışmak hataları çığ gibi büyütür.
- [37:46] İki olası yol: çift dip ya da düşen 9/21'e sıçrama + yeni düşüş. [45:37] Benzer örnekler: Şubat 2025, Ocak 2021.
- [48:06]-[49:42] ONDS kazanç gap'ini doldurup kırıyor; güçlü ama dar stop koymak zor.
- [56:07]-[59:37] **Short'u zayıflığa kapatır**, EMA ile izlemez; genelde 2-3 günde. Pozisyonları tek tek, bütününü ya da çoğunu kapatır. Long'u ise 9 EMA ile sonuna dek izleyebilir. Oynak piyasada seans öncesi kısmi satış da yaptı.
- [1:06:48] Boyut ortalama %25-30; HOOD ~%40, UVXY %20-25.
- [1:09:22] Risk işlem başına ortalama ~%0,5, sıkça daha az; boyut özsermayeye göre, marj hariç.
- [1:19:45]-[1:27:46] AMD short'u küçük kayıpla (~%0,2-0,25) stop, bir kez daha denedi. SNDK için 9 altı kapanış şart.
- [1:26:29] Pazartesi yukarı gap = short fırsatı.

## 3 Ara 2025, HOOD (1:27:11) (`DkTMrA2_9Ts`), tam

- (Altyazı yok; metin yerel ses tanımadan, hisse adları hatalı olabilir. Tanımanın takıldığı bölüm yeniden döküldü.)
- [2:48]-[19:25] Dün birçok hisse düşen EMA'dan dönüp zayıf kapandı (NVDA, ALAB, AFRM 50'den); yalnız SNDK güçlü. Kripto sıçraması güçlü.
- [21:13]-[22:39] Short'lar aşağı uzamış: 21'in 9'a yaklaşmasını ya da 50'ye sıçramayı ister. Long tarafında da isim az, net plan yok.
- [23:57] CLSK short'u için 50 + AVWAP bölgesi.
- [27:10]-[29:51] İki senaryo: 9/21'e çekilip destek ya da ilk düşen tepe ve uzun düşüş. "Daha az işlem zamanı."
- [32:38]-[34:58] Endeksler 9 üstündeyken short rahatsız ediyor; short'un iyi yeri günlük 21/50'ye veya haftalık 9/21'e sıçrama.
- [37:43]-[40:23] COIN long: yalnız sıçrama işlemi, ilk hedef 50 EMA.
- [45:40]-[47:05] TSLA'da dün stop olup yeniden girdi: AVWAP + saatlik 150 + günlük 9/21. [1:15:08] Tetik: 5 dk 9 üstü ilk kapanış ve önceki 5 dk mum tepesi.
- [49:57] SOFI long: göreceli güç, sıkı aralık, bütün EMA'ların ve AVWAP'ın üstünde.
- [57:03]-[1:03:08] **HOOD'u kaçırdı:** saatlik 150 + günlük 9/21 + dolmamış gap + AVWAP. Üç olası tetik: önceki 5 dk mum tepesi, açılış aralığı, 5 dk 9 üstü ilk kapanış; stop en çok ~%1,5.
- [1:08:22] Liderin böyle fırlaması "fazla ayı olma" işareti. [1:10:41] 130-132'deki gap direncine doğru kovalamadı.
- [1:12:30] 25 bin $ altı nakit hesapta da %25-33'lük 3-4 pozisyon mümkün.
- [1:15:08] ONDS stop. [1:21:18] AVWAP'ı günlük grafikte son salınım tepesine koyar.

## 13 Kas 2025, Pullback short (2:08:09) (`FZkEYHznIKM`), tam

- (Altyazı yok; metin yerel ses tanımadan, hisse adları hatalı olabilir.)
- [9:24] Dün birçok hisse düşen 9/21'de reddedildi. **En iyi short: 50 EMA kaybından sonra düşen 50'ye ilk sıçrama.** Zaten uzamış zayıfları kovalamaz.
- [21:51] Plan: aşağı gap'ten sonra QQQ ~619'a / EMA'lara sıçramayı bekle, sonra short. HOOD short'u salı gününden. IWM göreceli zayıf.
- [34:09]-[43:43] Açılış sıçramasında UUUU (~%0,4) stop; "aşağıyı biraz kovaladım". [46:30] MP stop'unu yanlış yazmış, hata şans eseri lehine oldu.
- [46:30],[53:45] SNDK 9 EMA üstündeyken short yok; bu kuralı kendine sık sık tekrarlıyor.
- [50:05] Sıçramaya short, dönüş noktasında en dar stop'u verir. [51:06] UVXY'ye ekleme: çoğu eklemesinin tutmadığını söylüyor, risk <%0,25.
- [1:11:51] Marj sınırı yüzünden COIN short'unu açamadı.
- [1:24:58] 2020-21'de gün içi sıçramalara kanardı; önce günlük resme bak.
- [1:29:56]-[1:31:23] Long stop'u ~%80 günün dibi; mum genişse 5 dk mumunun dibi. [1:31:23]-[1:34:46] 2025'te açılış aralığı kırılımı zorlaştı: alt zaman diliminde aşağı sarkma + geri alma + 5 dk kırılımını tercih ediyor; günlükte yine kırılım gibi görünür.
- [1:38:36] TSLA short bölgesi: AVWAP + günlük 21 + 50/150 çakışması.
- [1:44:46] Piyasa kararı izleme listesinden: 100 hissenin 90'ı zayıfsa 10 güzel grafiği yok sayar.
- [1:53:19] QQQ 15+ haftadır haftalık EMA'ya dönmedi; haftalık 21'e (~580) çekilme normal, yeni yükseliş için ideal. Eylül 2020 benzetmesi.
- [2:03:19]-[2:06:06] Short kısa sürelidir, 9 üstü kapanışı beklemeden zayıflığa kapatır: short "tatlı", asıl kâr long'dan.

## 12 Kas 2025, My first stream (1:45:40) (`7NKlKaRIW9g`), tam

- (İlk yayın. Altyazı yok; metin yerel ses tanımadan, hisse adları hatalı olabilir.)
- [2:47] Günlük akış: önce piyasa taraması (EP ve kırılımlar), gap'lerin çokluğundan piyasa havasını okur.
- [11:02] Endeksler yükselirken büyüme hisseleri kırılıyor; "kolay para dönemi bitti", yayına başlama nedeni de biraz bu: az işlem yapacak.
- [22:34] İki yönde liste tutuyor, yükü düşük, hafif short yanlısı. [23:37] İlk 15 dk'da genelde işlem açmaz: sahte kırılım çok.
- [34:39]-[36:56] QS short: 5 dk kırılımı; günlük 9/21 sıkışık, AVWAP altında, saatlik EMA'lar aşağı.
- [43:23] TSLA short'u için ~438'e (VWAP/EMA) sıçrama bekledi, gelmedi; kovalamadı.
- [49:26] Ortalama risk %0,5, o sıralar %0,3-0,4.
- [56:43],[1:01:59]-[1:10:21] QS birkaç sentle stop olup düştü. Stop 5 dk mum tepesinde (~%1,3); günün tepesi ~%2,8 olurdu ve boyutu yarıya indirirdi. "Dar stop'un bedeli."
- [58:42] Momentum hissesini erken short'lamak tehlikeli: 9 altı kapanış ya da aşırı uzama bekle. [1:06:01] SNDK iki ayda ~%370, en derin düzeltme ~%10.
- [1:22:01] Yarın için ideal: yatay gün ya da düşen EMA'lara yukarı gap.
- [1:37:21] QQQ ~28 haftadır haftalık 9 üstünde: derin çekilme olasılığı artıyor.
- [1:39:17] Zayıf listede 39 hisse. Endeks yükseliş trendindeyken short'ta kârı 2-3 günde alır (QUBT).

## 20 Ara 2026, TraderLion röportajı (3:40:36) (`-XRflzsd2H0`), kanal dışı, tam

- [5:05] İstatistikleri yalnız referans sayıyor, R katlarını hesaplamıyor. Kazananları 2025'e göre daha uzun tuttu.
- [7:07]-[12:11] **Ocak altın/gümüş short'u:** altın haftalık 9'un >%17 üstünde (~10 ADR), art arda gap'ler, genişleyen mumlar, hacim. 26 Ocak denemesi başa baş; tutan yaklaşık üçüncü deneme. Hedef günlük 21; fiyat 50'ye kadar indi.
- [13:12]-[18:21] Yukarı gap'i short'lamak aşağı gap'ten iyi. Tetik: açılış AVWAP'ı + önceki 1 dk mum dibinin kaybı. İlk 30 dk'daki her AVWAP reddi ayrı bir giriş.
- [18:21]-[22:24] Her biri %1 risk; altın stop'u <%0,5, pozisyon hesabın %100'ünden büyük. Olağan risk yıl başında %0,4, sonra %0,3.
- [22:24]-[26:28] Gümüşte ilk 30 dk'da ~%10 düşünce %15'ini kapattı. Kapanış güçlüydü, emin değildi; >2 kat hacim taşımasını sağladı.
- [27:29]-[37:39] **Parabolik sonrası sahte kırılım (UTAD):** yeniden 9/21 üstüne çıkıp sıkışan grafik çoğu kez tutmaz. Örnekler: 1720'ler Hollanda Doğu Hindistan, altın 1980, BTC 2013, MSTR 2024, TSLA Şubat 2020. Short açmasan da long'dan uzak tutar.
- [38:40]-[42:49] **Mart altın/gümüş yeniden short:** gümüş dolmamış küçük gap + zirve AVWAP'ında reddedildi, altın 9'da devam edemedi. Bir hafta önceki deneme stop. Kapatma haftalık 21 / günlük 150, aşağı gap'ler hızlanırken. Risk her biri ~%0,5.
- [43:51]-[58:05] **DELL long (Mart, ~36R):** bilanço gap'i, son bir yılın en yüksek hacmi, ~1,5 yıllık taban, sektör gücü. 9 altına sarkıp 15 dk geri alışta girdi, boyut %20-25. Piyasa düşerken yükseldiği için 21'e çekilmede satmadı. ~27 Nisan'da ~%250 long iken QQQ uzamasından hepsini sattı: erken.
- [59:06]-[1:05:08] MRVL: uzun taban + gap, 9'a gün içi çekilme. **En sevdiği an: EMA'lar iç içe, yeni yukarı dönüyor.** NBIS: önceki mum tepesi kırılımı; ideali bir gün önceki 9'a çekilmeydi. %15 güce satış, kalan 9 altında.
- [1:07:09]-[1:09:09] Düşüş hedefi <%15'ti, gerçekleşen ~%25-27; çoğu gerçekleşmemiş kârın geri verilmesi. Yüksek yükte bunu kaçınılmaz görüyor, asıl önemli olan anaparayı korumak.
- [1:10:10] GLW: 9-21 arasına aşağı gap ve dönüş; 27 Nisan'da önceki mum dibi kırılınca sattı.
- [1:12:12]-[1:15:16] IONQ: 21'e ilk çekilme. Yükselişin başında alınan uzun taşınır, ortasında/sonunda alınan daha çok güce satılır; **boyut aynı kalır**.
- [1:16:16]-[1:18:19] Petrolün Mart sonu sahte kırılımı, piyasa için ayı işareti saymadı. En iyi long günleri 2 ve 7 Nisan; gap'ten önce yüklüydü.
- [1:19:20]-[1:26:24] Haziran yatay (~%4-5 düşüş). Uyarılar: yarı iletkende dikleşme, haftalık dönüş mumu, AAOI ve RKLB gibi liderlerin endeksten önce bozulması, MRVL/ARM'de başarısız ikinci itiş.
- [1:26:24]-[1:35:32] **9 Temmuz SOXX/SOXS short:** 50 kaybından sonra düşen 9'a yukarı gap, QQQ güçlü görünürken sektör zayıf; 5 dk mum kırılımı, stop günün tepesi, ilk denemede tuttu. Yeniden giriş: fiyat ana direnç/AVWAP altında kaldıkça ve yeni zayıflık gösterdikçe.
- [1:35:32]-[1:39:37] CRWV: aynı gün, sektörden zayıf hisse + gap direnci. Short'u kapatırken sektör ETF'si ve QQQ'nun desteklerine bakar.
- [1:40:37]-[1:43:39] **SK Hynix (23 Temmuz):** kendi grafiğinde EMA'ların üstünde, kırılım gibi. Ama sektör düşen 50'ye **ilk** sıçramada; kırılım tuzaktı. Bilançodan önce kapattı.
- [1:44:39]-[1:46:40] GLW'nin hacimli son yükselişi "son havai fişek": diğer liderler kırılırken tek kalan lider. Dönünce long'ların çoğunu kapattı.
- [1:48:41]-[1:50:43] ARM Nisan: kırılım denemesi stop, ertesi gün 9'a aşağı gap'te yeniden giriş. Artan likidite kurumsal ilgi işareti.
- [1:51:43] Ay sonuçları: Ağustos ~−%2, Eylül ~−%6.
- [1:52:43]-[2:04:55] **SNDK:** ~%8.000 yükseliş, temmuzda >%50 düşüş. Ağustos'ta erken short stop; eylülde kırılım long'u açıp 9 kaybında çıktı. 5 Ekim: başarısız kırılım + düşen 9'a sıçrama, stop ~%1,7. 7 Ekim'de 9/21 + AVWAP'ta ekledi, neredeyse stop oluyordu. SNDQ ile işledi. QQQ zirvedeyken kendinden kuşkulandı.
- [2:04:55]-[2:10:01] Ekim short'unun dört nedeni: IWM zayıflığı, izleme listesinde düşüşler, parabolik sonrası sahte kırılım, yabancı liderlerin zayıflığı (SK Hynix, Kioxia, UMC).
- [2:11:02]-[2:14:06] **Güncel liste tanımı:** lider = 50 ve 150 EMA üstünde; vasat = ikisinin arasında; zayıf = ikisinin altında. Her liste >500 M $ ve 100-500 M $ hacme bölünüyor. Short için ayrı tarama yok: zayıflar eski liderlerden gelir.
- [2:15:07]-[2:17:09] Odak listesi 5'ten az ile 20 arasında. Genelde 5-8 pozisyon, en çok 15 (Ağustos).
- [2:18:12]-[2:21:14] **DUST (10 Kasım):** önceki gün gap'te erken deneme stop; ertesi gün AVWAP altına gap'te girdi. Altın yerine DUST: yüksek ADR, alım gücünden tasarruf. Tamamını önceki dip bölgesinde kapattı.
- [2:22:14] SOXS Ekim ve Kasım: 21'e sıçrama + haftalık 9. [2:23:15] SK Hynix 7 Ekim: ABD grafiği iyi görünürken Kore grafiği bütün EMA'ların altındaydı.
- [2:26:16]-[2:28:18] İşlemlerin en az ~%80'i pullback; kırılımlar bir gün yeniden daha iyi çalışabilir.
- [2:31:19]-[2:36:26] **25 Kasım dönüş long'u:** %3 aşağı gap, Nisan dibi AVWAP'ı. İlk QQQ/yarı iletken denemesi stop. Yarı iletkeni daha çok uzadığı ve nisan gap'ine değdiği için seçti. Plan 21 EMA'ydı, 9 civarında erken sattı; fiyat 21'e gitti.
- [2:38:29]-[2:41:33] Normal boyut %21-22. "75 gün işlem yapmama" ve daha az short hedefleri tutmadı. 2026'yı piyasanın hediyesi sayıyor, 2027'yi daha zor bekliyor.
- [2:42:36]-[2:48:38] **Üç hata:** ARM'ı (18 Mayıs) stop çalışmadan ertesi gün satmak; ağustosta 15 long; iyi dönem sonrası vasat giriş, kovalama, stop oynatma.
- [2:49:40]-[2:53:43] 3x ETF matematiği yalnız >%5 gibi büyük gap'lerde anlamlı; gecelik gap riski de katlanır.
- [2:53:43]-[2:57:49] Boyutu hesaptan yavaş büyüt: ufak düşüşte ayrıca küçültmek gerekmez.
- [2:58:49]-[3:00:50] İyi dönemden sonra para çek; "tepeden yalnız %3 aşağıdayım" rahatlığını kırar.
- [3:00:50]-[3:07:56] **Agresif yüklenme:** pencere 1-2 gün; 1-3 günde 5+ yeni pozisyon (20 Mayıs'ta günde 8). Şartlar: ay içinde kâr/çalışan 1-2 pozisyon **ve** genişlik dönüşü + hisse-endeks çakışması. Düşüşte ya da kayıp serisinde yapılmaz.
- [3:07:56]-[3:09:57] Her işlemi baştan stop olmuş sayar. [3:12:00]-[3:16:05] Temel veriler fiyatı geriden izler; sosyal medyaya yalnız hafta sonu bak.
- [3:18:10]-[3:23:16] Hataları yazmak sorumluluk yaratır; haftalık grafikte trend başlangıçlarını kendin incele, kopyalama.
- [3:31:21] Küçük hesabı büyük hesap gibi yönet: sonuç değil süreç. [3:36:26]-[3:39:27] Yarı zamanlı çalışan işlem kaçıracağını kabul etmeli; %10-20 ekran süresiyle, deneyimden sonra, üç haneli getiriyi mümkün görüyor (kendi tahmini).

---

# BÖLÜM D: Birleştirilmiş strateji

Hazırlanma tarihi: 24 Aralık 2026. Kanal: [@martinlukkt](https://www.youtube.com/@martinlukkt)

## 0. Bu belge neye dayanıyor

**Kanaldaki 117 videonun 117'si de baştan sona okundu** (24 Aralık 2026). Liste Bölüm B'de, video notları Bölüm C'de. Altyazısı olmayan 17 yayın yerel ses tanımayla yazıya döküldü; bu yayınlarda hisse adları ve sayılar daha sık hatalı olabilir, notlarının başında belirtildi. Kanal dışındaki [R] röportajı da baştan sona okundu. Yayınların çoğu 1 ila 3 saat sürüyor. Videolar izlenmedi, yalnızca transkript ve yazılı kaynaklar kullanıldı. Yani grafik üzerinde gösterip sözle anlatmadığı ayrıntılar burada yok.

Köşeli parantezdeki tarih, örneğin [22 Eki 2026], bilginin geldiği yayını gösterir. Zaman içinde değişen ya da çelişen noktalar bölüm 13'te toplandı.

| Etiket | Kaynak | Ne kadarı okundu | Güven |
|---|---|---|---|
| **[R]** | [TraderLion röportajı, 20 Ara 2026](https://www.youtube.com/watch?v=-XRflzsd2H0), 3 sa 40 dk | Transkriptin tamamı | Yüksek, kendi sözleri |
| **[K]** | [Kasım özeti yayını, 30 Kas 2026](https://www.youtube.com/watch?v=QGPxe8TH27Y) | Transkriptin tamamı | Yüksek, kendi sözleri |
| **[V1]** | [28 Eki 2026, SOXX short](https://www.youtube.com/watch?v=iMBI3ZcQ6sU) | Transkriptin tamamı | Yüksek, kendi sözleri |
| **[V2]** | [27 Eki 2026, Strong bounce](https://www.youtube.com/watch?v=cxh5np47P9w) | Transkriptin tamamı, otomatik altyazı yer yer bozuk | Yüksek, kendi sözleri |
| **[V3]** | [2 Kas 2026, DRAM fat finger](https://www.youtube.com/watch?v=CTHrTYHqZTw) | Transkriptin tamamı | Yüksek, kendi sözleri |
| **[V4]** | [26 Eki 2026, EWZ crash](https://www.youtube.com/watch?v=YXWBRbXQGBk) | Transkriptin tamamı | Yüksek, kendi sözleri |
| **[S]** | [martinluk.com SSS](https://martinluk.com/faq/index.html) ve [soru-cevap indeksi](https://martinluk.com/qa/index.html) | 144 sorudan 113'ü (23 Haz - 30 Kas 2026) | Orta-yüksek. Bağımsız hayran sitesi. Üç yanıtı Kasım yayınının transkriptiyle karşılaştırdım, üçü de tuttu |
| **[Y]** | Trading Resource Hub yazıları: [2024 dersleri](https://tradingresourcehub.substack.com/p/martin-luk-283-usic-2024-key-lessons), [short çalışması](https://tradingresourcehub.substack.com/p/martin-luk-study-process) | Özet | Orta-yüksek, ama daha eski dönem |
| **[Ü]** | [Market Wizard Study](https://marketwizardstudy.com/studies/martin-luk-strategy), [James Muninn dizisi](https://en.rattibha.com/thread/2117629160348668285), eski röportajların özetleri ([2025](https://youtubesummary.com/summary/lS9zbnLi1Gg), [2026 başı](https://youtubesummary.com/summary/VKNEJA5r8zw)) | Özet | Orta. İşlemler yayınlardan yeniden kurulmuş, broker kaydı değil. İlk ikisi ürün tanıtımı da içeriyor |

---

## 1. Tek paragrafta strateji

ABD hisselerinde ve ETF'lerinde, birkaç günden birkaç haftaya uzanan çift yönlü swing trade yapıyor. Güçlü trenddeki likit bir isim, birkaç desteğin çakıştığı yere (9/21/50 EMA, anchored VWAP, eski tepe, gap) geri çekilince alıyor. Zayıf bir isim aynı türden bir dirence sıçrayınca short açıyor. Girişi 1, 5 veya 15 dakikalık grafikte zamanlıyor, böylece stop çoğunlukla %1-2 civarında kalıyor. İşlemlerin yaklaşık %78'i zarar ediyor. Kazancı, az sayıda çok büyük kazanan getiriyor.

## 2. Performans ve gerçek maliyeti

| Dönem | USIC getirisi | İşlem | İsabet |
|---|---|---|---|
| 2024 | +%283,1 (6.) | 104 kazanç / 319 kayıp | ~%23 |
| 2025 | +%969,8 (1., bölüm rekoru) | 209 kazanç / 731 kayıp | ~%22 |
| 2026, 31 Ekim'e kadar | +%2.115,4 (1., kesinleşmedi) | - | ~%23 [Ü] |

- **Doğrulama:** Getirileri yarışmayı düzenleyen kurum broker ekstreleriyle kontrol ediyor. Bağımsız denetim değil. ([kaynak](https://completetradersedge.com/?p=237705))
- **Aralık 2025:** Tek ayda yaklaşık -%26. Kendi incelemesinde o ayki işlemlerin yaklaşık %46'sını kaçınılabilir hata saymış.
- **2021:** Yaklaşık -%50.
- **2026 getirisinin dağılımı:** Eylül sonunda +%785,8, Ekim sonunda +%2.115,4. Yani yılın sonucunu büyük ölçüde tek bir ay belirledi.
- **Kendi ifadesi:** Kârının çoğu, işlemlerinin belki %5-10'undan geliyor. [V2]
- **Yoğunlaşma:** Bir üçüncü taraf veri setinde +300R'lik toplamın +220R'si yalnızca 10 işlemden geliyor. [Ü]
- 2026'da kendi isabet oranı ~%20 (Kinfo, Ekim itibarıyla). [22 Eki 2026]
- 2022'yi ~%4-8 kârla kapattı; kazancın çoğu tek işlemden: doğalgaz (BOIL), 9 EMA takibi + güce satış. [24 Tem 2026]
- Başlangıç: Ekim 2020; ilk ralli hesabı ~3 katına çıkardı, Şubat 2021'den sonra ~%50 geri verdi. [22 Haz 2026]
- Haziran 2026 başı: zirveden ~%20 düşüş, bir günlük endeks short'uyla ~%6-7'ye toparladı. [10 Haz 2026]
- 2025 getirisinin yarısından fazlası kaldıraçtan; kaldıraçsız kendi tahmini ~%300-400. [26 May 2026]
- Tam yüklüyken tek günde ~%10 hesap düşüşü olağan (12 Mayıs 2026). [12 May 2026]
- Short tarafında da kaldıraç yüksek: 2 Mart 2026'da ~%300 short. [2 Mar 2026]
- 2025: +%969, ~1.100 işlem. [7 Oca 2026]
- 17 Kasım 2025 itibarıyla kendi beyanı: yılda 900+ işlem, 18-20+ ardışık kayıp, birkaç ~%15 ve ekim ortasında ~%20 düşüş (tepe-dip, toplam özsermaye). [17 Kas 2025]
- Aylık sonuç (kendi ifadesi): Ağustos ~−%2, Eylül ~−%6. Bunlar aylık; ağustostaki ~%20-25 düşüş tepeden dibedir. [R]
- 2026'da en büyük düşüş ~%25-27, hedef <%15'ti. Çoğu açık kârın geri verilmesi. [R]
- Haziran 2026'yı ~%4-5 düşüşlü yatay ay diye anlatıyor; 10 Haziran yayınındaki "zirveden ~%20" ile uyuşmuyor (farklı ölçüm olabilir). [R]

## 3. Hisse evreni ve tarama

**Seçim ölçütleri**
- Birinci ölçüt likidite. Yüksek ADR'li isimleri ancak likitse işliyor. [S]
- 2024'te ADR'si %5'in üzerindeki isimleri tercih ediyordu, katı bir kural değildi. [Y]
- Sıcak temalar: aynı sektörden birçok ismin taramaya birlikte düşmesi. [Y]
- Bilançosuna 5 günden az kalan isimlerden genellikle uzak duruyor (yaklaşık %95). [S][V4]
- **Bilançoya pozisyon taşıma:** Son yaklaşık beş bilançonun gap'lerine bakıp ortalama hareket kadar kâr tamponu arıyor. COIN için %5'ten fazla, hatta %7-8 istiyor. Tampon yetersizse en az yarısını satıyor ya da çıkıyor. [V4]
- Sektörü ve endeksiyle birlikte hareket eden hisseleri işlemek daha kolay. [V4]

**TradingView taramaları** ([ayarlar](https://martinluk.com/screeners/index.html))

| Tarama | Sıralama | Temel filtreler |
|---|---|---|
| Premarket | Piyasa öncesi değişim | Piyasa değeri > 100M $, 10 günlük ort. hacim > 500 bin, fiyat x hacim > 50M $, haftalık volatilite > %3,5 |
| Leader | 1 aylık performans | Piyasa değeri > 100M $, 10 günlük ort. hacim > 500 bin, haftalık fiyat x hacim > 300M $ |
| Potent | Günlük değişim | Fiyat > 50 EMA ve ≥ 21 EMA, piyasa değeri > 100M $, fiyat x hacim > 50M $, haftalık volatilite > %3,5 |

Dolar hacmi filtresini 100M $'a çıkarmayı düşündüğünü söylemiş. [S]

**İzleme listesi üç sınıfa ayrılıyor** [Y]
- **Lider:** 9 > 21 > 50 EMA
- **Vasat:** karışık dizilim
- **Zayıf:** 9 < 21 < 50 EMA
- Listeler Eylül 2026'da dolar hacmine göre de bölündü: >500M $/gün (öncelikli) ve 100-500M $/gün. [21 Eyl 2026]
- AVWAP çapası seçimi: fiyatın geçmişte birkaç kez tepki verdiği çapayı kullan (ARM örneği). [10 Eyl 2026]
- Eylül 2026 liste sayıları: 55 zayıf / 31 vasat / 46 lider. ~200M $/gün altına düşen isim ikinci kademeye alınıyordu. [3 Eyl 2026]
- Aynı temadan seçim sırası: dolar hacmi → ADR → teknik ayrıntı (undercut & rally, inside day, daralma). [25 Ağu 2026]
- Güç ölçüsü: düzeltmede az düşmek kadar, sıçramada herkesten hızlı toparlanmak da sayılır (AXTI). Piyasa değerine göre çok yüksek dolar hacmi olumlu. [17 Ağu 2026]
- Mega cap (>100 milyar $) ve küçük şirket (<5 milyar $) için ayrı listeler tutuyor; asıl işlem ortadaki likit ve hızlı isimlerde. [10 Ağu 2026]
- Sektör gücü ölçütü: aynı sektörden 4-6 hissenin birlikte iyi görünmesi, ardından ETF teyidi. [3 Ağu 2026]
- Geniş alış-satış makası olan hisseyi (STRL) kurulum iyi olsa da bırakır. [24 Haz 2026]
- Piyasa uzamışken geride kalan (laggard) hissenin güzel kırılımı alınmaz; aynı grafik yükselişin ilk 1-2 haftasında alınabilir (OKLO). [5 Haz 2026]
- "Ezilmiş ama likit" hisse: %90 düşmüş olduğu hâlde günlük >100 M $ işlem görüyor ve grubu güçleniyorsa takip et (CVNA 2023, ENPH 2026). [21 May 2026]
- Seçim önceliği (Nisan 2026): sıcak sektör > ADR > likidite; vasat grafikli sıcak sektör, güzel grafikli soğuk sektöre tercih edilir. [15 Nis 2026]
- Açılış öncesi akış: tarama → listede olmayanları ele → lider/orta/geride listeleri. Orta → lider terfisi çokluğu breadth göstergesi. 50/50 olan eklenmez. [9 Nis 2026]
- İzleme listesi tanımı (Mart 2026): lider = fiyat > 50 EMA ve 50 > 150; geride = fiyat < 50 ve 50 < 150; orta = diğerleri. Kapanıştan sonra, piyasa dururken hazırlanır. [12 Mar 2026]
- Güncel liste tanımı (Aralık 2026): lider = 50 ve 150 EMA üstü, vasat = ikisinin arası, zayıf = ikisinin altı. Short adayları ayrı taranmaz, listelerde zayıflayan eski liderlerdir. [R]

## 4. Piyasa rejimi

Makro tahmin yapmıyor. Baktıkları:

1. **Kendi izleme listesi.** İsimler lider listesinden vasat ve zayıf listesine düşüyorsa piyasa bozuluyor demektir. En önemli göstergesi bu. [R]
2. **IWM ile QQQ karşılaştırması.** IWM zayıf kalıyorsa long tarafta temkinli oluyor. [R]
3. **Kendi işlemlerinin geri bildirimi.** İyi görünen long'lar art arda stop oluyorsa ortam değişmiştir. [Ü] Hiçbir şey yürümüyorsa boyut küçültüyor. [S]
4. **Uzama.** QQQ bir aydan uzun süre 9 EMA'ya dönmeden yükselmişse kârı güce satıyor. [R]

5. **Hızlanma.** Ekim 2026'da ayı tarafına geçmesinin ana gerekçelerinden biri, yarı iletken ETF'sinin iki ayda yaklaşık %100 yükselmesiydi. Mart'taki düşüşü ise öncesinde böyle bir hızlanma olmadığı için farklı değerlendiriyor. [V3]

**Fırsat penceresi dar.** 2026'da iyi girişlerin 2-3 günlük kısa pencerelerde geldiğini söylüyor. O günlerde agresif olup pozisyonları kurmayı, sonra yeni işlem açmadan yönetmeyi tercih ediyor. Trend uzadıktan sonra açtığı ek işlemler çoğu zaman kârı geri vermiş. [V1]

**Dikkat:** Parabolik yükselişin ardından gelen ilk toparlanma sahte kırılım olabilir. EMA'ların üstünde, sıkışmış ve boğa gibi görünür, ama çoğu zaman avantaj short taraftadır. Short açmasanız bile bu bilgi sizi yanlış long'dan korur. [R]

- Genişlik ölçüsü RSP ya da yeni tepe sayısı değil, üç izleme listesindeki isim sayısı. Listeye giren her isim önce lider olmuştur, zayıfladıkça alt listeye iner. [23 Eki 2026]
- Görüş değiştirme: short stop olduktan sonra fiyat bütün EMA'ların üstünde tutunuyorsa short denemeyi bırak. Hâlâ düşen 21'in altındaysa yeniden girilebilir. QQQ'nun düşen 21 üstünde kapanması ilk uyarı. [19 Eki 2026]
- İyi gün kendini belli eder: aynı anda 10-30 kaliteli kurulum çıkar. Kazananlar birkaç güne kümelenir, kalan günlerde işlem sayısını azaltmak asıl iştir. [16 Eyl 2026]
- Short'a dönüş sırası (Ağustos 2026): önce hisselerin listeler arasında aşağı kayması, sonra 9 EMA altındaki büyük şirketlerin artması, en son IWM kırılımı (teyit). [31 Ağu 2026]
- Aynı grafik, bağlama göre long ya da short'tur: endeksin yeri ve hissenin o ana kadar ne kadar koştuğu belirleyici. [31 Ağu 2026]
- 2008'den beri QQQ'nun %15-20'yi aşan her düzeltmesinden önce IWM göreceli zayıfladı (kendi gözlemi, 10+ örnek). Gerekli ama yeterli değil: her zayıflık düşüş getirmez. [28 Ağu 2026]
- 27-28 Ağustos short dönüşünün dört nedeni: long'lardan kötü geri bildirim, temaların 50/150 altına inmesi, yukarı gap'in zayıfları dirence taşıması, ilk short'ların hemen çalışması. [28 Ağu 2026]
- Uzun yükselişin sonunda uyarı dizisi (nokta-com incelemesi): liderlerin haftalık 9/21'i endeksten önce kaybetmesi, alçalan tepe, "güzel" haftalık kırılımların tutmaması. Yanlış alarm da olur (Temmuz 1999). [10 Ağu 2026]
- Öncelik sırası: hisseler ve genişlik kararı verir, endeks grafiği giriş zamanını. [4 Ağu 2026]
- Stop olduktan sonrası da bilgidir: stop sonrası hisse hemen toparlanıyorsa piyasa o kadar kötü değildir; daha da düşüyorsa yön değiştir (Temmuz 2026: RIVN/HOOD long stop → short'a geçiş). [28 Tem 2026]
- Sayımla rejim ölçüsü: lider/orta/zayıf listelerindeki hisse adetlerinin haftadan haftaya kayması. [27 Tem 2026]
- Long'a dönmek için 4 şart: genişlik artışı, kırılımların devam etmesi, long denemelerinin kazandırması, QQQ'nun düşen 9 EMA üstüne çıkması. [23 Tem 2026]
- Lider hissede tepe belirtileri (QCOM 1999-2000): rekor haftalık hacim (piyasa değerinin 1/4'ü ve üstü), genişleyen mum boyu, endeksten önce tepe, haftalık 9'un ilk kaybı. Asıl düşüş ~3 ay sonra başlayabilir. [22 Tem 2026]
- Kendi işlemleri göstergedir: 10-20 art arda stop = piyasa stile uymuyor. Trendin sonunda eski kazananların kârı bu uyarıyı gizler. [15 Tem 2026]
- Genişlemeden dağılıma geçiş işaretleri (Haziran-Temmuz 2026): yeni long'lar çalışmıyor, dev mumlar ve gap'ler birbirini izliyor, izleme listesinde "lider"den "orta"ya kayma, liderlerden ilk kırılanlar (AAOI, GLW, LITE). [13 Tem 2026]
- Yüksek hacimli kırılım şart değil: son yılların en güçlü rallisi önceki aylardan düşük hacimle yürüdü. [13 Tem 2026]
- QQQ kısa vadede 20 EMA altında olsa da yüklü kalma koşulu: hisselerin çoğu yükselen EMA'larında, IWM göreceli güçlü, liderlerde toplu kırılma yok. (Sonraki hafta bu koşul bozuldu, 1-2 Temmuz'da sattı.) [24 Haz 2026]
- Karşıt duygu göstergesi: sohbette dip alımı soruları tepede çok, gerçek dipte neredeyse yok. [12 Haz 2026]
- Genişleme sonu işaretleri (Haziran 2026 başı): liderler 50 EMA'nın ~%50 üstünde, %30'luk gap'te dev hacim, sohbette herkes çekilme almak istiyor. [5 Haz 2026]
- QQQ uzama ölçüsü: 150 EMA'ya uzaklık. 1998-99'da ilk bacak ~%26-27, 2000 tepesi ~%28-30. Mayıs 2026 sonu ~%15. [28 May 2026]
- Büyük IPO'lar duygu göstergesi: ilk aylarda patlıyorsa tepeye yakın (PLTR 2021), yatay/düşükse boğa sürebilir. [22 May 2026]
- Aynı gün açılan 4-5 yeni girişin hepsinin stop olması piyasa alarmıdır. [12 May 2026]
- IWM'in daha alçak tepe yapıp EMA altında kalması (QQQ zirvedeyken) büyük düzeltmelerin erken uyarısı. [29 Nis 2026]
- Haftalıkta tepe teyidi: önceki mumun tepesi aşılıp geri dönülmesi. Kendi ayı fikirleri çoğu kez günler-haftalar erken. [27 Nis 2026]
- Spekülatif/ucuz hisselerin coşması genelde rallinin geç evresi (RGTI Aralık 2024). [15 Nis 2026]
- Dip dönüşlerinde düşük hacim olumsuz sayılmaz; geçmiş dönüşlerin çoğunda hacim düşüşe göre azdı. [15 Nis 2026]
- Yeni yükseliş testi: endeks yükselen 9 EMA'ya ilk dönüşte destek bulmalı; en iyi long günü o gündür (7 Nisan 2026), ertesi günün gap'i değil. [8 Nis 2026]
- Nisan 2026 long'a dönüş işaretleri: IWM göreceli güçlü, liderler düzeltmede yükselen dip yapıyor (MRVL, DELL), endeks 9 üstüne gap. Hepsi yine de 2022 tipi tuzak olabilir: küçük dene, stop'lar söylesin. [1 Nis 2026]
- İzleme listesinde "geride" oranı breadth ölçüsü: ~%50 geride ise (21 Ekim 2026) endeks güçlü görünse de piyasa zayıf. [21 Eki 2026]
- Kesik piyasa belirtisi: her iki yönde devamlılık yalnız 2-3 gün. Çare: çok az işlem veya çabuk kâr alma. [23 Şub 2026]
- Kendi son 10 işlemin en iyi piyasa göstergesi: 8-10'u stop olduysa dur. [30 Oca 2026]
- Yükselen piyasada endeksin 21/50 EMA'ya değdiği gün, güçlü hisselerde dönüş/pullback alımı için en iyi gün. [20 Oca 2026]
- IWM/QQQ göreceli gücü: 2008 sonrası ≥%15 düşüşlerden önce genelde IWM geride kaldı (kendi elle sayımı, küçük örneklem). [8 Oca 2026]
- Piyasa gücünü mikro/küçük şirket listesinden okuma; ayı yanlılığı yaratır (Aralık 2025 hatası). [7 Oca 2026]
- Hem long hem short denemelerin tutmaması = trendsiz piyasa; hacimsiz tatil haftasında yeni işlem azalt (Aralık 2026). [23 Ara 2026]
- Önceki günün tepesini ve tüm EMA'ları bir günde geri alan sıçrama gerçek zayıf piyasada nadirdir: short tezini bırak. [17 Eyl 2026]
- Kendi izleme listesinin %90'ı zayıfsa kalan güzel grafikler yok sayılır (13 Kasım 2025). [13 Kas 2025]
- "Son havai fişek": diğer liderler kırılırken tek liderin (GLW, Haziran 2026) hacimle hızlanması; o da dönünce yükseliş bitmiş say. [R]
- Yabancı liderler erken uyarıdır: SK Hynix, Kioxia, UMC Ekim 2026'da ABD'den önce zayıfladı. [R]
- Hızlı yüklenme yalnız iki taraf da hazırsa: kendisi (ayda kâr, çalışan 1-2 pozisyon) ve piyasa (genişlik dönüşü + hisse-endeks çakışması). O zaman 1-3 günde 5+ pozisyon. [R]

## 5. Kurulumlar

### A. Pullback long (ana kurulum)

2026 işlemlerinin kendi tahminiyle en az %80'i pullback türünde; bu orana short'lar da dahil. [R]

**Koşullar**
- Göreceli güç: endeks düşerken dayanan isim.
- Tercihen uzun bir taban. Bilanço sonrası hacimli gap ve ardından yumuşak geri çekilme de olumlu. [R]
- **En sevdiği an:** EMA'lar birbirine yapışmış ve yukarı dönmeye yeni başlamışken. [R]
- Birden fazla desteğin çakışması, yükselen dipler, ortalamalara geçmişte saygı. [S]
- Sık silkeleme yapan, dalgalı hisselerden kaçınıyor. [S]

**Neden kırılım değil?** Pullback daha dar stop veriyor ve son dönemde daha az silkeleniyor. Ama bunun kalıcı olmayabileceğini, kırılımların bir gün yeniden daha iyi çalışabileceğini de söylüyor. [R]

- Long'larda sık kalıp: endeks dirence gap'lemişken açılış kırılımını alma, hissenin AVWAP + toplanan EMA'lara çekilmesini bekle (IREN). İlk giriş stop olup fiyat hızla toparlanır ve yatay giderse ikinci giriş daha iyi. [21 Eyl 2026]
- Kripto hisselerinde teyit beklemeden, alt zaman diliminde daha agresif giriyor; hareketler çok hızlı. [21 Eyl 2026]
- Güç ipucu: AVWAP/50 EMA direncinin hemen altında birkaç gün reddedilmeden, uzun alt fitillerle durmak (SMTC). Beklenen düşüşün gelmemesi kırılım habercisi. [16 Eyl 2026]
- Benzer iki güçlü isim varsa: daha sığ düzelten, EMA'ları önce geri alan, piyasa değeri daha küçük ve dolar hacmi artan olan. [16 Eyl 2026]
- Kısa tabandan, uzamış kırılımlar yalnız çok güçlü piyasada (Nisan 2026) çalışır; normalde daha uzun taban veya daha derin çekilme ister. [15 Eyl 2026]
- Gerçek liderler yükseliş boyunca haftalık 9 EMA'dan döner; günlük kötü görünse bile haftalık 9 yakınında dar riskli giriş arar. [25 Ağu 2026]
- Parabolik koşudan sonraki **ilk** sıçramada long alma: V toparlanma oranı düşük. Ağustos 2026'daki yarı iletken long'larından çıkardığı ders. [21 Ağu 2026]
- Pullback'i endeks de çekildiği gün al; endeks uzamışken alınan pullback'ler çoğunlukla stop oluyor (5-6 Ağustos 2026 karşılaştırması). [6 Ağu 2026]
- Hisse kadar sektör ETF'sinin de destekte (yükselen 9 veya gap) olmasını ister; sektör 50 EMA direncindeyse hisse iyi görünse de beklenir (ALAB). [5 Ağu 2026]
- Süper liderlerde haftalık 9 EMA: SNDK (~2 yıl, ~%5.000) ve QCOM 1999 bütün koşuyu haftalık 9 altında kapanmadan yaptı. Haftalık 9'a çekilme giriş, altında kapanış trendin sonu/duraklama. [4 Ağu 2026]
- Güçlü trendde desteğe dokunup hemen gitmeli; 21 EMA çevresinde günlerce oyalanma ivme kaybının erken işareti. [22 May 2026]
- Pullback vermeyen düz yükselişte alternatif: hareketin ilk 1-3 gününde gün içi giriş, stop günün dibi (CRWD, INTC Mayıs 2026'da hiçbir gün öncekinin dibini kırmadı). [21 May 2026]
- Asıl ölçüt üst üste binen destek sayısı (9/21 + AVWAP + gap + eski tepe + haftalık EMA) ve hissenin ortalamalara temiz tepki vermesi. [11 May 2026]
- Günlük ve haftalık EMA'ların birbirine sıkışması trend başlangıcı işareti (TSLA Mayıs 2026). [8 May 2026]
- Destekte alımı doğrulayan tepki: hızlı V dönüş ve 9'un çabuk geri alınması; destekte oyalanma zayıflık. [13 Mar 2026]
- "Handshake" örneği (ASTS, 1 Ekim 2025): 3 aylık taban üstü gap → aynı gün AVWAP + önceki tepeye geri dönüş → 5 dk kırılımı, stop <%2. [25 Kas 2025]
- Zayıf-kararsız piyasada pullback'i saatlik EMA'dan değil, aşağı gap / sabah flush'ında günlük-haftalık seviyeden al (siber, 26 Ağustos 2026 dersi). [26 Ağu 2026]
- En iyi düşük riskli long girişleri güçlü sektörde, piyasanın aşağı gap yaptığı gün gelir; bu hâlde de IWM/SPY'nin 21 EMA üstünde olmasını arar. [24 Ağu 2026]
- Trend başlangıcı sırası (CBRS, 7 Ağustos 2026): göreceli güç → 9/21 geri alımı → 9'un 21'i kesmesi → yükselen 9/21'e ilk çekilme + endekslerin aynı anda desteği → 5 dk kırılım. [7 Ağu 2026]
- Liderde taşıma gerekçesi: piyasa düşerken yükselmesi. DELL (Mart 2026, ~36R) bu yüzden 21'e çekilmede satılmadı. [R]

### B. Pullback short (A'nın aynası)

- Zayıf isim, düşen 9/21 EMA'ya, dirençteki AVWAP'a, kapanmamış gap'e veya eski swing seviyesine sıçrıyor. [R]
- **Üçlü çakışma arıyor:** hisse, sektör ETF'si ve endeks aynı anda dirençteyse işlem çok daha elverişli. [R][K]
- EMA'lar ne kadar sıkışıksa reddedilme olasılığı o kadar yüksek. [Y] Yine de şart değil. [S]
- Zaten fazla düşmüş ismi kovalamıyor. [S] Gerekçesi yalnızca o işlem değil: kovalayarak kazanmak kötü bir alışkanlığı pekiştirir ve günlük seviyeyi bekleme sabrını bozar. [V4]
- Güçlü sektörü shortlamıyor, daha zayıf isimler dururken gereksiz buluyor. [V4]
- Zayıf sektörün içinde en güçlü ismi mi, en zayıfı mı shortlamak gerektiği konusunda emin değil; deneyimine göre isabet pek değişmiyor. [V4]

- Saatlik 9 EMA gibi alt zaman dilimi direncinden yapılan short'un isabeti daha düşük. Yine de girilecekse, fiyat günlük 9/21 EMA'ya sıçrarsa yeniden girmeye hazır olunmalı. [V2]

**Örnek, yarı iletken ETF'si, 28-29 Ekim 2026:** Üç gün art arda yukarı gap'le düşen EMA'lara geldi. Çarşamba denemeleri stop oldu, planı değiştirmedi. Perşembe ilk saati ekran başında değildi. Döndüğünde fiyat düşen saatlik 9 EMA'ya ve kapanmamış gap'e sıçramıştı, 15 dakikalık mumda short açtı. Cuma günü üçte birini eski dibin biraz altında kapattı. [V3]

**Örnek, SNDK, Ekim 2026:** %8.000'i aşan yükseliş, başarısız kırılım, ardından düşen 9 EMA'ya sıçrama. İlk giriş 5 Ekim, stop yaklaşık %1,7. 7 Ekim'de ekleme yaptı, zayıflıkta kapattı. [R]

- Temiz short'un sık başarısızlık nedeni: "yanlış sektörde yanlış hisse". CRWD düşen 9/21'e sıçradı ama sektör güçlüydü ve ret haftalık 9 EMA'nın üstündeydi, hisse yukarı kırıldı. [23 Eki 2026]
- Araç seçimi: hızlı satış bekleniyorsa UVXY (yükselen 9/21'e çekilmede), sıçramalı düşüşte ters endeks ETF'si. Kaldıraçlı ETF bileşik etkiyle avantajlı, likidite ve fiyat uygunsa. [23 Eki 2026]
- İsabet sıralaması: yalnız 21 EMA > yalnız 9 EMA. 9 EMA ancak 50 EMA, haftalık 9, gap veya eski seviye ile çakışıyorsa güçlü. [22 Eki 2026]
- Tuzak kalıbı: 9<21<50 EMA iken konsolidasyonsuz, geniş mumlu ani sıçrama EMA'ları aşar ve kırılım gibi görünür; çoğu zaman short fırsatıdır. [22 Eki 2026]
- Short için ideal sıçrama en az ~3 gün. 2 günlük sıçramada başlamasını kendi hatası sayıyor. [22 Eki 2026]
- Endeks kendi EMA'sında değilken (uzamışken) hisse 21 EMA'da olsa bile isabet düşük (PLTR örneği). Short için en az 3, tercihen 5 günlük endeks sıçraması istiyor. [19 Eki 2026]
- **İkinci deneme short'u:** parabolik yükseliş ve ilk çöküşten sonra hisse tekrar yukarı kırılmayı dener (kupa-kulp ya da VCP gibi görünür). Bu denemenin başarısız olup ilk alçalan tepeyi yapması en temiz short başlangıcı. Haftalıkta aranır: CSCO 2000, MSTR, COIN, altın, 2026 yarı iletkenleri. [12 Eki 2026]
- Gap'le aşağı açılışta ilk 15-30 dk zayıflığına girmez, saatlik 50 / 30 dk 9 EMA'ya sıçramayı bekler (SMH, 8 Ekim). [12 Eki 2026]
- İki borsada işlem gören isimde ana borsanın grafiğine bak (SK Hynix: Kore grafiği ABD'dekinden önce zayıfladı). [12 Eki 2026]
- Tetik olarak "başarısız kırılım": yukarı gap/itiş → dolmamış gap veya EMA'da duruş → açılıştan AVWAP'ın kaybı (DUST, altın, 9 Eylül). [10 Eyl 2026]
- Yalnız 9 EMA'ya sıçramada, 9 hâlâ 21'in çok üstündeyse isabet düşük; EMA'lar birbirine yaklaşmışken short daha iyi. [2 Eyl 2026]
- Short kapatma: sektör günlük/60 dk'da uzamış aşağı gap'ler yaparken zayıflığa **tamamı** kapatılabilir; aynı hissede sıçramada daha yüksek fiyattan yeniden short fırsatı çoğunlukla gelir. [28 Tem 2026]
- Yarı iletken short'u (23-28 Temmuz 2026): sektör ETF'si 50 EMA'yı kaybettikten sonraki **ilk** düşen EMA dönüşü. Sektör doğruysa hisse seçimi neredeyse önemsiz. [27 Tem 2026]
- Short önceliği: temiz düşüş trendi + düşen 9'a yukarı gap + 60 dk 50 çakışması; aylardır yatay hisse en sona. [27 Tem 2026]
- "Aldatıcı sıçrama" short'u: piyasadan **önce** tepe yapmış eski lider (LITE Temmuz 2026, OPEN Ocak 2026), 9<21<50 dizilimi, güçlü sıçrama eski satış bölgesine ulaşır. Gün içi göreceli güç yanıltıcıdır; en azından long alınmaz. [23 Tem 2026]
- **Atlanacak sıçramalar:** endeks/sektör ETF'si düşen 9'a henüz varmamışsa; haftalıkta trend yukarı ve yükselen 21'e ilk çekilmeyse; önceki gün dipten tepeye güçlü kapandıysa. Shortlanacaklar: endeks + sektör + hisse aynı gün düşen 9/21'de. [22 Tem 2026]
- Düşen 9 EMA short'u en düşük isabetli olan; 21 ve 50 daha iyi. [22 Tem 2026]
- Giriş zinciri örneği (SK Hynix, 14-15 Temmuz 2026): zayıf sektör → 50 EMA kaybından sonra ilk dönüş → günlük+haftalık 9 ve boş gap çakışması → 5 dk ivme kaybı → 1 dk'da açılış/tepe çapalı AVWAP'a dönüşte short. [15 Tem 2026]
- Endeks short aracı olarak kaldıraçlı long ETF'yi (SOXL) shortlamak: yatayda erime lehine, makas dar. Hızlı kâr, gün dibinde kapatma. [10 Haz 2026]
- Doruk sonrası short: uzun yükselişin ardından hacimli dev dönüş mumu + yatay sıkışma, sonra EMA kaybı (altın/gümüş 2026). Girişte 50/150'nin yaklaşmasını bekler; bazen bu yüzden kaçırır. [22 Nis 2026]
- Pullback short'ta kaçın: haftalık trendi güçlü yukarı olan hisse, piyasanın lider sektörü, endeksin 9'u geri aldığı gün. Hisse dirence yapışmamalı, hızla düşmeli. [14 Nis 2026]
- Parabolik tepe sonrası şablon: ilk çöküş → toparlanma/yatay → 9 EMA altında ilk kapanış → 9'a her sıçramada short; 9 üstünde kapanışta çık (1980 altın, Mart 2026 altın/gümüş). [12 Mar 2026]
- Şubat 2026'da en iyi çalışan short girişi: hissenin düşen 9/21/50 EMA veya AVWAP'a yukarı gap yapıp reddedilmesi. [27 Şub 2026]
- Endeks ve hisse aynı anda dirençte olmalı (senkron); yükseliş trendindeki lideri short'larken stop'u çabuk başa başa çek. [26 Şub 2026]
- Tek günlük tepkiye short < 3-4+ günlük bayrak/küçük taban sonrası EMA reddine short (isabet farkı). [15 Ara 2025]
- Haftalık EMA'dan uzak (aşağı uzamış) hissenin günlük 9'a sıçraması short edilmez; haftalık 9/21'e yaklaşan sıçrama tercih. [23 Ara 2026]
- Düşüşün evresi: patlayıcı yükselişten sonraki ilk kırılım yüksek inançlı short; haftalık 21 desteğine gelmiş ikinci bacakta short açma, yeni sıçrama ya da başarısız kırılım bekle (Temmuz / Ağustos 2026 karşılaştırması). [24 Ağu 2026]
- Short girişinde long'dan daha agresif: düşüşte taban kurulmaz, EMA'ya 1-2 günlük sıçrama yeter (17 Kasım 2025). [17 Kas 2025]
- İlk yayınlardan beri aynı tercih: 50 EMA kaybından sonra düşen 50'ye ilk sıçrama (13 Kasım 2025). [13 Kas 2025]
- Hissenin kendi grafiği kırılım gibi görünse de sektör düşen 50 EMA'ya ilk sıçramadaysa short tarafı üstün (SK Hynix, 23 Temmuz 2026). [R]

### C. Parabolik short (nadir)

**Örnek, altın ve gümüş, Ocak 2026** [R]
- Altın, haftalık 9 EMA'nın %17'den fazla üzerindeydi. Bu, normal ADR'sinin yaklaşık 10 katı.
- Art arda gap'ler, genişleyen mumlar, sıçrayan dolar hacmi.
- **Tetik:** yukarı gap sonrası gün içi AVWAP'tan reddedilme ve 1 dakikalık mumun kırılması.
- Yukarı gap'i shortlamayı, aşağı gap'i shortlamaya tercih ediyor.
- Tutan işlem yaklaşık üçüncü denemeydi. Öncekilerden birini başabaş kapattı.
- Gümüşte hedef günlük 21 EMA'ydı.
- Tek başına ~%70 yükseliş parabolik short için yetmez; hacim genişlemesi ve saatlik/günlük uzama gerekir. [25 Ağu 2026]
- Parabolik tepeden sonraki ikinci fırsat: haftalar-aylar süren yatay testere ve haftalık EMA'ların geri alınmasının ardından 9/21'in kaybı (altın 1980 ve 2011; 2026'da Eylül-Ekim short'u bu fikrin devamı). [21 Ağu 2026]
- CAR (Nisan 2026): parabolik short'ta teyit = seri kırmızı açılışlardan sonra ilk yukarı gap + 5 dk'da >100 M $ hacim. Yön doğruydu ama üç deneme stop/yanlış tuşla bitti; devre kesmeler stop emrini işlevsiz bırakabilir, boyut küçük tutulmalı. [21 Nis 2026]
- Parabolik zirvede short'u kaçıran için ikinci şans: haftalar sonra gelen alçak tepe / 9 altı kapanış. [13 Şub 2026]
- Parabolik sonrası hedef: haftalık 50 EMA. İncelediği örneklerin çoğu oraya döndü. [11 Şub 2026]
- Ocak 2026 altın/gümüş: haftalık 50 EMA'dan %30-50 uzama + dev hacim + ilk sahte kırılımlar; giriş 29 Ocak'ta açılış aralığı kırılımı / VWAP yeniden testi. [30 Oca 2026]
- Ekim 2025 altın madencileri (DUST): bir ay beklenen parabolik; ilk stop'tan sonra aynı gün ikinci giriş, ~8 gün taşındı. [25 Kas 2025]
- **Parabolik sonrası sahte kırılım (UTAD):** ilk çöküşten sonra fiyat 9/21 üstüne çıkıp sıkışır, yeni kırılım tutmaz. Short açmayan da long'dan uzak durmalı. Örnekler: altın 1980, BTC 2013, TSLA Şubat 2020, MSTR 2024, SNDK 2026. [R]

### D. Ortalamaya dönüş long'u (karşı trend)

- Panik satışı gerekiyor, örneğin haftalık 21 EMA'ya sert bir düşüş. [S]
- Short gibi yönetiyor: en fazla 21 EMA'ya sıçrama bekliyor ve güce satıyor, kırılım teyidi beklemiyor. [K]
- Her zaman çalışmıyor: 5 Kasım 2026'da QQQ yaklaşık %6 düştüğü gün denemelerinin hepsi başarısız oldu. [K]
- **3x ETF ayrıntısı:** Dayanak %8 düşüp aynı gün başabaşa dönerse dipten kazanç %8,7, 3x ETF'de ise %31,6 olur; yani 3 kattan fazla. Ertesi gün aşağı gap gelirse kayıp da aynı ölçüde büyür. [R]
- Ortalamaya dönüş alımı ölçütü: yarı iletkende %7-8, QQQ'da %3+ gün içi düşüş, tercihen art arda ikinci aşağı gap. [28 Tem 2026]
- Ortalamaya dönüş: yalnız destekleri tek dev mumla kıran panik düşüşte; düzenli/yavaş düşüşte alınmaz. [15 Tem 2026]
- Parabolik düşüşte long için ivmelenme şart: 1/5 dk'da hacimli, %5-10'luk son flush. Flush yoksa işlem yok (CAR, 23 Nisan 2026). [23 Nis 2026]
- Düşüşte dönüş long'u seçimi: en güçlü sektör → içindeki en güçlü hisse (CRWD), destek + 1 dk kırılım; kaçarsa 1 dk'da yükselen 9'a çekilme. [4 Kas 2026]
- 25 Kasım 2026 örneği, üst üste gerekçe: önceki dip + dipten çapalı AVWAP + boş gap dolumu + sektör haftalık 150 EMA + IWM göreceli gücü; tetik, sahte kırılım sonrası 1 dk mumun 9 EMA üstü kapanışı; satış düşen 21 / boş gap'te, güce. [30 Kas 2026]
- Parabolik long'un üç şartı: alt zaman diliminde dikleşen eğim + genişleyen kırmızı mumlar + hacim artışı. Üçü yoksa bekle (29 Temmuz 2026). [29 Tem 2026]
- 25 Kasım 2026: plan 21 EMA iken 9 civarında erken sattı, fiyat 21'e gitti. Kaldıraçlı ETF avantajı yalnız ~%5'ten büyük gap'te anlamlı. [R]

## 6. Giriş

| Adım | Ne yapıyor |
|---|---|
| 1. Bağlam | Haftalık ve günlük grafikte seviye. Çelişki varsa üst zaman dilimi belirleyici [S] |
| 2. Bekleme | Fiyat seviyeye gelir. Seviyeye değdi diye değil, alt zaman diliminde kırılım gelince giriyor [S] |
| 3. Tetik | 1/5/15 dk açılış aralığı kırılımı, önceki mumun tepesinin aşılması, VWAP/AVWAP geri alımı veya reddi, dip altına sarkıp dönüş |
| 4. Emir | Çoğunlukla piyasa emri [S] |

- **Zaman:** Çoğunlukla ilk 1-2 saat. [S]
- **Hacim:** Girişte bakmıyor. [K][V1][V2] Parabolik short ve long'larda önemsiyor. [R][V2]
- **AVWAP çapası:** Swing noktaları, bilanço, halka arz, büyük gap. Tek çizgi değil, bölge olarak görüyor. Günlük grafik öncelikli. [S]
- **Kaçırırsa:** 1 dakikalıkta 9 EMA üstünde kapanış veya yeni bir geri çekilme bekliyor. [S]
- Gün içi tetiğin iyileştirilmiş hali: 5 dk kırılımı tek başına değil, 5 dk 9 EMA altında kapanış ve ardından düşen 9'a sıçrayıp kırılma. EMA'lar tüm zaman dilimlerinde aynı yöne eğimli olmalı. [22 Eki 2026]
- Fiyat günün dibinden %3-5 uzaklaşmışsa işlem yok. [21 Eyl 2026]
- Dip altına sarkıp dönüş alımında seviyenin geri alınmasını beklemez, alt zaman diliminde (1/5/15 dk) dönüş mumunu alır. [8 Eyl 2026]
- Açılış aralığı kırılımı yalnız 1 dk aralığı dar (<%1,5) ise; %4-5 aralıklı ilk mumu almak en zoru. [3 Eyl 2026]
- Açılışın yeri: aynı üst dirence sahip iki hisseden, yükselen EMA'lara **aşağı** gap yapan alınır, düşen 50 EMA'ya **yukarı** gap yapan alınmaz (RKLB / INTC, 12-13 Ağustos). [13 Ağu 2026]
- 2024'ten beri açılış sonrası silkeleme arttığı için açılış aralığı kırılımından silkelenme/pullback girişine geçmiş. [10 Ağu 2026]
- Kırılımı alıp almama kararı mum kapanmadan önce verilir; atlandıysa sonradan kovalanmaz. [6 Ağu 2026]
- Kırılımdan silkelenme/pullback'e geçişin kökeni: 2023-24 kayıp incelemesinde hisselerin önce stop edip sonra gitmesi çok sık çıktı. [24 Tem 2026]
- Emir türü: girişte çoğunlukla piyasa emri, stop her zaman stop-market; stop girişten hemen sonra konur. [14 Tem 2026]
- Endeks dirençte açılıyorsa short ilk 15-30 dk'da; endeks zayıf/aşağı açılıyorsa önce sıçrama beklenir. [14 Tem 2026]
- Endeks aşağı gap yapıp destekte açılınca 1 dk açılış aralığı kırılımı daha iyi çalışıyor (23 Haziran 2026'da kendi taramasında çoğunluk; tek günlük gözlem). [23 Haz 2026]
- AVWAP çapaları: uzun tabanın tepesi, son küçük tabanın tepesi, son yükselişin dibi. İki tepe AVWAP'ının da üstünde olmak iki aşamalı doğrulama. [5 May 2026]
- Karar mumunun **kapanışını** bekle: gün içinde çirkin görünen mum, EMA üstünde kapanınca silkelenme olur. [8 Nis 2026]
- AVWAP'ın işlevi konduğu yere değil fiyatın konumuna bağlı: fiyat altındaysa hepsi direnç. [12 Mar 2026]
- EP yalnız **açılışta** ≥%5 gap olan hissedir. Giriş 1 dk/açılış kırılımı değil, ilk itişten sonraki çekilmenin 5 dk kırılımı. [4 Mar 2026]
- Tabanın sağ tarafı yeterince uzun olmalı ve bayrak tabanın üst bölgesinde oluşmalı; kısa sağ taraf + AVWAP'a gap = atla, ilk çekilmeyi bekle. [9 Oca 2026]
- EP'de hissenin kendi geçmişine bak: önceki gap'lerden sonra devam etmiyorsa atla (MDB örneği). [2 Ara 2025]
- Kaldıraçlı ETF'te kurulum dayanak grafikte, stop ETF grafiğinde. [3 Kas 2026]
- Yukarı gap'te long yalnız fiyat hâlâ EMA'lara yakınsa (sıkışık EMA'ların hemen üstünde); uzaksa olağan çekilme stop eder. [17 Eyl 2026]
- Zaman dilimi zinciri: günlük 9 kaybını önceden yakalamak için 60 dk 9 altı kapanış → 15 dk EMA kesişmesi → düşen 15 dk 50 EMA/AVWAP'a ilk sıçrama (SpaceX, 11 Eylül 2026). Daha agresif; risk ~%0,15. [11 Eyl 2026]
- Gecikmeli veriye dikkat: SK Hynix'in Kore grafiği TradingView'da 20 dk gecikmeliydi, en iyi giriş bu yüzden kaçtı. [29 Tem 2026]

## 7. Stop

- Tipik olarak %1-1,5, nadiren %2-3'ün üzerinde. [Ü, röportaj alıntısı]
- **Long:** giriş mumunun dibi veya günün dibi.
- **Short:** günün tepesi, bazen yaklaşık %0,5 üstü. [S]
- Eski üst sınır: ADR'nin yarısından geniş olmasın. [Y]
- Çok dar stop'ta, örneğin %0,5'te, stop olmaktan çekinmiyor çünkü riski zaten %0,1-0,2'ye iniyor. [V1]
- Stop emrini girişten ayrı giriyor, hızlı tuş kullanmıyor. [V3] Bunun bedeli için bölüm 10'daki DRAM örneğine bakın.
- **Fiziksel stop emri kullanıyor.** İlk yıllarda stop'a uymamak kayıplarını büyütmüş. [S]
- **Gap riskini stop çözmez.** 2021'de stop emri koymadan tuttuğu Çinli drone hissesi EHang bir günde yaklaşık %60 düşmüş. O günden beri Çin hissesi işlemiyor; gelişen piyasalarda gecelik gap riskine özellikle dikkat çekiyor. [V4]
- **Endekse göre çıkış:** Bazı short ve volatilite pozisyonlarında stop'un yanında koşullu çıkış da kullanıyor. Örnek: QQQ saatlik 21 EMA'nın üzerinde kapatırsa UVXY'den çıkmak. [V4]
- **Yeniden giriş:** Sabit bir sınır yok, her deneme ayrı bir işlem. Denemeleri günlük seviyeler sınırlıyor. [S]
- Başabaşa çekme kuralı piyasaya göre değişiyor, short'ta genellikle yapmıyor. [S]
- Aynı gün içinde çok sayıda yeniden girişi (SNDK'da 4) olumsuz örnek sayıyor; çare yalnız günlük seviyelerden işlem. Günün geç saatinde gap riski nedeniyle yeniden girmez. [23 Eki 2026]
- Stop'un ötesinde gap: ~%95 açılışta hemen çıkar. Hisse olumlu dönerse 1 dk açılış aralığı kırılımında yeniden alır, stop'u esnetmez. [20 Eki 2026]
- Başabaşa çekme iki etkene bağlı: piyasanın evresi (yeni trendin başıysa çekme) ve kendi öz sermaye eğrisi (düşüşteyse çek, iyi gidiyorsa geniş bırak). [12 Eki 2026]
- Stop'u günün tepesi yerine daha dar koymak bazen gecelik gap kazancını kaçırtıyor (14 Eylül örneği); bilinçli kabul ettiği bedel. [14 Eyl 2026]
- Uzatılmış seans girişinde stop-limit, açılıştan sonra normal seans stop'una çevirme; mesafe giriş veya önceki mumun ucu. [10 Eyl 2026]
- Stop'u daraltmanın mantığı: iyi girişler zaten %1-1,5'ten fazla geri gelmiyor; artan R, düşen isabeti fazlasıyla karşılıyor. Kendisi de bunun veri değil deneyim olduğunu söylüyor. [13 Ağu 2026]
- Stop'u sıkmak giriş becerisinden sonra gelir: yıllar içinde %7 → %1-2. Uzamış hissede (gün içi +%10) dar stop zaten mümkün değildir. [21 May 2026]
- İstisna: gap ile stop'un dibinde açılan güçlü hissede ilk 30 dk beklenebilir, ama en kötü kayıp önceden sınırlanır (~2,5R). [14 Nis 2026]
- Stop'u günün dibinden/mum dibinden daha dara çekmek silkelenme sebebi (FSLY, 7 Nisan 2026). [7 Nis 2026]
- Stop için üst üste binen mum: 5 dk mumu aynı zamanda 15 ve 30 dk'nın ilk mumuysa tepesi/dibi daha güvenilir. [21 Eki 2026]
- Girişi kendi ölçütüne göre kötüyse, şans eseri kârdayken de çık (AMD short, 2 Mart 2026). [3 Mar 2026]
- Başa baş kuralı: 9 EMA giriş fiyatının üstüne geçince stop başa başa (genelde ertesi gün, zamanın ~%90'ı); destekteyse bekletilebilir. [11 Şub 2026]
- Bağlantılı pozisyonlardan biri stop olunca diğerini de gözden geçir: gümüş stop olunca altın short'unu kapattı (17 Eylül 2026). [17 Eyl 2026]
- Aynı gün aynı hissede art arda stop = giriş kovalanmış; haftalara yayılmış stop'lar ise yeni geçerli girişe engel değil. [11 Eyl 2026]
- Başa başa çekme yıl içinde değişti: Şubat 2026'da 9 EMA girişi geçince çekiyordu (~%90), Ağustos 2026'da "nadiren". [7 Ağu 2026]
- Çok dar stop'un bedeli: USAR'da 1 dk mum dibi (~%1) stop oldu, hisse aynı gün ~%12 yükseldi; %2 daha uygun olabilirdi (21 Ocak 2026). [21 Oca 2026]
- Kasım 2025: long stop'u ~%80 günün dibi, mum uzaksa 5 dk mumunun dibi. [13 Kas 2025]

## 8. Risk ve pozisyon boyutu

> **Pozisyon % = işlem başına risk % ÷ stop mesafesi %**

| Risk | Stop | Pozisyon |
|---|---|---|
| %0,3 | %1,0 | %30 |
| %0,3 | %1,5 | %20 |
| %0,3 | %3,0 | %10 |
| %0,5 | %1,5 | %33 |

> **Dikkat:** Dar stop'ta formülü tam riskle uygulamıyor. Stop %1 civarındayken riski %0,2-0,25'e indiriyor, yani pozisyon %30 değil **%20-25** oluyor. [V1]

- **Standart risk:** 2025'te %0,5, 2026'da kademeli olarak **%0,3**. Yeniden başlasa da %0,3 önerirdi. [R][S]
- **İstisna:** Ocak'taki altın ve gümüş short'larında her biri %1. Altında stop %0,5'ten dar olduğu için pozisyon hesabın %100'ünü aştı. Gerekçesi altının yavaş hareketi ve düşük gap riskiydi. [R]
- **Tek isim sınırı:** Genelde %35. [Y][Ü] Çok dar stop'ta bile gap riski nedeniyle %25 civarında kalabiliyor. [S]
- **Pozisyon sayısı:** Uygun piyasada genelde 5-8, en fazla yaklaşık 15. [R]
- **Kaldıraç:** Yaklaşık %250 long'a çıktığını kendisi söylüyor. [R] Üçüncü taraf hesapları %350'ye kadar gidiyor. [Ü] **Yüksek marjini başkalarına önermiyor.** [R]
- Short ve long aynı formülle boyutlanıyor. [R]

**2026'da eklediği iki kural** [R]
1. **Boyutu hesaptan yavaş büyüt.** Hesap ikiye katlanınca riski hemen ikiye katlama. Verdiği örnek: ay %50 kârla kapandıysa risk tutarını en fazla %25 kadar artır. [V3] Ona göre en büyük düşüşler en büyük kazançlardan sonra gelir.
2. **İyi dönemden sonra para çek.** Kasıtlı bir "yapay düşüş" yaratıp rehaveti kırmak için.

- Hesap çok büyürse girişi yarım pozisyonlara (~%0,1 risk) bölmeyi ve çeşitlendirmeyi düşünüyor. [23 Eki 2026]
- %0,5 stop'ta bile pozisyon ~%20-25 kalır, işlem riski %0,1-0,15'e iner; gerekçe gap riski. Küçük hesapta büyük boyut önermiyor. [22 Eki 2026]
- Boyutu kârdan önceki hesap büyüklüğüyle hesaplıyor (10K → 13K olduysa hâlâ 10K tabanı). Yüzdeler her zaman öz sermayeye göre, marj gücüne göre değil. [20 Eki 2026]
- Ekim 2026 altın/gümüş short'ları her biri hesabın %100'ünden büyük, işlem riski ~%0,5. (Röportajda Ocak için %1 demişti.) [20 Eki 2026]
- Küçük şirketlerde gap riski payı olarak boyutu %10-20 küçültüyor. [19 Eki 2026]
- Yüksek ADR'li, küçük piyasa değerli isimde stop %2'nin üzerine çıkabilir, karşılığında boyut belirgin küçülür. [13 Eki 2026]
- Yeniden girişte boyutu sabit tutuyor, stop daraldıkça risk düşüyor (MSTR: ~%22-23 pozisyon, ~%0,15 risk). [21 Eyl 2026]
- Eylül 2026'da gümüş short'u ~%35-40, altın bunun iki katından fazla. Büyük boyutun şartları: yavaş hareket, bilanço yok, düşük gap riski, girişten hemen sonra lehte gidiş. [15 Eyl 2026]
- Düşüşteyken (~%20) aynı temadan üç isim yerine birini seçiyor: en likit ve en zayıf kapanan. [10 Eyl 2026]
- Canlıda hesap yapmamak için %1 ve %1,5 stop'a göre iki hazır pozisyon büyüklüğü tutuyor, aradakini orantılıyor. [3 Eyl 2026]
- Çalışan pozisyonu kapatıp yeni işleme yer açmayı sevmiyor; alım gücünü iyi girişler için önceden ayır. [2 Eyl 2026]
- Kademeli yüklenmeyi artık az kullanıyor; düşüşü işlem başına düşük risk ve dar stop'la sınırlıyor. [31 Ağu 2026]
- 2026'da olağan pozisyonların en büyüğü ~%26-27 (SNDK, SK Hynix); ortalama %20-25. [28 Ağu 2026]
- Çok dar stop'un yararı: %0,1-0,15'lik kayıplarla aynı fikri 3+ kez deneyebilmek (SpaceX). [27 Ağu 2026]
- Hedef: tepeden düşüşü %20 altında tutmak. Ağustos 2026'da ~%20-25 oldu. [21 Ağu 2026]
- Ağustos 2026 ortası yük ~%315; 10'dan fazla pozisyon. "Pozisyon sayısı önemsiz" görüşünün hemen ardından tepeden ~%20-25 düşüş geldi. [12 Ağu 2026]
- Aynı temadan tek büyük pozisyon yerine 3-4 normal pozisyon: hisseye özgü risk dağılır, hangisinin kazanacağı baştan bilinmez. [3 Ağu 2026]
- Riski %0,3'e indirme nedeni: düşük isabet + çok dar stop'la art arda kayıpların psikolojik yükü. Kâr tamponu varken girişte agresifleşir, ekside teyit (5 dk kırılımı) bekler. [27 Tem 2026]
- Bir günde yön değiştirme örneği: 22-23 Temmuz 2026, 5-6 long'dan 6-7 short'a. Kendisi "tehlikeli, kopyalamayın" diyor. [24 Tem 2026]
- Boyut formülü: (hesap × risk %) ÷ stop %. %0,3 riskle %1 stop → %30, %1,5 stop → %20 pozisyon. Gap'te gerçekleşen kayıp tipik ~2R. [14 Tem 2026]
- Teyitsiz (9/21 altında) erken girişte riski %0,1-0,15'e düşürür. [26 Haz 2026]
- Hesap büyüdükçe kademeli giriş denemesi (Haziran 2026, ENPH): haftalık çekilme / günlük çekilme / kırılım, her parça %0,1 risk. [25 Haz 2026]
- Kabul ettiği en kötü senaryo: tam yüklüyken bütün stop'lar aynı gün gelirse ~%25 düşüş (Haziran 2026). [24 Haz 2026]
- Boyut büyütme: gerçekleşmemiş kârın yalnız yarısı hesaba katılır; büyüme sırasında boyut hesaptan yavaş artar. [22 Haz 2026]
- Kademeli yüklenme (progressive exposure) uzun tabandan çıkışta uygun; V tipi dönüşte geç bırakır. Haziran 2026: başarısız aşağı kırılımdan sonra 2 günde %50 short'tan ~%250 long'a. [12 Haz 2026]
- Aynı trend içinde hesap büyürken riski geciktirerek artır (hesap 2 katına çıktığında risk ~1,5 kat). Tüm pozisyonlar kapanınca risk o günkü hesabın yüzdesine döner. [2 Haz 2026]
- Alım gücünün sonuna kadar dolması çoğunlukla hareketin sonuna yakın olur: uyarı say. [26 May 2026]
- Düşüşte ya da kayıp serisinde işlem başı risk **asla artırılmaz** (2024'teki en büyük hatası). [26 May 2026]
- Mevcut pozisyona ekleme yapmaz: ilk boyut %25-30, ekleme ortalama maliyeti yükseltip karar bozuyor. [20 May 2026]
- Boyut istisnası (~%5): inancı çok yüksekse işlem riski %1-1,5'e çıkar (Ocak 2026 altın/gümüş short). [11 May 2026]
- Risk indirimi %0,5 → ~%0,3'ün kaynağı: Aralık 2025'teki %26 düşüş; Ocak 2026'da %0,2-0,3 ve yalnız en dar girişlerle yeniden başladı. [8 May 2026]
- Düşüş eşikleri: tek gün/dönem −%5 olağan; −%10 civarında işlem riskini %0,3'ün altına indirir. [7 Nis 2026]
- Küçük hesapta (<10K $) %1-2 risk ve az, seçkin işlem kabul edilebilir; hesap büyüdükçe %0,5 → %0,3. [6 Nis 2026]
- Günlük yeni işlem kaybı için zihinsel sınır ~%3; mevcut pozisyonların gerçekleşmemiş kaybı buna dahil değil. [2 Mar 2026]
- Şubat 2026'da kendi ağzından: risk 2025'teki %0,5'ten ~%0,3'e indirildi; gerekçe çok sayıda giriş, kayıp serisinde düşüş ve zihinsel sermaye kontrolü. [18 Şub 2026]
- Uzun tatil öncesi pozisyon büyütülmez (kapalı günde çıkış yok). [13 Şub 2026]
- Teyit gelmeden (mum kırılmadan) giriş yapılırsa normal riskin yarısı. [5 Şub 2026]
- İstisna: çok yüksek inançlı altın/gümüş short'unda işlem riski %0,5'in üstüne çıktı (Ocak 2026). [30 Oca 2026]
- Risk indirimi zinciri: 2025 %0,5 → Ocak 2026 hedef %0,3-0,4 → Şubat 2026 ~%0,3. [7 Oca 2026]
- <2 milyar $ piyasa değerinde boyutu küçült, kârı erken al (−%30-70 gap riski). [15 Ara 2025]
- İyi aydan sonra pozisyonu hesap büyümesinden yavaş büyütür; kötü günde "deneme" riski ~%0,02'ye iner (3 Kasım 2026). [3 Kas 2026]
- Sabit boyut gerekçesi: düşüş ~%15'i aşmadıkça boyutu değiştirmemek; küçük boyut iyi piyasada alım gücünü de korur. [7 Ağu 2026]
- Kasım 2025'te kademeli geçiş: 14 Kasım'da "ortalama ~%0,5, sıkça daha az", 17 Kasım'da "her işlemde <%0,3". [17 Kas 2025]
- 12 Kasım 2025 (ilk yayın): "ortalama %0,5, şu sıra %0,3-0,4". Risk indirimi Aralık düşüşünden önce başlamış, düşüşten sonra kalıcı olmuş. [12 Kas 2025]

## 9. Çıkış

| Durum | Yöntem |
|---|---|
| Long, trend sürüyor | 9 EMA ile takip, daha sakin trendde 21 EMA. Stop'u grafikteki seviyelere yükseltiyor |
| Long, fiyat veya endeks aşırı uzamış | Güce satıyor, bazen tamamını. Long çıkışlarının yaklaşık yarısı böyle [V3] |
| Long, rallinin geç aşamasında girilmiş | Daha erken ve daha çok güce satıyor |
| Short | Zayıflıkta kapatıyor, dönüşü beklemiyor. Sektör ETF'si ve endeksin destek seviyelerini rehber alıyor |
| Karşı trend long | 9/21 EMA'ya sıçramada güce satıyor |

**Neden güce satıyor?** Daha fazla yükselişten vazgeçip düşüşü sınırlamayı seçiyor. Düşüş yaşadığında intikam işlemine ve aşırı işleme yatkın olduğunu söylüyor. [V2][V3] Beş long'u varsa üçünü satıp en güçlü ikisini taşımak gibi karma bir yöntem deniyor. [V2]

**Short'u ne zaman uzun taşımalı?** Endeks haftalık 50 EMA'nın üzerindeyken hızlı kapatmayı tercih ediyor, çünkü sıçramalar sert olabiliyor. Uzun taşımaya en uygun zaman, endeksin 50 EMA'nın altında olduğu dönem. [V3]

**Kısmi satış konusunda kaynaklar farklı, çünkü yöntemi değişmiş:**
- 2024-2025: +3R civarında %10-15 satış. [Y][Ü]
- Mayıs 2026: artık nadiren kısmi satış yaptığını ve bunun bir kuralı olmadığını söylüyor. [Ü, yayın alıntısı]
- Kasım 2026: SNDK short'unda ilk gün %15, kalanı sonra. [K]
- Short kapatma seviyeleri örneği: IWM haftalık 50 EMA, yarı iletkenler haftalık 21 EMA. Haftalık yapısı da bozulmuş isim (haftalık 9<21) daha uzun taşınabilir. [19 Eki 2026]
- Dipte kapatılamayan short için yedek kural: ilk 60 dk mumun 9 EMA üstünde kapanışında yarısını kapat, kalanını son büyük kırmızı mumun tepesi aşılana kadar tut. [13 Eki 2026]
- Short yükünü azaltma tetiği: QQQ'nun 9, 21 ve gap seviyesi üstünde güçlü kapanışı. [3 Eyl 2026]
- Yarışan iki eğilim: parabolik işlemler 1-3 günde kapatılır, normal kazananlarda oturulur. [28 Ağu 2026]
- Duygusal satış göstergesi: pozisyonunla övünmek/paylaşmak istiyorsan bir kısmını sat. Uzun yükseliş sonrası hacimli genişleme mumunda daha çok, tabandan ilk kırılım gününde daha az satar. [27 Ağu 2026]
- EMA takibini kapanışa göre değil emirle yapıyor: stop'u günlük 21'in karşılığı olan 60 dk 150 EMA'nın biraz altına veya EMA'nın altındaki yakın bir mum dibine koyar. [17 Ağu 2026]
- Pozisyonu en uzun taşıma zamanı: endeks düzeltmeden yeni çıkarken (Ağustos 2026 denemesi; birkaç gün sonra yarı iletken düşüşüyle geri verdi). [17 Ağu 2026]
- Ağustos 2026: kısmi satış nadir, tam pozisyonu 2-3 hafta taşıma hedefi. Eylül-Kasım'da yeniden kademeli güce satışa döndü. [5 Ağu 2026]
- EMA seçimi oynaklığa göre: piyasa zayıf/oynakken lideri 9 yerine günlük 21 ile takip (DELL, Mart 2026, 15R+). [28 Tem 2026]
- Hisse günlük 9'un ~%17 üstüne uzadıysa kapanışı beklemeden güce satış veya 60 dk 9 ile takip (Kullamägi'nin BOIL tavsiyesi). [24 Tem 2026]
- Liderin 9 EMA'dan **hemen ve güçlü** sıçramaması çıkış nedenidir (GLW, 1 Temmuz 2026 → bütün yarı iletken pozisyonları satıldı). [2 Tem 2026]
- Haziran 2026 sonu özeleştirisi: hacim patlamalı tepede (MU günlük ~100 milyar $) bir kısmı güce satılmalıydı. [2 Tem 2026]
- Ne kadar tutulacağı girişin yerine bağlı: günlük 50 EMA'dan alınan pullback tam taşınır, 9 EMA'dan veya tepeye yakın alınanda daha erken/daha çok güce satış. [26 Haz 2026]
- Bilançoya taşıma ölçütü örneği: kapanışta stop'a yaklaşık %8 tampon (MU, Haziran 2026). Daha az kalsaydı satacaktı. [25 Haz 2026]
- Düzeltme başında satış sırası: açılış sıçramasında önce en zayıflar, liderler 9 EMA ile takip. [4 Haz 2026]
- Çok hızlı hareketlerde 9 EMA altı kapanışı beklemek ~%20 geri verdirebilir; kaldıraçlı portföyde güce satıp kırılımda yeniden alır (RGTI Ekim 2025 örneği). [1 Haz 2026]
- Mayıs 2026 ortası dersi: rallide hiç güce satmayınca çekilmede hem kâr hem iyi girişler gitti. Karar: önce bir kısmını güce sat, kalanı çekilme boyunca tut. (Ağustos'ta yeniden tam pozisyona döndü, Eylül sonrası tekrar güce satış: yaklaşım yıl içinde salındı.) [20 May 2026]
- Güce satış miktarı hesabın durumuna bağlı: yılda büyük tampon varsa geri vermeyi göze alır, düşüşteyken kârı daha çabuk alır. [12 May 2026]
- Uzun tabandan yeni çıkan hissede büyük tut; zaten ~%60 gitmiş hissede bayraktan alındıysa güce daha çok sat. Aşağı gap'in doldurulma bölgesi doğal satış yeri. [8 May 2026]
- Bilançoya taşıma için stop üstünde ~%5 tampon; küçük şirketlerde ~%10 ya da kısmi satış. [5 May 2026]
- Küçük piyasa değerli hisselerde zayıflığı bekleme, güce sat: 9 altı kapanışa kadar ~%20 geri verilebiliyor. [29 Nis 2026]
- Yeni fikre para açmak için çalışan pozisyonu satma: deneyimine göre çoğunlukla eskisi gider, yenisi stop olur. [23 Nis 2026]
- Uzun tabandan çıkan liderde haftalık yönetim: stop önceki haftanın dibi/haftalık 9 altı, haftalık 9 yükseldikçe yukarı çekilir (DELL 2026). [6 Nis 2026]
- Stop'a gelmeden "güçlü görünüyor" diye kapatılan PLTR short'u (Şubat 2026) ~7R kaçırttı: çıkışı plana bağla. [5 Şub 2026]
- Ocak 2026: kırpma eşiği +3-5R; daha erken kırpmak büyük kazananı öldürür. [20 Oca 2026]
- Short'ta kısmi kapatma yeri: endeks günlük 50, sektör haftalık 50 EMA'ya geldiğinde (4 Kasım 2026'da kaçırdığını söyledi). [4 Kas 2026]
- İlk dakikalarda +3R: kısmi satma, daha uzun tutma işareti. [3 Kas 2026]
- Kârı geri verme teşhisi: her işlem başa dönüyorsa girişi, sattıktan sonra trend sürüyorsa plan dışı satışı düzelt. [18 Ağu 2026]
- Altın/gümüş short'unda (21 Ocak 2026) önceden hedef koydu: ilk kısım günlük 21 EMA, kalanı 50 EMA. [21 Oca 2026]
- Kasım 2025'te short'u pozisyon pozisyon, zayıflığa ve 2-3 günde kapatıyordu; long'u 9 EMA ile izliyordu. [14 Kas 2025]
- Yükselişin başında alınan daha uzun taşınır, ortasında/sonunda alınan daha çok güce satılır; pozisyon boyutu değişmez. [R]
- Short'u kapatırken hisseye değil, sektör ETF'si ve QQQ'nun destek seviyelerine bakar. [R]

## 10. Kendi saydığı hatalar

1. **ARM'dan erken çıkış (Mayıs 2026):** İyi bir girişi, stop'u çalışmadan ertesi gün endeks korkusuyla sattı ve büyük hareketi kaçırdı. [R]
2. **Ağustos 2026 FOMO'su:** Parabolik hareketin ardından gelen sıçramada yaklaşık 15 long taşıyordu, aşağı gap'le kârlarını geri verdi. [R]
3. **İyi dönem sonrası gevşeme:** Vasat girişler, kovalama, stop'u oynatma. [R]
4. **Aralık 2025:** Aşırı işlem, long ve short arasında gidip gelme.

5. **DRAM emir hatası (28 Ekim 2026):** Short'unu kapatacak alış stop'u yerine satış emri girmiş. Fiyat stop seviyesine gelince pozisyon kapanmadı, ikiye katlandı ve stopsuz kaldı. Ertesi gün aşağı gap geldiği için kazandı. Kendisi bunu şans ve "çok tehlikeli" diye anlatıyor; ters yönde gap gelseydi diğer short'larla birlikte yaklaşık %5 kaybedebilirdi. [V3]
6. **Kovalama:** Girişten hemen sonra pişman olmasının çoğu zaman kötü girişten, yani kovalamadan kaynaklandığını söylüyor. Çözümü geri çekilmeyi beklemek. [V1]

**Çözemediğini söylediği sorun:** Bir gün yukarı bir gün aşağı giden dalgalı piyasa. Öz sermaye eğrisi alçalan tepe ve dip yapınca daha az ve daha küçük işlem yapıyor. SpaceX short'unda Ağustos sonundan beri yaklaşık 10 ardışık stop yaşamış. [V1]

**Zihinsel çerçeve:** Her işleme stop olacağını varsayarak giriyor. [R] Kayıp serisinde bir iki gün ara verip küçük boyutla dönüyor, riski asla artırmıyor. [S] Excel'de işlem günlüğü tutuyor. [S]

- Öğrenme önceliği: zayıf yönler (B/C oyunu) güçlü yönlerden önce. En çok yayın yaptığı testere dönemleri en kötü işlediği dönemler. [23 Eki 2026]
- Kayıp serisinde boyut büyütme alışkanlığını, o kayıpları "normal boyutla" yeniden hesaplayıp farkı görerek bırakmış. [20 Eki 2026]
- Erken olmak avantaj değil: küçük kayıplar sermayeyi ve güveni tüketir, asıl fırsatta küçük girilir ya da kaçırılır. [12 Eki 2026]
- Düşüş döngüsü: öz sermaye tepesi → gevşeme → kötü piyasada boyut büyüterek intikam işlemi → %15 düşüşün %30 olması. Büyük kazananları kayıp serisi içinde gelmiyor; aynı gün 3 kayıptan sonra büyük kazanan çok nadir. [16 Eyl 2026]
- Kötü dönemde önceden ilan edilmiş "işlem yok" günü koyuyor ve o gün mükemmel kurulum gelse de bozmuyor. [8 Eyl 2026]
- Vasat işlemlerin kaynağı alt zaman dilimi seviyeleri; en azından günlük seviye şartı koyarak azaltmaya karar verdi (Ağustos 2026). [21 Ağu 2026]
- Dönüş noktasını tam yakalama hırsı: 23 Temmuz'da art arda stop'lar alım gücünü bitirdi, asıl short'lar (MSTR, COIN, WOLF) kaçtı. [23 Tem 2026]
- Aralık 2025'teki %26 düşüşün nedenlerinden biri: shortlanabilir sıçramayla atlanacak sıçramayı ayıramamak. [22 Tem 2026]
- Yön yanlış çıkınca hemen ters yöne geçmek Aralık 2025'te iki taraftan testere yaptı; Temmuz 2026'da kuralı: yanılırsan önce kenarda dur. [13 Tem 2026]
- "Ayı hissetmeye başladığımda genelde bir iki hafta erkenim": tepe tahmini yerine fiyatın bozulmasını bekler. [2 Haz 2026]
- 27 Nisan 2026: uzama korkusuyla neredeyse tüm pozisyonları sattı; bunu yılın büyük hatalarından sayıyor. Tetikleyen, yüklüyken açılıp stop olan yeni işlemler. [11 May 2026]
- 28 Nisan 2026: nakde geçtikten bir gün sonra ilk çekilmede erken girdi, 5'ten çok stop; "bugün biraz erkendi". [28 Nis 2026]
- 21 Ekim 2026: yarı iletken short'unda endeks düşen 9'a ulaşmadan girip birkaç kez stop; "yine sabırsızdım". [21 Eki 2026]
- Aralık 2025: long ve short arasında gidip gelmek (flip) düşüşün ana nedenlerinden; kararsız piyasada tek yönde kal, teyit bekle. [4 Mar 2026]
- Aralık 2025: −%26 düşüş, kazanma oranı ~%22-23, çoğu short denemesi piyasa inmeden stop oldu; 2-3 gün ara + küçük başlangıçla toparladı. [11 Şub 2026]
- **Aralık 2025 dökümü (7 Ocak 2026 yayını):** 74 işlem, 9 kazanan (~%12), −%26; %46'sı rastgele işlem. 11 Şubat yayınındaki "%22-23 kazanma oranı" ile çelişiyor; bu yayında tek tek sayım var, daha güvenilir. [7 Oca 2026]
- 12 Aralık 2025: planlı çıkış (9 altı kapanış) beklenmeden TSLA/PATH satıldı; TSLA ertesi işlem günü yükseldi. Kendi adlandırması "panik satış". [12 Ara 2025]
- 4 Eylül 2026: aleyhte giden AXTI short'una eklemeyi düşündü ve çıkış planı olmadığını söyledi; "eklemem" (20 Mayıs 2026) ilkesiyle çelişiyor. [4 Eyl 2026]
- Ağustos 2026 ortası, kendi anlatımı (18 Ağustos): endeks 9 EMA'ya çekilmeden long yüklendi; ilk gerçek çekilmede ne nakit ne sabır kaldı, bir günde ~%8 kayıp. [18 Ağu 2026]
- Aralık 2025 düşüşünün gerçek zamanlı izi (11 Aralık): plan "işlem yok" iken ekrana bakmaya dayanamayıp PL short açtı, stop oldu. Sıkıntıdan işlem bu dönemin tekrar eden hatası. [11 Ara 2025]
- 3 Aralık 2025: dört ayrı desteğin birleştiği HOOD girişini kaçırdı, yükseldikten sonra kovalamadı; aynı gün ONDS'de stop oldu. [3 Ara 2025]

## 11. Kontrol listesi

**Girişten önce**
- [ ] Yön, izleme listemin ve IWM/QQQ'nun gösterdiğiyle uyumlu mu?
- [ ] İsim likit mi? Bilançoya 5 günden fazla var mı?
- [ ] Günlük grafikte en az 2-3 seviye çakışıyor mu?
- [ ] Sektör ve endeks aynı yönü destekliyor mu?
- [ ] Fiyat seviyeye geldi mi, yoksa kovalıyor muyum?
- [ ] Alt zaman diliminde tetik geldi mi?
- [ ] Stop dar ve mantıklı bir yerde mi?
- [ ] Boyut formülden mi çıktı? Gap gelirse kayıp taşınabilir mi?

**Girişten sonra**
- [ ] Stop emri sistemde mi, **yönü doğru mu** (long için satış, short için alış)?
- [ ] Çıkışı plana göre mi yapıyorum, korkuyla mı?

## 12. Kurala dökülebilir mi?

Bu bölüm benim değerlendirmem, onun sözleri değil.

| Mekanik, test edilebilir | Takdire bağlı, test edilmesi zor |
|---|---|
| Taramalar ve EMA dizilimi sınıfları | Hangi AVWAP çapasının önemli olduğu |
| Risk ÷ stop formülü | Çakışmanın kalitesi |
| 9/21 EMA ile takip | "Aşırı uzamış" kararı ve güce satış |
| Açılış aralığı kırılımı | Kaç kez yeniden girileceği |
| Lider listesindeki isim sayısıyla rejim filtresi | Long'dan short'a dönüş anı |

**Onun bu konudaki görüşü:** "9/21 EMA'ya geri çekilme ve EMA dizilimi" gibi basit bir kuralın her gün çok sayıda aday üreteceğini, ama hepsini shortlamanın kârlı olup olmadığını bilmediğini söylüyor. Kendisi sektör gücü, endeksin desteğe yakınlığı ve önceki mumun şekli gibi nedenlerle bazılarını eliyor. [V1] Yani mekanik bir sürüm test edilmeden onun sonuçlarını temsil etmez.

**Kopyalamadan önce**
- **Kayıp serileri:** 20 ardışık stop, %0,3 riskle yaklaşık -%5,8, %0,5 riskle yaklaşık -%9,5 demek. Üçüncü taraf verisinde en uzun seri 33.
- **Maliyet:** %1,3'lük stop'ta %0,1'lik toplam kayma ve komisyon, her işlemde yaklaşık 0,08R götürür. Çok işlemde bu birikir.
- **Gap riski:** %1,5 stop'lu %30'luk pozisyon %15 gap yaparsa kayıp %0,45 değil %4,5 olur.
- **Hayatta kalma yanlılığı:** Aynı yöntemi deneyip başaramayanları görmüyoruz.
- **Zaman:** Hong Kong'dan bazen sabah 4-5'e kadar ekran başında. Tam zamanlı işi olanlara, birçok işlemi kaçıracaklarını kabul etmelerini söylüyor. [R]
- **Piyasa farkı:** Strateji ABD hisselerine göre kurulmuş. Açılış aralığı, gap ve bilanço mantığı 7/24 açık piyasalara doğrudan taşınmaz.

## 13. Zaman içinde değişenler ve çelişkiler

Yöntemi yıl içinde değişti. Aşağıda eski ve yeni hâli yan yana; ayrıntı, yanındaki tarihli maddelerde.

| Konu | Önce | Sonra | Yorum |
|---|---|---|---|
| İşlem başına risk | 2025: %0,5; Kasım 2025'te ortalama ~%0,5, sıkça daha az | Ocak 2026: %0,2-0,4 → Şubat'tan itibaren ~%0,3 | Asıl gerekçe Aralık 2025'teki %26 düşüş; indirim Kasım 2025'te kesik piyasada başlamıştı. İstisnalar sürüyor: altın/gümüş short'u, SK Hynix gece işlemi (~%0,5) |
| Altın/gümüş short'unun riski | Röportaj ve 11 Mayıs: Ocak'ta %1-1,5 | 20 Ekim: Ekim short'larında ~%0,5 | Farklı işlemler. 30 Ocak yayınında yalnız "%0,5'in üstünde" diyor |
| Kısmi satış | 2024-25: +3R'de %10-15. Ocak 2026: +3-5R | Mayıs: güce satış kararı → Ağustos: nadir, tam pozisyon → Eylül-Kasım: yine güce satış | Tek kural yok; hesabın durumuna ve trendin evresine göre salınıyor |
| Stop'u başa başa çekme | Şubat 2026: 9 EMA girişi geçince (~%90) | Ağustos 2026: nadiren. Ekim: piyasanın evresine ve hesap eğrisine göre | |
| Lider listesi tanımı | 2024: 9 > 21 > 50 EMA | Mart 2026: fiyat > 50 ve 50 > 150. Aralık 2026: fiyat hem 50 hem 150 üstünde | Tanımı birkaç kez değiştirdiğini kendisi söylüyor |
| Açılış aralığı kırılımı | 2024 ve öncesi: sık | Sonra: silkelenme/pullback girişi; kırılım yalnız ilk mum dar ise | Neden: kayıp incelemesi, açılış silkelenmelerinin artması |
| Short için gereken sıçrama | Kasım 2025: 1-2 gün yeter, agresif gir | Ekim 2026: endeks en az 3, tercihen 5 gün sıçramalı | Arada Aralık 2025 ve Temmuz 2026 dersleri var |
| Hangi EMA'ya short | Düşen 9'a sıçrama sık kullanılıyordu | Temmuz-Ekim 2026: 9 en zayıfı; 21, 50 ve çakışma aranır | |
| Pozisyona ekleme | 20 Mayıs: "eklemem" | 4 Eylül: aleyhte giden AXTI'ye eklemeyi düşündü; Ekim: SNDK short'una ekledi | Kural ile uygulama çelişiyor |
| Stop'u açılışta kaldırma | 14 Nisan: ilk 30 dk beklenebilir | 18 Ağustos: "asla"; yıl içinde belki bir kez | |
| Aralık 2025 isabet oranı | 7 Ocak: 74 işlemde 9 kazanan (~%12) | 11 Şubat: ~%22-23 | Ocak yayınında tek tek sayım var, o esas alınmalı |
| 2025 işlem sayısı | Yarışma tablosu: 940 | 7 Ocak: ~1.100 | Sayım yöntemi farklı olabilir; açıklamıyor |

**Özellikle aranan dönemlerin özeti**

- **Aralık 2025 düşüşü (−%26):** Kararsız piyasada long ile short arasında gidip geldi, short'ları sıçrama tamamlanmadan denedi, "işlem yok" dediği günde işlem açtı. İşlemlerin %46'sını rastgele saydı. Çıkış yolu: birkaç gün ara, daha düşük risk, yalnız en dar girişler.
- **Ocak 2026 altın/gümüş short'u:** Beklenen parabolik uzama; 21 Ocak'ta ilk deneme (sonucu yayında görünmüyor), 26 Ocak'ta başa baş kapanan gümüş denemesi, tutan giriş 29 Ocak'ta. Hedef 21 Ocak'ta günlük 21 sonra 50 EMA idi; 30 Ocak'ta önce günlük 50, sonra belki haftalık 21/50.
- **Nisan-Mayıs 2026 long'ları:** 7 Nisan'daki ilk yükselen 9 EMA dönüşü en iyi long günüydü. 27 Nisan'da uzama korkusuyla neredeyse her şeyi satmasını yılın büyük hatalarından sayıyor; mayıs ortasında ise hiç güce satmadığı için kâr geri verdi.
- **Temmuz 2026 yarı iletken short'u:** Lider listesinin erimesi → sektör ETF'sinin 50 EMA kaybı → düşen EMA'ya ilk sıçramada short (23-28 Temmuz) → zayıflığa tamamını kapatma.
- **Ağustos 2026 hatası:** Parabolik koşudan sonraki ilk sıçramada, endeks 9 EMA'ya çekilmeden ~%315 yük ve 10'dan çok pozisyon. İlk aşağı gap'te bir günde ~%8, tepeden ~%20-25 düşüş.

## 14. Kendi araştırma ve çalışma yöntemi

- Kendi araştırma yöntemi: anlamlı trendleri seç → en dar stop'lu, gerçek zamanda tanınabilir girişi bul → yüzlerce hissede karşı örnek ara. Pullback bu elemeden geçti, "pin bar sonrası kırılım" geçmedi. [8 Eyl 2026]
- Kendi avantaj tanımı: "aralık genişlemesinden önce en dar riskli giriş". Kurulum tipi (pullback) piyasa değişince değişebilir. [12 Ağu 2026]
- İşlem inceleme ölçütü: girişten sonra lehte, çıkıştan sonra aleyhte gidiyorsa karar iyi; çıkıştan sonra yükselmeye devam ediyorsa stop/iz sürme kuralını sorgula. [5 May 2026]
- İnanç inşa etme yöntemi: aynı kurulumun geçmiş örneklerini tek tek incele (giriş nerede olurdu, stop doğru çalışır mıydı). Yüksek boyut ancak bu çalışmadan sonra. [5 Mar 2026]
- Planı günler öncesinden yaz: en iyi fikir listeye önceden girer, gün içinde yalnız tetik beklenir (altın/gümüş short'u bir ay beklendi). [3 Mar 2026]
- Çalışma protokolü: tek hissede sola kaydır, geriye dönük en düşük riskli girişi işaretle, 100-500 örnek topla, tetik zaman dilimlerini kıyasla (çoğunlukla 1 saatlik grafik). [15 Ara 2025]

---

*Eğitim amaçlı bir özettir, yatırım tavsiyesi değildir.*
