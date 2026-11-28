#!/usr/bin/env python3
"""panduan_jadi_link.py — jadikan blok panduan di beranda hanya JUDUL yang bisa diklik.

Isi lengkapnya dipindah ke halaman sendiri (artikel/panduan-menghitung-baterai.html)
dan dibuka di tab baru, supaya beranda ringkas tanpa kehilangan isi untuk mesin pencari.
"""
import re

BERANDA = "/home/dedbiznet/calc/index.html"
HALAMAN = "/home/dedbiznet/calc/artikel/panduan-menghitung-baterai.html"
URL = "https://www.debatre.com/artikel/panduan-menghitung-baterai.html"

isi = open(BERANDA, encoding="utf-8").read()
awal = isi.index('        <section id="panduan"')
akhir = isi.index("</section>", awal) + len("</section>")
blok = isi[awal:akhir]

# --- ambil isi dalam seksi
dalam = blok[blok.index(">") + 1: blok.rindex("</section>")]
m = re.search(r"<h2[^>]*>(.*?)</h2>", dalam, re.S)
judul = re.sub(r"\s+", " ", m.group(1)).strip() if m else "Cara Menghitung Kebutuhan Baterai & Panel Surya"
sisa = dalam[m.end():] if m else dalam

# --- halaman baru
halaman = f"""<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="theme-color" content="#0f172a">
    <meta name="description" content="Panduan menghitung kebutuhan baterai (Ah) dan panel surya (Wp) untuk PLTS: daya alat, lama pakai, tegangan sistem, plus contoh perhitungan lengkap.">
    <title>{judul} - DEBATRE</title>
    <link rel="canonical" href="{URL}">
    <meta property="og:type" content="article">
    <meta property="og:site_name" content="DEBATRE">
    <meta property="og:locale" content="id_ID">
    <meta property="og:title" content="{judul} - DEBATRE">
    <meta property="og:description" content="Panduan menghitung kebutuhan baterai (Ah) dan panel surya (Wp) untuk PLTS, dengan contoh perhitungan lengkap.">
    <meta property="og:url" content="{URL}">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{judul} - DEBATRE">
    <meta name="twitter:description" content="Panduan menghitung kebutuhan baterai (Ah) dan panel surya (Wp) untuk PLTS.">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
    <script src="https://cdn.tailwindcss.com"></script>
    <script type="application/ld+json">{{"@context": "https://schema.org", "@type": "Article",
      "headline": "{judul}", "url": "{URL}",
      "description": "Panduan menghitung kebutuhan baterai dan panel surya untuk PLTS.",
      "inLanguage": "id", "publisher": {{"@type": "Organization", "name": "DEBATRE"}}}}</script>
</head>
<body class="bg-slate-950 text-slate-200 antialiased">
    <div class="max-w-3xl mx-auto px-4 sm:px-6 py-8 sm:py-12">
        <a href="/" class="inline-flex items-center gap-2 text-sm text-cyan-400 hover:text-cyan-300 mb-6">
            &larr; Kembali ke kalkulator
        </a>
        <article class="bg-slate-900/60 backdrop-blur-sm border border-slate-800 rounded-3xl p-5 sm:p-8 md:p-10">
            <h1 class="text-2xl sm:text-3xl md:text-4xl font-bold text-white mb-4">{judul}</h1>
            {sisa.strip()}
        </article>
        <div class="mt-8 text-center">
            <a href="/" class="inline-block px-6 py-3 rounded-xl bg-cyan-500 hover:bg-cyan-400 text-slate-950 font-bold transition">
                Buka Kalkulator PLTS
            </a>
        </div>
        <p class="text-center text-slate-500 text-xs mt-8">&copy; <span id="ty"></span> DEBATRE. Dibuat untuk edukasi energi terbarukan.</p>
    </div>
    <script>document.getElementById('ty').textContent = new Date().getFullYear();</script>
</body>
</html>
"""
open(HALAMAN, "w", encoding="utf-8").write(halaman)

# --- beranda: ganti jadi kartu judul yang bisa diklik (tab baru)
KARTU = f"""        <!-- PANDUAN: cukup judul, isi lengkap di halaman sendiri -->
        <a href="/artikel/panduan-menghitung-baterai.html" target="_blank" rel="noopener"
           class="group block bg-slate-900/60 backdrop-blur-sm border border-slate-800 rounded-3xl p-5 sm:p-8 mb-8 hover:border-cyan-400 hover:bg-slate-900/80 transition">
            <h2 class="text-2xl sm:text-3xl font-bold text-white group-hover:text-cyan-400 transition-colors">
                {judul}
                <span class="inline-block align-middle text-cyan-400 text-xl ml-1">&nearr;</span>
            </h2>
            <p class="text-slate-400 text-sm mt-2">Buka di tab baru</p>
        </a>"""

baru = isi[:awal] + KARTU + isi[akhir:]
open(BERANDA, "w", encoding="utf-8").write(baru)

print("judul dipakai :", judul)
print("beranda       :", len(isi), "→", len(baru), "karakter")
print("halaman baru  :", len(halaman), "karakter")
print("sisa <h3> di beranda:", baru[:baru.index("<!-- FOOTER")].count("<h3"))
