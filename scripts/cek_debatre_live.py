#!/usr/bin/env python3
"""cek_debatre_live.py — verifikasi seksi Shopee sudah tayang di debatre.com."""
import urllib.request

from playwright.sync_api import sync_playwright

UA = {"User-Agent": "Mozilla/5.0 Chrome/131"}
with sync_playwright() as p:
    b = p.chromium.connect_over_cdp("http://127.0.0.1:9223")
    ctx = b.contexts[0] if b.contexts else b.new_context()
    pg = ctx.new_page()
    pg.goto("https://debatre.com/", timeout=60000, wait_until="domcontentloaded")
    pg.wait_for_timeout(5000)
    try:
        pg.evaluate("() => document.getElementById('shopeeSection')?.scrollIntoView({block:'center'})")
        pg.wait_for_timeout(3500)
    except Exception:                                       # noqa: BLE001
        pass
    judul = pg.eval_on_selector_all("h2", "els=>els.map(e=>e.innerText.trim())")
    print("judul h2 tayang:")
    for j in judul:
        print("  ·", j[:70])
    kartu = pg.eval_on_selector_all(
        "#shopeeSection a[href*='shopee']",
        "els=>els.map(e=>({href:e.href, judul:(e.querySelector('h3')||{}).innerText, "
        "img:e.querySelector('img').currentSrc, ok:(()=>{const i=e.querySelector('img');"
        "return i.complete&&i.naturalWidth>0})()}))")
    print(f"\nkartu Shopee: {len(kartu)}")
    for i, k in enumerate(kartu, start=1):
        print(f"  {i}. {k['judul'][:32]:34s} gambar {'OK' if k['ok'] else 'GAGAL'} · {k['href']}")
    print("masih ada teks TikTok di halaman?",
          "ya" if any("tiktok" in j.lower() for j in judul) else "tidak (bersih)")
    pg.close()

print("\ncek berkas gambar langsung:")
for n in ("baterai-20ah", "baterai-80ah", "baterai-100ah", "baterai-105ah", "baterai-200ah"):
    url = f"https://debatre.com/produk/{n}.webp"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45) as r:
            isi = r.read()
            print(f"  {n}.webp → http {r.status} · {r.headers.get('content-type')} · "
                  f"{len(isi)/1024:.0f} KB")
    except Exception as e:                                  # noqa: BLE001
        print(f"  {n}.webp → GAGAL {str(e)[:60]}")
