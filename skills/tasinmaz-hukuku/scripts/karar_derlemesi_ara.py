#!/usr/bin/env python3
"""Av. Hakan Dimdik'in hasanimer/karar-derlemeleri arşivinde konu, künye ve karar pasajı arar.

Metinler bu depoda barındırılmaz; yerel kopya varsa diskten, yoksa doğrudan
GitHub ham dosyalarından (raw.githubusercontent.com/hasanimer/karar-derlemeleri/main/)
okunur. Yalnız Python standart kütüphanesini kullanır.

Örnekler:
  python3 scripts/karar_derlemesi_ara.py --listele
  python3 scripts/karar_derlemesi_ara.py --konu "pay satışı"
  python3 scripts/karar_derlemesi_ara.py --derleme arsa-payi --konu "resen fesih"
  python3 scripts/karar_derlemesi_ara.py --derleme arsa-payi --kunye "2024/7645"
  python3 scripts/karar_derlemesi_ara.py --oku "md/arsa-payi/07-kentsel-donusum-6306-sayili-kanun/08-karar-nisabi-arsa-paylarinin-salt/arsa-payi.07-08.001.md"
  python3 scripts/karar_derlemesi_ara.py --oku "md/arsa-payi/07-kentsel-donusum-6306-sayili-kanun/12-6306-sayili-kanun-m-6-14-uyarinca/arsa-payi.07-12.001.md" --filtre "altı ay"
"""
import argparse
import csv
import io
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

RAW_BASE = "https://raw.githubusercontent.com/hasanimer/karar-derlemeleri/main/"
BLOB_BASE = "https://github.com/hasanimer/karar-derlemeleri/blob/main/"
USER_AGENT = "tasinmaz-hukuku-skill/1.1"

BIRINCIL = [
    ("arsa-payi", "Arsa Payı Karşılığı İnşaat Sözleşmesi ve Kentsel Dönüşüm (6306 §7: 1.909 karar; toplam 7.955)"),
    ("yukleniciden-satin-alan", "Yükleniciden Bağımsız Bölüm Satın Alanlar / 3. Kişi & TMK m.1023 (191 karar)"),
    ("eser", "Eser Sözleşmesi / İnşaat Eser, Yetki Belgesi, Ayıp (4.947 karar)"),
    ("kat-mulkiyeti", "Kat Mülkiyeti / Arsa Payı, KMK m.19 Onarım-Güçlendirme, Yönetim Planı (5.711 karar)"),
    ("imar-plani", "İmar Planı İptal Davaları (6.019 karar)"),
    ("imar-para-cezasi", "İmar Para Cezası, Yıkım ve Yapı Kayıt Belgesi §4 (4.198 karar)"),
]

IKINCIL = [
    ("tapu-tescil", "Tapu Tescil / Yolsuz Tescil, KKİS Tescil, Önalım (455 karar)"),
    ("muspet-menfi-zarar", "Müspet ve Menfi Zarar / §5/II KKİS (1.175 karar)"),
    ("ortakligin-giderilmesi", "Ortaklığın Giderilmesi / Yıkım Sonrası Paydaşlık (3.166 karar)"),
    ("ispat", "İspat / §11/VII KKİS, §12 Taşınmaz Davaları (8.090 karar)"),
    ("itiraz", "Takibe İtiraz ve İtirazın İptali / Tüketici & Komisyon Takibi (11.158 karar)"),
    ("menfi-tespit", "Menfi Tespit ve İstirdat (13.526 karar)"),
    ("arabuluculuk-c3", "Dava Şartı Arabuluculuk — Ticari Davalar (978 karar)"),
    ("arabuluculuk-c4", "Dava Şartı Arabuluculuk — Tüketici Uyuşmazlıkları (97 karar)"),
    ("arabuluculuk-c7", "Dava Şartı Arabuluculuk — Kat Mülkiyeti (4 karar)"),
]

VARSAYILAN_KODLAR = [k for k, _ in BIRINCIL + IKINCIL]
BIRINCIL_KODLAR = [k for k, _ in BIRINCIL]
ESKI_SURUMLER = {"arsa-payi-ilk"}

_TR = str.maketrans({
    "İ": "i", "I": "ı", "Ş": "ş", "Ğ": "ğ", "Ü": "ü", "Ö": "ö", "Ç": "ç",
    "Â": "a", "â": "a", "Î": "i", "î": "i", "Û": "u", "û": "u",
})
_DUZ = str.maketrans("çğıöşü", "cgiosu")


def katla(s):
    return s.translate(_TR).lower().translate(_DUZ)


def yerel_kok_bul(arg_yerel=None):
    adaylar = []
    if arg_yerel:
        adaylar.append(os.path.expanduser(arg_yerel))
    env_dir = os.environ.get("KARAR_DERLEMELERI_DIR")
    if env_dir:
        adaylar.append(os.path.expanduser(env_dir))
    repo_ustu = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
    adaylar.append(os.path.join(repo_ustu, "karar-derlemeleri"))
    adaylar.append(os.path.expanduser("~/Developer/karar-derlemeleri"))
    for d in adaylar:
        if d and os.path.isfile(os.path.join(d, "dizin", "konular.tsv")):
            return d
    return None


def dosya_oku(yol, yerel_kok=None, uzak=False):
    temiz = yol.lstrip("/")
    if not uzak and yerel_kok:
        p = os.path.join(yerel_kok, temiz)
        if os.path.isfile(p):
            return open(p, encoding="utf-8").read(), "yerel"
    url = RAW_BASE + urllib.parse.quote(temiz, safe="/")
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read().decode("utf-8"), "github"
    except urllib.error.HTTPError as e:
        raise SystemExit(f"Kaynak okunamadı ({e.code}): {url}")
    except urllib.error.URLError as e:
        raise SystemExit(f"Ağ hatası ({e.reason}): {url}")


def ilk_md_yolu(kod, bolum, yol):
    if yol.endswith(".md"):
        return yol
    return f"{yol.rstrip('/')}/{kod}.{bolum}.001.md"


def konu_ara(sorgu, derleme=None, tum=False, adet=15, yerel_kok=None, uzak=False):
    txt, kaynak = dosya_oku("dizin/konular.tsv", yerel_kok=yerel_kok, uzak=uzak)
    rows = list(csv.DictReader(io.StringIO(txt), delimiter="\t"))
    if kaynak == "yerel" and derleme:
        mevcut = {r.get("kod", "") for r in rows}
        if any(k not in mevcut for k in derleme):
            txt, kaynak = dosya_oku("dizin/konular.tsv", yerel_kok=None, uzak=True)
            rows = list(csv.DictReader(io.StringIO(txt), delimiter="\t"))
    terimler = [t for t in re.split(r"[^0-9a-z]+", katla(sorgu)) if len(t) >= 2]
    if not terimler:
        raise SystemExit("Arama terimi çok kısa.")
    izinli = None if tum else (set(derleme) if derleme else set(VARSAYILAN_KODLAR))
    sonuc = []
    for r in rows:
        kod = r.get("kod", "")
        if kod in ESKI_SURUMLER and (not derleme or kod not in derleme):
            continue
        if izinli is not None and kod not in izinli:
            continue
        if int(r.get("karar") or 0) == 0:
            continue
        ara = katla(r.get("ara") or r.get("baslik") or "")
        baslik_k = katla(r.get("baslik") or "")
        eslesen = sum(1 for t in terimler if t in ara)
        if eslesen == 0:
            continue
        puan = eslesen * 10 + sum(3 for t in terimler if t in baslik_k)
        if kod in BIRINCIL_KODLAR:
            puan += 4
        puan *= (eslesen / len(terimler)) ** 2
        sonuc.append((puan, int(r.get("karar") or 0), r))
    sonuc.sort(key=lambda x: (-x[0], -x[1]))
    print(f"Kaynak: {kaynak} (dizin/konular.tsv) | eşleşme: {len(sonuc)} başlık\n")
    for _, _, r in sonuc[:adet]:
        kod, bolum, yol = r["kod"], r["bolum"], r["yol"]
        md_yol = ilk_md_yolu(kod, bolum, yol)
        print(f"[{kod}] {r['baslik']} ({r['karar']} karar, {r['dosya']} dosya)")
        print(f"    oku: {md_yol}")
        print(f"    url: {BLOB_BASE}{md_yol}\n")
    if not sonuc:
        print("Eşleşme yok. Daha kısa kök deneyin veya --tum ile tüm 44 derlemede arayın.")


def kunye_ara(sorgu, derleme=None, yil=None, merci=None, adet=15, yerel_kok=None, uzak=False):
    kodlar = derleme if derleme else BIRINCIL_KODLAR
    q = katla(sorgu)
    m_filtre = katla(merci) if merci else None
    bulunan = []
    for kod in kodlar:
        if kod in ESKI_SURUMLER and (not derleme or kod not in derleme):
            continue
        try:
            txt, kaynak = dosya_oku(f"dizin/kararlar/{kod}.tsv", yerel_kok=yerel_kok, uzak=uzak)
        except SystemExit:
            continue
        for r in csv.DictReader(io.StringIO(txt), delimiter="\t"):
            if yil and r.get("yil") != str(yil):
                continue
            if m_filtre and m_filtre not in katla(f"{r.get('mahkeme', '')} {r.get('daire', '')} {r.get('tur', '')}"):
                continue
            hedef = katla(f"{r.get('kunye', '')} {r.get('anahtar', '')} {r.get('esas', '')} {r.get('karar', '')}")
            if q in hedef:
                bulunan.append((kod, kaynak, r))
                if len(bulunan) >= adet:
                    break
        if len(bulunan) >= adet:
            break
    print(f"Taranan derlemeler: {', '.join(kodlar)} | eşleşme: {len(bulunan)}\n")
    for kod, kaynak, r in bulunan:
        satir = r.get("satir", "")
        dosya = r.get("dosya", "")
        metin_notu = "" if r.get("metin_var") == "1" else " [yalnız künye]"
        print(f"[{kod}] {r.get('kunye', '')}{metin_notu} ({r.get('yil') or 'yıl yok'})")
        print(f"    oku: --oku \"{dosya}\" --satir {satir}")
        print(f"    url: {BLOB_BASE}{dosya}#L{satir}\n")
    if not bulunan:
        print("Eşleşme yok. Başka bir derleme kodu (--derleme) ya da yalnız karar numarası (ör. 2024/7645) deneyin.")


def parcala_md(txt):
    fm = {}
    govde = txt
    if txt.startswith("---\n"):
        parcalar = txt.split("---\n", 2)
        if len(parcalar) == 3:
            for l in parcalar[1].splitlines():
                if ":" in l and not l.startswith(" "):
                    k, v = l.split(":", 1)
                    fm[k.strip()] = v.strip().strip('"')
            govde = parcalar[2]
    satirlar = txt.splitlines()
    bloklar = []
    cur = None
    for i, s in enumerate(satirlar, 1):
        if s.startswith("## "):
            if cur:
                bloklar.append(cur)
            cur = {"satir": i, "baslik": s[3:].strip(), "govde": []}
        elif cur is not None:
            cur["govde"].append(s)
    if cur:
        bloklar.append(cur)
    return fm, bloklar


def md_oku(yol, satir=None, filtre=None, adet=5, yerel_kok=None, uzak=False):
    temiz = yol.lstrip("/")
    txt, kaynak = dosya_oku(temiz, yerel_kok=yerel_kok, uzak=uzak)
    fm, bloklar = parcala_md(txt)
    print(f"Kaynak: {kaynak} | Derleme: {fm.get('derleme', '-')} | Derleyen: {fm.get('derleyen', 'Av. Hakan Dimdik')}")
    print(f"Sayfa: {BLOB_BASE}{temiz}")
    if fm.get("sonraki"):
        print(f"Sonraki parça: {os.path.dirname(temiz)}/{fm['sonraki']}")
    print()

    secilen = []
    if satir is not None:
        # Tam eşleşen veya en yakın önceki ## başlığı
        aday = [b for b in bloklar if b["satir"] <= satir]
        if aday:
            secilen = [aday[-1]]
    elif filtre:
        terimler = [t for t in re.split(r"[^0-9a-z]+", katla(filtre)) if len(t) >= 2]
        for b in bloklar:
            tam = katla(b["baslik"] + "\n" + "\n".join(b["govde"]))
            if all(t in tam for t in terimler):
                secilen.append(b)
        secilen = secilen[:adet]
    else:
        secilen = bloklar[:adet]

    if not secilen:
        print("Eşleşen karar bloğu bulunamadı.")
        return

    for b in secilen:
        metin = "\n".join(b["govde"]).strip() or "(derlemede yalnız künye var)"
        print(f"## {b['baslik']}  [satır {b['satir']}]")
        print(f"Bağlantı: {BLOB_BASE}{temiz}#L{b['satir']}\n")
        print(metin)
        print("\n" + "-" * 60 + "\n")

    print("Not: Av. Hakan Dimdik'in derlemelerinden seçme alıntılardır; tam metin değildir. Kullanmadan önce Legaluga / UYAP / resmî kaynaktan doğrulayın.")


def listele():
    print("Birincil taşınmaz derlemeleri (hasanimer/karar-derlemeleri — Av. Hakan Dimdik):\n")
    for k, aciklama in BIRINCIL:
        print(f"  - {k:25s} {aciklama}")
    print("\nİkincil / kesişim derlemeleri:\n")
    for k, aciklama in IKINCIL:
        print(f"  - {k:25s} {aciklama}")
    print("\nNot: Emlak danışmanlığı / simsarlık (TBK m.520-525) için ayrı bir derleme yoktur; simsarlık içtihatları için kitap ve Legaluga kullanılır.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--listele", action="store_true", help="Taşınmazla ilgili derlemeleri listele (ağa çıkmaz)")
    ap.add_argument("--konu", help="dizin/konular.tsv içinde konu başlığı ara")
    ap.add_argument("--kunye", help="dizin/kararlar/<kod>.tsv içinde künye veya karar numarası ara (ör. 2024/7645)")
    ap.add_argument("--oku", help="md/... karar dosyasını oku")
    ap.add_argument("--satir", type=int, help="--oku ile yalnız o satırdaki karar bloğunu getir")
    ap.add_argument("--filtre", help="--oku ile dosya içinde tüm terimleri içeren kararları süz")
    ap.add_argument("--derleme", action="append", help="Derleme koduyla sınırla (birden çok verilebilir; ör. --derleme arsa-payi)")
    ap.add_argument("--tum", action="store_true", help="--konu aramasını tüm derlemelere genişlet")
    ap.add_argument("--yil", type=int, help="--kunye için yıl süzgeci")
    ap.add_argument("--merci", help="--kunye için merci/daire süzgeci (ör. 'Danıştay', '6. HD', 'HGK')")
    ap.add_argument("--adet", type=int, default=10, help="Gösterilecek sonuç sayısı")
    ap.add_argument("--yerel", help="Yerel karar-derlemeleri klasör yolu")
    ap.add_argument("--uzak", action="store_true", help="Yerel kopya olsa bile GitHub'dan oku")
    a = ap.parse_args()

    if a.listele:
        listele()
        return
    yerel_kok = None if a.uzak else yerel_kok_bul(a.yerel)
    if a.oku:
        md_oku(a.oku, satir=a.satir, filtre=a.filtre, adet=a.adet, yerel_kok=yerel_kok, uzak=a.uzak)
    elif a.konu:
        konu_ara(a.konu, derleme=a.derleme, tum=a.tum, adet=a.adet, yerel_kok=yerel_kok, uzak=a.uzak)
    elif a.kunye:
        kunye_ara(a.kunye, derleme=a.derleme, yil=a.yil, merci=a.merci, adet=a.adet, yerel_kok=yerel_kok, uzak=a.uzak)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
