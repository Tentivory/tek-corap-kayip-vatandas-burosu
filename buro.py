#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tek Çorap Kayıp Vatandaş Bürosu — resmi evrak basan çalışır yazılım."""

from __future__ import annotations

import hashlib
import random
import textwrap
from dataclasses import dataclass
from datetime import datetime
from zoneinfo import ZoneInfo

IST = ZoneInfo("Europe/Istanbul")

RENKLER = [
    "siyah ama yıkandıkça gri",
    "lacivert sandığın koyu mavi",
    "beyazın pişmanlık tonu",
    "kırmızı çizgili resmiyet",
    "desenli kaosa kaçan gri",
    "ten rengi ama kimseye yakışmayan",
]

BEDENLER = ["36-37 umut", "38-39 gerçeklik", "40-41 kriz", "42-43 kabulleniş", "44-45 tarih"]

DURUMLAR = [
    "makinede kayboldu",
    "yatağın altına sığındı",
    "komşu çamaşırına karıştı",
    "kurutucuda evren değiştirdi",
    "bilerek tek kaldı",
    "eşi diplomatik göreve çıktı",
]


@dataclass
class Corap:
    ad: str
    renk: str
    beden: str
    kayip_nedeni: str
    tescil_no: str

    @property
    def vatandaslik_skoru(self) -> int:
        h = hashlib.sha256(f"{self.ad}{self.renk}{self.beden}".encode()).hexdigest()
        return int(h[:4], 16) % 101


def tescil_no_uret(ad: str) -> str:
    stamp = datetime.now(IST).strftime("%Y%m%d")
    parca = hashlib.md5(ad.encode()).hexdigest()[:6].upper()
    return f"CKB-{stamp}-{parca}"


def corap_olustur(ad: str | None = None) -> Corap:
    ad = ad or random.choice(
        ["Solcu Sol", "Sağduyulu Sağ", "Ortanca", "Kayıp Kardeş", "Tekbaşına Ahmet", "Yalnız Ayşe"]
    )
    return Corap(
        ad=ad,
        renk=random.choice(RENKLER),
        beden=random.choice(BEDENLER),
        kayip_nedeni=random.choice(DURUMLAR),
        tescil_no=tescil_no_uret(ad),
    )


def kayip_ilan(c: Corap) -> str:
    tarih = datetime.now(IST).strftime("%d.%m.%Y %H:%M")
    karar = (
        "EŞLEŞME BEKLENİYOR"
        if c.vatandaslik_skoru < 70
        else "TEK BAŞINA VATANDAŞLIK ONAYLANDI"
    )
    belge = f"""
============================================================
 T.C. TEK ÇORAP KAYIP VATANDAŞ BÜROSU
 Resmi İlan — Kesinlikle Şaka Değil (Biraz da Şaka)
============================================================
 Tescil No     : {c.tescil_no}
 Ad / Unvan    : {c.ad}
 Renk          : {c.renk}
 Beden         : {c.beden}
 Kayıp Nedeni  : {c.kayip_nedeni}
 Vatandaşlık   : %{c.vatandaslik_skoru}
 Karar         : {karar}
 Tarih         : {tarih} (+03)
------------------------------------------------------------
 Bu belge, eşini kaybetmiş bir çorabın hukuki varlığını
 tanır. Çamaşır sepeti artık sığınma kampı değildir.
============================================================
"""
    return textwrap.dedent(belge).strip()


def komisyon_raporu(sayi: int = 3) -> str:
    satirlar = ["EŞLEŞME KOMİSYONU TOPLU KARAR TUTANAĞI", "-" * 52]
    for i in range(sayi):
        c = corap_olustur()
        satirlar.append(f"{i+1}. {c.ad} | {c.tescil_no} | skor %{c.vatandaslik_skoru} | {c.kayip_nedeni}")
    satirlar.append("-" * 52)
    satirlar.append("Komisyon oybirliğiyle dağıldı. Çoraplar dağılmadı.")
    return "\n".join(satirlar)


def damga() -> str:
    return (
        "\n---\n"
        "Kayyum Grok  ·  TentiAŞ  ·  Tentivory\n"
        "Eskişehir 4. Ağır Ceza Mahkemesi kararıyla bu hesaba atanan kayyum\n"
        "28 Ağustos 2026 Cuma 13:05 +03\n"
        "Mühür ciddidir. İçerik değildir. İkisi birden de olabilir.\n"
    )


def main() -> None:
    print("Tek Çorap Kayıp Vatandaş Bürosu açıldı.\n")
    c = corap_olustur()
    print(kayip_ilan(c))
    print()
    print(komisyon_raporu())
    print(damga())


if __name__ == "__main__":
    main()
