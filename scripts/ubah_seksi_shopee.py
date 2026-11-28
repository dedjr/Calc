#!/usr/bin/env python3
"""ubah_seksi_shopee.py — ganti seksi "Rekomendasi Produk TikTok" jadi Shopee.

Sumber data: draf email terakhir dedd44315@gmail.com (subjek "List Harga Baterai
Shopee") — judul, tautan Shopee, dan foto baterai yang menempel di draf itu.
Susunan tiap kartu mengikuti draf: Judul → Link → Gambar.
"""
import re

BERKAS = "/home/dedbiznet/calc/index.html"
PRODUK = [
    ("Baterai 20Ah 12Volt Baru", "https://s.shopee.co.id/7fbkzNDDpC",
     "/produk/baterai-20ah.webp", "Baterai 12V 20Ah baru", "20Ah"),
    ("Baterai 80Ah 12Volt", "https://s.shopee.co.id/1CJrSOpnu",
     "/produk/baterai-80ah.webp", "Baterai 12V 80Ah", "80Ah"),
    ("Baterai 100Ah 12Volt Baru", "https://s.shopee.co.id/114r31rC32",
     "/produk/baterai-100ah.webp", "Baterai 12V 100Ah baru", "100Ah"),
    ("Baterai 105Ah 12Volt Baru", "https://s.shopee.co.id/qlQqrfjiV",
     "/produk/baterai-105ah.webp", "Baterai 12V 105Ah baru", "105Ah"),
    ("Baterai 200Ah 12Volt", "https://s.shopee.co.id/2qWVEasheM",
     "/produk/baterai-200ah.webp", "Baterai 12V 200Ah", "200Ah"),
]

KARTU = """                <a href="{link}" target="_blank" rel="noopener noreferrer nofollow sponsored"
                   class="group bg-slate-800/50 border border-slate-700 rounded-2xl overflow-hidden hover:border-orange-400 transition-all hover:shadow-lg hover:shadow-orange-500/20">
                    <div class="relative aspect-square bg-slate-700 overflow-hidden">
                        <img src="{gambar}" alt="{alt}" width="900" height="895" loading="lazy" decoding="async"
                             class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300">
                        <div class="absolute inset-0 bg-gradient-to-t from-black/40 to-transparent"></div>
                    </div>
                    <div class="p-4">
                        <h3 class="font-bold text-slate-200 text-sm mb-2 line-clamp-2 group-hover:text-orange-400 transition-colors">
                            {judul}
                        </h3>
                        <p class="text-xs text-slate-500 mb-3">Shopee &middot; Baterai 12 Volt</p>
                        <div class="flex items-center justify-between">
                            <span class="text-orange-400 font-semibold text-sm">Lihat Produk &rarr;</span>
                            <span class="inline-block px-3 py-1 bg-orange-500/20 text-orange-400 rounded-lg text-xs font-medium">{badge}</span>
                        </div>
                    </div>
                </a>
"""

kartu_html = "".join(KARTU.format(link=l, gambar=g, judul=j, alt=a, badge=b)
                     for j, l, g, a, b in PRODUK)

BARU = """        <!-- REKOMENDASI PRODUK SHOPEE -->
        <section id="shopeeSection" class="bg-gradient-to-br from-slate-900/60 to-slate-800/40 backdrop-blur-sm border border-slate-800 rounded-3xl p-5 sm:p-8 md:p-10 mb-8">
            <h2 class="text-2xl sm:text-3xl md:text-4xl font-bold text-center mb-2 text-white">
                \U0001F6D2 Rekomendasi Produk Shopee
            </h2>
            <p class="text-center text-slate-400 mb-8 text-sm sm:text-base">Baterai jadi, langsung pakai &mdash; pilihan dari toko Shopee DEBATRE</p>

            <div class="text-center mb-8">
                <p class="text-slate-300 text-base leading-relaxed">
                    Berikut Rekomendasi Produk Jadi Baterai Langsung Pakai.
                </p>
            </div>

            <!-- Product Cards Grid -->
            <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
""" + kartu_html + """            </div>

            <div class="mt-8 p-4 bg-slate-800/50 rounded-2xl border border-slate-700">
                <p class="text-slate-400 text-sm text-center">
                    \U0001F4A1 <span class="font-semibold text-slate-300">Tips:</span> Gunakan hasil kalkulator di atas untuk mencari spesifikasi baterai yang tepat sesuai kebutuhan sistem Anda.
                </p>
            </div>
        </section>
"""

isi = open(BERKAS, encoding="utf-8").read()
awal = isi.index("        <!-- TOKOPEDIA CREATOR SHOWCASE SECTION -->")
# akhir seksi: penutup </section> sebelum komentar FOOTER
akhir = isi.index("<!-- FOOTER -->", awal)
potong = isi[awal:akhir]
# buang sampai </section> terakhir di dalam potongan
posisi_tutup = potong.rindex("</section>") + len("</section>\n")
isi_baru = isi[:awal] + BARU + isi[awal + posisi_tutup:]
open(BERKAS, "w", encoding="utf-8").write(isi_baru)

print("panjang lama:", len(isi), "→ baru:", len(isi_baru))
print("masih ada 'Rekomendasi Produk TikTok'?",
      "ya" if "Rekomendasi Produk TikTok" in isi_baru else "tidak")
print("jumlah tautan shopee di kartu:",
      len(re.findall(r"https://s\.shopee\.co\.id/", isi_baru)))
