# Martin Luk projesi: devam dosyası

Son güncelleme: 24 Aralık 2026. Kanal: https://www.youtube.com/@martinlukkt

**Amaç:** Kanaldaki bütün videoların transkriptini eksiksiz okuyup Martin Luk'un trade stratejisini bu dosyada toplamak.

**Durum:** 117 videonun 4'ü tam, 1'i kısmen okundu. 112'si duruyor. **Sıradaki: 23 Ekim 2026 (`BTZ9bk3JVhA`).**

- Bölüm A: nasıl devam edilecek
- Bölüm B: okuma günlüğü ve sıradaki videolar
- Bölüm C: okunan her videodan notlar, zaman damgalı
- Bölüm D: birleştirilmiş strateji

---

# BÖLÜM A: Nasıl devam edilecek

## A1. CLI'a verilecek ilk mesaj

> `martin-luk-devam.md` dosyasını oku ve Bölüm A'daki kurallara göre kaldığın yerden devam et. Her videodan sonra dosyayı kaydet, sonra sıradakine geç. Videoları atlama, okumadığını okundu diye işaretleme.

## A2. Kurulum ve transkriptleri indirme

Bu komutlar bu dosya hazırlanırken YouTube'a karşı denenmedi. Bayraklar değişmişse `yt-dlp --help` ile kontrol et.

```
pip install -U yt-dlp
```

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

1. Sıra: 23 Ekim 2026'dan geriye, en eski yayına kadar. Sonra Kasım-Aralık 2026'da kalanlar (4 Kas, 3 Kas, 23 Ara) ve 30 Kasım'ın eksik kısmı.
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
| 30 Kas 2026 | November recap | `QGPxe8TH27Y` | **Kısmen.** Okunan: 0:00-26:23, 29:08-29:56, 55:40-56:40, 1:08:18-1:09:52. Kalanı oku |

Kanal dışı: TraderLion röportajı, 20 Ara 2026 (`-XRflzsd2H0`). Kabaca üçte biri okundu. Kalan başlıca bölümler: Mart altın/gümüş yeniden short'u, Dell, Corning, Haziran, 9 Temmuz yarı iletken short'u, SK Hynix, Kasım DUST/SOXS, 2026 hedefleri, para çekme.

## Sıradakiler, ID'si bilinenler

| Tarih | Başlık | ID |
|---|---|---|
| **23 Eki 2026** | A stream full of wisdoms from me and Clement (4 sa 46 dk) | `BTZ9bk3JVhA` |
| 22 Eki 2026 | Tango down | `9pHwI23h-aI` |
| 21 Eki 2026 | I missed | `D6QDpPb2Pvg` |
| 20 Eki 2026 | Firing shorts | `YPMzwyRIMhI` |
| 19 Eki 2026 | Hold still | `3N_LunfjRC0` |
| 13 Eki 2026 | USO Long | `WjkWNi-ASn8` |
| 12 Eki 2026 | Short updates | `z_IxO8qskgs` |
| 21 Eyl 2026 | Long entries | `2lJj3qrHkso` |
| 17 Eyl 2026 | LOCKED IN | `soTk48wKouE` |
| 16 Eyl 2026 | FOMC special | `qAbZe_GD42w` |
| 15 Eyl 2026 | Patience | `E5h9Cam51OU` |
| 14 Eyl 2026 | Another gap | `rrTaA0m7WxA` |
| 11 Eyl 2026 | Continuing chop | `I8QnaZwg7Qw` |
| 10 Eyl 2026 | Waiting for memory shorts | `y5Cx9UfXgqs` |
| 8 Eyl 2026 | NO TRADE TODAY | `asj4AsRSafk` |
| 4 Eyl 2026 | Wrong time | `ghIBr65FY_I` |
| 3 Eyl 2026 | Semi undercut and rally | `x_29NiEqP8s` |
| 2 Eyl 2026 | Getting too bearish | `SaofxooZc8Q` |
| 31 Ağu 2026 | Memory shorts | `ECvUYIDbscQ` |
| 28 Ağu 2026 | Loading up shorts | `ufN4u_ncWZg` |
| 27 Ağu 2026 | Long softwares short semis | `5ACCeRUiR2k` |
| 26 Ağu 2026 | Too early on cyber longs | `EhTGyU44w9M` |
| 17 Ağu 2026 | Missed $ONDS | `28slvAelnSc` |
| 13 Ağu 2026 | ? | `_GDlFxwuZXE` |
| 6 Ağu 2026 | Don't worry be happy | `DZNRjMvhFUw` |
| 4 Ağu 2026 | ? | `z73SOenHQQA` |
| 3 Ağu 2026 | ? | `Flrm2Y_qB_M` |
| 28 Tem 2026 | ? | `fGPCqWLQ-Qk` |
| 27 Tem 2026 | ? | `oXZRlT1bh1k` |
| 24 Tem 2026 | ? | `Oac266pBZMY` |
| 22 Tem 2026 | ? | `OTJ1GjZ8rAc` |
| 15 Tem 2026 | ? | `BRht1eWBAIY` |
| 14 Tem 2026 | ? | `3ELOuIvRims` |
| 13 Tem 2026 | ? | `F_Xw70m9jeA` |
| 25 Haz 2026 | Buying into the weekly 9 | `OBQEWy8PAck` |
| 24 Haz 2026 | ? | `tx321OQ8iD0` |
| 23 Haz 2026 | ? | `Z2PyXDLCRaM` |
| 4 Kas 2026 | Flipped long | `NUT6d6Hvbmw` |
| 3 Kas 2026 | Adding shorts again | `enPWrvGoE60` |
| 23 Ara 2026 | EP117 | `g42IpMGXQtA` |

Bu liste **eksik**: aradaki bazı yayınlar ve Haziran 2026 öncesi yok. Tam listeyi A2'deki komutla çıkarıp buraya ekle.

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

## 30 Kas 2026, November recap (`QGPxe8TH27Y`), kısmen

- [18:17] Geçen Aralık'taki %26'lık düşüş nedeniyle bu Aralık daha dikkatli.
- [19:32] QQQ'nun ~%6 düştüğü gün ortalamaya dönüş long'ları başarısız. Kapanış zayıf olduğundan %3-5'lik gecelik riski almadı.
- [23:03] Stop olduktan hemen sonra, düşen 21/150 EMA'ya sıçramada yeniden short.
- [24:17] SNDK short'u QQQ, SPY, bellek ve yarı iletken ETF'leri dirençteyken açıldı.
- [29:48] SNDK: ilk gün %15, kalanı sonra.
- [55:50] Sıçramada hacme bakmıyor.
- [1:08:27] SOXL ve SNDK karşı trend long'larını 21 EMA civarında güce sattı. Karşı trend long'u short gibi yönetir.

---

# BÖLÜM D: Birleştirilmiş strateji

Hazırlanma tarihi: 24 Aralık 2026. Kanal: [@martinlukkt](https://www.youtube.com/@martinlukkt)

## 0. Bu belge neye dayanıyor

**Kanaldaki 117 videonun 4'ü baştan sona, 1'i kısmen okundu; 112'si henüz okunmadı.** Liste Bölüm B'de. Yayınların çoğu 1 ila 3 saat sürüyor. Videolar izlenmedi, yalnızca transkript ve yazılı kaynaklar kullanıldı. Yani grafik üzerinde gösterip sözle anlatmadığı ayrıntılar burada yok.

| Etiket | Kaynak | Ne kadarı okundu | Güven |
|---|---|---|---|
| **[R]** | [TraderLion röportajı, 20 Ara 2026](https://www.youtube.com/watch?v=-XRflzsd2H0), 3 sa 40 dk | Transkriptin strateji ve risk bölümleri | Yüksek, kendi sözleri |
| **[K]** | [Kasım özeti yayını, 30 Kas 2026](https://www.youtube.com/watch?v=QGPxe8TH27Y) | İlk 26 dakika ve seçilmiş bölümler | Yüksek, kendi sözleri |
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

## 4. Piyasa rejimi

Makro tahmin yapmıyor. Baktıkları:

1. **Kendi izleme listesi.** İsimler lider listesinden vasat ve zayıf listesine düşüyorsa piyasa bozuluyor demektir. En önemli göstergesi bu. [R]
2. **IWM ile QQQ karşılaştırması.** IWM zayıf kalıyorsa long tarafta temkinli oluyor. [R]
3. **Kendi işlemlerinin geri bildirimi.** İyi görünen long'lar art arda stop oluyorsa ortam değişmiştir. [Ü] Hiçbir şey yürümüyorsa boyut küçültüyor. [S]
4. **Uzama.** QQQ bir aydan uzun süre 9 EMA'ya dönmeden yükselmişse kârı güce satıyor. [R]

5. **Hızlanma.** Ekim 2026'da ayı tarafına geçmesinin ana gerekçelerinden biri, yarı iletken ETF'sinin iki ayda yaklaşık %100 yükselmesiydi. Mart'taki düşüşü ise öncesinde böyle bir hızlanma olmadığı için farklı değerlendiriyor. [V3]

**Fırsat penceresi dar.** 2026'da iyi girişlerin 2-3 günlük kısa pencerelerde geldiğini söylüyor. O günlerde agresif olup pozisyonları kurmayı, sonra yeni işlem açmadan yönetmeyi tercih ediyor. Trend uzadıktan sonra açtığı ek işlemler çoğu zaman kârı geri vermiş. [V1]

**Dikkat:** Parabolik yükselişin ardından gelen ilk toparlanma sahte kırılım olabilir. EMA'ların üstünde, sıkışmış ve boğa gibi görünür, ama çoğu zaman avantaj short taraftadır. Short açmasanız bile bu bilgi sizi yanlış long'dan korur. [R]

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

### C. Parabolik short (nadir)

**Örnek, altın ve gümüş, Ocak 2026** [R]
- Altın, haftalık 9 EMA'nın %17'den fazla üzerindeydi. Bu, normal ADR'sinin yaklaşık 10 katı.
- Art arda gap'ler, genişleyen mumlar, sıçrayan dolar hacmi.
- **Tetik:** yukarı gap sonrası gün içi AVWAP'tan reddedilme ve 1 dakikalık mumun kırılması.
- Yukarı gap'i shortlamayı, aşağı gap'i shortlamaya tercih ediyor.
- Tutan işlem yaklaşık üçüncü denemeydi. Öncekilerden birini başabaş kapattı.
- Gümüşte hedef günlük 21 EMA'ydı.

### D. Ortalamaya dönüş long'u (karşı trend)

- Panik satışı gerekiyor, örneğin haftalık 21 EMA'ya sert bir düşüş. [S]
- Short gibi yönetiyor: en fazla 21 EMA'ya sıçrama bekliyor ve güce satıyor, kırılım teyidi beklemiyor. [K]
- Her zaman çalışmıyor: 5 Kasım 2026'da QQQ yaklaşık %6 düştüğü gün denemelerinin hepsi başarısız oldu. [K]
- **3x ETF ayrıntısı:** Dayanak %8 düşüp aynı gün başabaşa dönerse dipten kazanç %8,7, 3x ETF'de ise %31,6 olur; yani 3 kattan fazla. Ertesi gün aşağı gap gelirse kayıp da aynı ölçüde büyür. [R]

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

## 10. Kendi saydığı hatalar

1. **ARM'dan erken çıkış (Mayıs 2026):** İyi bir girişi, stop'u çalışmadan ertesi gün endeks korkusuyla sattı ve büyük hareketi kaçırdı. [R]
2. **Ağustos 2026 FOMO'su:** Parabolik hareketin ardından gelen sıçramada yaklaşık 15 long taşıyordu, aşağı gap'le kârlarını geri verdi. [R]
3. **İyi dönem sonrası gevşeme:** Vasat girişler, kovalama, stop'u oynatma. [R]
4. **Aralık 2025:** Aşırı işlem, long ve short arasında gidip gelme.

5. **DRAM emir hatası (28 Ekim 2026):** Short'unu kapatacak alış stop'u yerine satış emri girmiş. Fiyat stop seviyesine gelince pozisyon kapanmadı, ikiye katlandı ve stopsuz kaldı. Ertesi gün aşağı gap geldiği için kazandı. Kendisi bunu şans ve "çok tehlikeli" diye anlatıyor; ters yönde gap gelseydi diğer short'larla birlikte yaklaşık %5 kaybedebilirdi. [V3]
6. **Kovalama:** Girişten hemen sonra pişman olmasının çoğu zaman kötü girişten, yani kovalamadan kaynaklandığını söylüyor. Çözümü geri çekilmeyi beklemek. [V1]

**Çözemediğini söylediği sorun:** Bir gün yukarı bir gün aşağı giden dalgalı piyasa. Öz sermaye eğrisi alçalan tepe ve dip yapınca daha az ve daha küçük işlem yapıyor. SpaceX short'unda Ağustos sonundan beri yaklaşık 10 ardışık stop yaşamış. [V1]

**Zihinsel çerçeve:** Her işleme stop olacağını varsayarak giriyor. [R] Kayıp serisinde bir iki gün ara verip küçük boyutla dönüyor, riski asla artırmıyor. [S] Excel'de işlem günlüğü tutuyor. [S]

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

*Eğitim amaçlı bir özettir, yatırım tavsiyesi değildir.*
