#!/usr/bin/env python3
"""İBB'nin ilan ettiği imar planı ve plan değişikliklerini arar (yalnız İstanbul).

Kaynak: ibb.istanbul/ibb/imar-planlari sayfasının kullandığı açık API
(webapi.ibb.istanbul/api/imar-planlari, anahtar istemez). Yalnız İBB'nin askıya
çıkardığı planları gösterir; ilçe belediyesi planları ve parselin yürürlükteki
plan notları için imar durumu belgesi gerekir.

Örnekler:
  python3 ibb_plan_ara.py --ilce KAĞITHANE --ada 8688
  python3 ibb_plan_ara.py --ilce ESENLER --mahalle ATIŞALANI
  python3 ibb_plan_ara.py --askida 2026-12-09
  python3 ibb_plan_ara.py --metin "riskli yap" --adet 20
"""
import argparse
import json
import urllib.parse
import urllib.request

API = "https://webapi.ibb.istanbul/api/imar-planlari/"
SITE = "https://ibb.istanbul"


def ara(a):
    p = [
        ("sort", "ilkIlanTarihi:desc"),
        ("pagination[pageSize]", str(a.adet)),
        ("populate[0]", "ilce"),
        ("populate[1]", "mahalle"),
        ("populate[2]", "olcek"),
        ("populate[3]", "dosya"),
        ("locale", "tr"),
    ]
    if a.ilce:
        p.append(("filters[ilce][title][$eq]", a.ilce.upper()))
    if a.mahalle:
        p.append(("filters[mahalle][title][$eq]", a.mahalle.upper()))
    if a.ada:
        # ada alanı boş olabiliyor; açıklamada da geçer
        p += [("filters[$or][0][ada][$eq]", a.ada),
              ("filters[$or][1][aciklama][$containsi]", f"{a.ada} ada")]
    if a.metin:
        p.append(("filters[aciklama][$containsi]", a.metin))
    if a.askida:
        p += [("filters[ilkIlanTarihi][$lte]", a.askida),
              ("filters[ilanBitisTarihi][$gte]", a.askida)]
    url = API + "?" + urllib.parse.urlencode(p)
    req = urllib.request.Request(url, headers={"User-Agent": "tasinmaz-hukuku/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ilce")
    ap.add_argument("--mahalle")
    ap.add_argument("--ada")
    ap.add_argument("--metin", help="açıklamada geçen ifade")
    ap.add_argument("--askida", metavar="YYYY-AA-GG", help="bu tarihte askıda olanlar")
    ap.add_argument("--adet", type=int, default=10)
    a = ap.parse_args()
    d = ara(a)
    if "error" in d:
        raise SystemExit(f"API hatası: {d['error']}")
    print(f"toplam {d['meta']['pagination']['total']} kayıt (en yeni ilan önce)\n")
    for x in d["data"]:
        t = x["attributes"]
        ilce = (t.get("ilce") or {}).get("data") or {}
        mah = (t.get("mahalle") or {}).get("data") or {}
        olc = ", ".join(o["attributes"]["title"] for o in ((t.get("olcek") or {}).get("data") or []))
        dos = ((t.get("dosya") or {}).get("data") or {}).get("attributes") or {}
        print(f"- tasdik {t.get('tasdikTarihi')} | askı {t.get('ilkIlanTarihi')} → {t.get('ilanBitisTarihi')} | "
              f"{ilce.get('attributes', {}).get('title', '')}/{mah.get('attributes', {}).get('title', '')} | {olc}")
        print(f"  {t.get('aciklama')}")
        if dos.get("url"):
            print(f"  dosya: {SITE}{dos['url']} ({dos.get('ext')}, {dos.get('size')} KB)")
        print(f"  ilan: {SITE}/ibb/imar-planlari/{t.get('slug')}")


if __name__ == "__main__":
    main()
