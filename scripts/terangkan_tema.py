#!/usr/bin/env python3
"""terangkan_tema.py — naikkan tema gelap debatre.com satu tingkat (hitam → abu gelap).

Hasil akhir yang dituju:
  latar halaman : #020617 (hitam pekat) → #0f172a (abu gelap, ±hitam 80%)
  panel/kartu   : satu tingkat lebih terang dari latar supaya terlihat sebagai kartu
  kotak isian   : sedikit lebih gelap dari panel (kesan masuk ke dalam)
  garis tepi    : #1e293b → #334155

Aturan penggantian memakai regex dengan pembatas supaya TIDAK memotong kelas
varian (mis. "bg-slate-900/95" tidak boleh jadi "bg-slate-800/60/95").
"""
import glob
import re

BERKAS = ["/home/dedbiznet/calc/index.html"] + sorted(
    glob.glob("/home/dedbiznet/calc/artikel/*.html"))

# (pola, pengganti) — dijalankan berurutan; pola memakai (?![/\w-]) sebagai pembatas
LANGKAH = [
    (r"bg-slate-950/95(?![/\w-])", "bg-slate-800/80"),      # header lengket
    (r"bg-slate-950/75(?![/\w-])", "bg-slate-800/75"),      # tombol carousel
    (r"bg-slate-950(?![/\w-])", "bg-slate-900/80"),         # kotak isian / inset
    (r"bg-slate-900/60(?![/\w-])", "bg-slate-800/60"),      # panel seksi
    (r"from-slate-900/60(?![/\w-])", "from-slate-800/70"),
    (r"to-slate-800/40(?![/\w-])", "to-slate-700/40"),
    (r"bg-slate-800/50(?![/\w-])", "bg-slate-700/50"),      # kartu produk
    (r"border-slate-800(?![/\w-])", "border-slate-700"),
]

total: dict[str, int] = {}
for jalur in BERKAS:
    isi = open(jalur, encoding="utf-8").read()
    asli = isi

    # 1) latar halaman: hanya di tag <body>
    def ganti_body(m: re.Match) -> str:
        return m.group(0).replace("bg-slate-950", "bg-slate-900", 1)

    isi = re.sub(r'<body[^>]*>', ganti_body, isi, count=1)

    # 2) selebihnya
    for pola, ganti in LANGKAH:
        isi, n = re.subn(pola, ganti, isi)
        if n:
            total[pola] = total.get(pola, 0) + n

    if isi != asli:
        open(jalur, "w", encoding="utf-8").write(isi)
        print("diubah:", jalur.split("/calc/")[-1])

print("\nringkasan:")
for pola, ganti in LANGKAH:
    if total.get(pola):
        print(f"  {pola:26s} → {ganti:18s} {total[pola]}×")

print("\nvalidasi:")
rusak = 0
for jalur in BERKAS:
    isi = open(jalur, encoding="utf-8").read()
    for k in re.findall(r"bg-slate-[a-z0-9/.-]*", isi):
        if k.count("/") > 1:
            print("  KELAS RUSAK:", jalur.split('/')[-1], k)
            rusak += 1
    m = re.search(r'<body[^>]*class="([^"]*)"', isi)
    if m and "bg-slate-950" in m.group(1):
        print("  BODY MASIH HITAM:", jalur.split('/')[-1])
        rusak += 1
print("  kelas rusak:", rusak)
