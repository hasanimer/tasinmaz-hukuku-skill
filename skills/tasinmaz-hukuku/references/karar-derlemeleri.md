# Haricî emsal kaynağı: Karar Derlemeleri (Av. Hakan Dimdik)

Bu skill, kitaplarda yer almayan veya derinleştirilmesi gereken yargı içtihatları için herkese açık **[hasanimer/karar-derlemeleri](https://github.com/hasanimer/karar-derlemeleri)** arşivine bağlanır (derleyen: **[Av. Hakan Dimdik](https://x.com/hakandimdik)**).

Derleme metinlerinin hakları Av. Hakan Dimdik'e aittir ve bu depoda **kopyalanmaz**; yalnızca `scripts/karar_derlemesi_ara.py` betiğiyle talep anında yerelden (varsa) veya doğrudan GitHub ham dosyalarından okunur.

## Ne zaman kullanılır?

- Kitaptaki sorularda karar künyesi yoksa veya somut olay (ör. 6306 m.6/14 resen fesih, azınlık pay satışı iptali, erken tapu devrinde TMK m.1023, müteahhit gecikme/cezai şart, Yapı Kayıt Belgesi iptali, imar planı itirazı) ek Yargıtay / Danıştay / BAM emsali gerektiriyorsa.
- `semantik_ictihat_ara` (Legaluga) ile birlikte tamamlayıcı içtihat taraması yapılırken.
- **Kapsam sınırı:** Arşivde emlak danışmanlığı / simsarlık (TBK m.520-525) için ayrı bir derleme yoktur; simsarlık/komisyon içtihatları için kitap ve Legaluga kullanılır, icra itirazı / tüketici / ticari arabuluculuk usulü için aşağıdaki ikincil derlemeler taranabilir. Eski sürüm olan `arsa-payi-ilk` kullanılmaz.

## Birincil taşınmaz derlemeleri

| Kod | Derleme | Karar | Skill konu kümeleriyle eşleşme |
|---|---|---:|---|
| `arsa-payi` | Arsa Payı Karşılığı İnşaat Sözleşmesi ve Kentsel Dönüşüm | 7.955 | **§7 Kentsel Dönüşüm (6306) — 1.909 karar, 22 alt başlık** (K-1 – K-219); §1-§5 KKİS, yüklenici temerrüdü, fesih, 3. kişiler (K-76 – K-118); §6 arsa payı düzeltimi (K-130 – K-138); §8-§9 usul ve bozma sebepleri |
| `yukleniciden-satin-alan` | Yükleniciden Bağımsız Bölüm Satın Alanlar | 191 | Erken tapu devri, alacağın temliki, fesihte TMK m.1023 iyi niyetli 3. kişi (K-87 – K-109, K-204), geç teslim / eksik iş, ön ödemeli konut |
| `eser` | Eser Sözleşmesi | 4.947 | Yüklenici yetki belgesi/müteahhitlik (§1/V), imara aykırı inşaat (§1/IV), ayıp ihbarı (§4/II), **§8 İnşaat eser sözleşmeleri** (bina inşaatı, tadilat, yapı denetimi, ruhsat/iskân) |
| `kat-mulkiyeti` | Kat Mülkiyeti Hukuku | 5.711 | §1/III arsa payı düzeltimi (K-130 – K-138), §2/I ortak yerlerde onarım/değişiklik ve KMK m.19 (K-44 – K-50), §3 yönetim planı (7579 s.K.), §4 kat malikleri kurulu (K-52, K-55) |
| `imar-plani` | İmar Planı İptal Davaları | 6.019 | 1/5000 nazım ve 1/1000 uygulama imar planı iptali, plan değişikliği, askı ve itiraz süreleri (K-139 – K-149, `ibb_plan_ara.py`) |
| `imar-para-cezasi` | İmar Para Cezası ve Yıkım | 4.198 | **§4 Eski yapılar, af ve Yapı Kayıt Belgesi** (472 karar: K-50, K-146), 3194 m.32/m.42 |

### `arsa-payi` §7 Kentsel Dönüşüm (6306) hızlı konu haritası

- `07-01` Kapsam ve amaç (164) · `07-02` Riskli yapı tespiti ve itiraz (82) · `07-03` Riskli / rezerv alan (125)
- `07-04` Toplantı çağrısı, gündem, tutanak (107) · `07-05` KMK tabi / `07-06` KMK tabi olmayan toplantı (42)
- `07-07` 2/3 çoğunluk, 7471 öncesi (45) · `07-08` Salt çoğunluk, 7471 sonrası (2) · `07-09` Toplantı kararının iptali (26)
- `07-10` Yüklenici seçimi ve anlaşma (157) · `07-11` Kentsel dönüşümde KKİS (35) · `07-12` 6306 m.6/14 resen fesih (10)
- `07-13` Azınlık pay satışı (70) · `07-14` Tahliye, yıkım, kira yardımı (86) · `07-15` Kira sözleşmesine etkisi (8)
- `07-16` Yıkımdan sonra ortaklığın giderilmesi (30) · `07-17` Hak sahipliği (18) · `07-18` Kamulaştırma (89)
- `07-19` İmar planları ve parselasyon (281) · `07-20` Yürütmenin durdurulması (34) · `07-21` Anayasal denetim / mülkiyet (220) · `07-22` Görev ve yargı yolu (278)

## İkincil / kesişim derlemeleri

| Kod | Karar | Ne zaman |
|---|---|---|
| `tapu-tescil` | 455 | Yolsuz tescil ve TMK m.1023 (§1), KKİS'e dayalı tescil (§5/V), önalım (§8) |
| `muspet-menfi-zarar` | 1.175 | KKİS feshinde müspet ve menfi zarar hesabı (§5/II) |
| `ortakligin-giderilmesi` | 3.166 | Yıkım sonrası ortaklığın giderilmesi ve pay satışı kesişimi |
| `ispat` | 8.090 | KKİS'te ispat (§11/VII), taşınmaz davalarında ispat (§12) |
| `itiraz` / `menfi-tespit` | 11.158 / 13.526 | Emlak komisyonu icra takibine itiraz, itirazın iptali, menfi tespit (E-49) |
| `arabuluculuk-c3` / `c4` / `c7` | 978 / 97 / 4 | Ticari, tüketici ve KMK dava şartı arabuluculuk (E-49, K-181) |

## Kullanım komutları

```bash
# Konu başlığı ara (varsayılan: yukarıdaki taşınmaz derlemeleri; yerel kopya yoksa GitHub'dan okur)
python3 scripts/karar_derlemesi_ara.py --konu "pay satışı"
python3 scripts/karar_derlemesi_ara.py --derleme arsa-payi --konu "resen fesih"

# Künye / karar numarası ara
python3 scripts/karar_derlemesi_ara.py --derleme arsa-payi --kunye "2024/7645"

# Eşleşen konu dosyasından karar pasajı oku
python3 scripts/karar_derlemesi_ara.py --oku "md/arsa-payi/07-kentsel-donusum-6306-sayili-kanun/08-karar-nisabi-arsa-paylarinin-salt/arsa-payi.07-08.001.md"
python3 scripts/karar_derlemesi_ara.py --oku "md/arsa-payi/07-kentsel-donusum-6306-sayili-kanun/12-6306-sayili-kanun-m-6-14-uyarinca/arsa-payi.07-12.001.md" --filtre "altı ay"
```

## Zorunlu atıf ve doğrulama kuralları

- **Seçme alıntıdır, tam metin değildir.** Künyeyi dosyada yazdığı gibi aktar; olmayan esas numarasını, tarihi veya daireyi ekleme. Altında metin olmayan künyeye ("derlemede yalnız künye var") komşu pasajı mal etme.
- **Resmî doğrulama zorunlu:** Kararı görüşe ya da dilekçeye koymadan önce pasajdaki "UYAP – Kararın tam metni" bağlantısından veya Legaluga (`karar_ara` → `karar_getir` / `kunye_dogrula`) üzerinden tam metni ve güncelliğini doğrula; doğrulayamazsan "Av. Hakan Dimdik derlemesinden seçme alıntı, tam metin resmî kaynaktan teyit edilmedi" diye işaretle.
- **Kaynak gösterimi:** Her kararda künye, kısa özet veya tırnaklı alıntı, **Av. Hakan Dimdik**, derleme adı, konu başlığı ve GitHub Markdown bağlantısı (`https://github.com/hasanimer/karar-derlemeleri/blob/main/...`) verilir.
- **Anonimlik:** Derleme aramalarında müvekkil adı, ada/parsel, T.C. kimlik no kullanılmaz; yalnız genel hukuk kavramları ve kamuya açık künyeler aranır.
