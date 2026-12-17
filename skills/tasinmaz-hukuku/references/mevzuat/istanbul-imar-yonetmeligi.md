# İstanbul İmar Yönetmeliği ve İBB plan duyuruları: kitaba ek notlar

Bu dosya skill'i ilgilendiren hükümlerin özetini ve İBB plan arşivi rehberini verir; yönetmeliğin resmî konsolide tam metni artık `references/mevzuat/istanbul-imar-yonetmeligi-metin.md` dosyasındadır (ör. `grep -n -A15 "^### MADDE 57$" references/mevzuat/istanbul-imar-yonetmeligi-metin.md`). Kaynaklar 09.12.2026'da okundu, 17.12.2026'da güncelliği yeniden teyit edildi.

## Yönetmelik

- **Künye:** İstanbul İmar Yönetmeliği, RG 20.05.2018, sayı 30426; mevzuat.gov.tr no 24601 (KKY). Tek değişiklik RG 07.12.2018, sayı 30618 (Resmî Gazete başlık araması, 2018-2026). Güncel metin: https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=24601&MevzuatTur=7&MevzuatTertip=5. Sayfada iptal ya da yürütmeyi durdurma notu görülmedi.
- **Kitapla ilişkisi:** K-141, eski ruhsatlı hakkı Planlı Alanlar İmar Yönetmeliği m.54 ve geçici m.3 üzerinden anlatır. İstanbul'daki bir parselde ilgili idarenin hangi yönetmeliği uyguladığı ayrıca teyit edilmeli; İstanbul yönetmeliğinde karşılık gelen hükümler şunlar:
  - **m.57 (yapı ruhsatı, süre):** ruhsattan sonra 2 yıl içinde başlanmayan ya da 5 yıllık süre içinde tamamlanmayan ve süresinde yenilenmeyen yapı ruhsatsız sayılır; süresinde başvuruda ruhsat ilk ruhsat tarihindeki plan ve mevzuatla beş yıl uzatılarak en çok iki kez yenilenir.
  - **geçici m.3/2 (riskli yapı):** 01.10.2017'den önce riskli yapı tespiti yapılmış ya da riskli alana alınmış, **maliklerin en az üçte ikisiyle noter onaylı kat karşılığı inşaat sözleşmesi** yapılmış ama ruhsatı düzenlenmemiş yapılarda ruhsat, istenirse 01.10.2017 öncesi yönetmeliğe göre sonuçlandırılır. Eski tarihli dosyalarda müteahhit teklifinin hangi yönetmeliğe dayandığını sorgulamak için kullanılır.
  - **geçici m.3/3-4:** eski ruhsatlı ve iskânlı yapılarda tadilat başvurularının hangi yönetmeliğe göre sonuçlandırılacağı.
- **Sınır:** Riskli yapılarda eski ruhsatlı alanı koruyan İBB ilave plan notu (K-142, K-144) bu yönetmelikte değil, parseli kapsayan imar planındadır. Yönetmelik o plan notunun yerine geçmez.

## İBB imar planları sayfası

- https://ibb.istanbul/ibb/imar-planlari/ : İBB'nin askıya çıkardığı plan ve plan değişikliklerinin listesi (ilçe, mahalle, plan ölçeği, askı başlangıç ve bitiş tarihi, ayrıntı sayfası). 09.12.2026'da açılan liste 03.12.2026-03.01.2027 askı dönemindeki planları gösteriyordu.
- **Kullanım:** K-142'nin "1/5000 ve 1/1000 ölçekli planı ve değişikliklerini birlikte incele" ve "belediyeden güncel plan paftasını iste" önerisinde, parseli etkileyen askıdaki bir değişikliği ve itiraz süresinin bitişini görmek için. Askı ve itiraz süresi İmar Kanunu m.8'e tabidir; süreyi hesaplamadan önce maddeyi `mevzuat_madde_getir` ile oku. Liste yalnız askıdaki ilanları gösterir; parselin yürürlükteki planı ve plan notları için ilçe belediyesinden imar durumu belgesi ve plan paftası gerekir.
- Liste her ay değişir; tarihleri bu dosyaya yazma, her seferinde sayfadan oku.

## Arşivde arama: `scripts/ibb_plan_ara.py`

Sayfanın kullandığı açık API (`webapi.ibb.istanbul/api/imar-planlari`, anahtar istemez) 2004'ten bu yana ilan edilen yaklaşık 8.000 plan kaydını tutar. Betik yalnız standart kütüphaneyle bu API'yi sorgular:

```bash
python3 scripts/ibb_plan_ara.py --ilce KAĞITHANE --ada 8688
python3 scripts/ibb_plan_ara.py --metin "riskli yap"      # ilçelerin riskli yapı plan notu tadilatları
python3 scripts/ibb_plan_ara.py --askida 2026-12-09       # o gün askıda olanlar
```

Her kayıtta tasdik tarihi, askı başlangıç ve bitişi, ölçek, açıklama, ilan sayfası ve plan paketinin bağlantısı vardır. Sınırlar:
- Yalnız İBB'nin ilan ettiği planlar. İlçe belediyesinin planları ve parselin bugün yürürlükteki planı burada yok.
- Ada ve parsel alanları serbest metindir ya da boştur; betik adayı açıklamada da arar, yine de sonuç yoksa "değişiklik yok" deme.
- `--metin "riskli yap"` K-142 ve K-144'teki ilave plan notunun ilçe ilçe tadilat ve itiraz ilanlarını bulur; parselin o plan alanında kalıp kalmadığını ayrıca doğrula.
- Kullanıcının ada ve parselini bu depoya yazma; sorgu İBB'nin kendi sunucusuna gider, üçüncü taraf yapay zekâya gitmez.

Plan paketi (ilanın `.rar` dosyası; bazen `.zip` uzantısıyla iner ama içi RAR'dır) ölçek başına bir klasör içerir: `PN_<no>_<pafta>.pdf` plan paftası, gösterim ve plan notları; `PR_<no>.pdf` plan açıklama raporu; `.jpg` pafta görüntüleri. PDF'ler taranmıştır, metin katmanı yoktur; plan notlarını görüntüden okumak gerekir. İncelenen pakette (Kağıthane, 2026) notların sonunda "açıklanmayan hususlarda meri plan, plan notları ve meri imar yönetmeliği geçerlidir" hükmü bulunur, yani değişiklik paftası tek başına parselin bütün koşullarını vermez.
