#!/usr/bin/env python3
"""uji_seksi_shopee.py — buka debatre.com (lokal) dan pastikan seksi Shopee benar."""
from playwright.sync_api import sync_playwright

URL = "http://172.17.0.1:8089/index.html"  # dari dalam container fb-browser
with sync_playwright() as p:
    b = p.chromium.connect_over_cdp("http://127.0.0.1:9223")
    ctx = b.contexts[0] if b.contexts else b.new_context()
    pg = ctx.new_page()
    pg.goto(URL, timeout=60000, wait_until="domcontentloaded")
    pg.wait_for_timeout(4000)

    judul = pg.eval_on_selector_all("h2", "els=>els.map(e=>e.innerText.trim())")
    print("judul h2 di halaman:")
    for j in judul:
        print("  ·", j[:70])

    kartu = pg.eval_on_selector_all(
        "#shopeeSection a[href*='shopee']",
        "els=>els.map(e=>({href:e.href, judul:(e.querySelector('h3')||{}).innerText, "
        "img:(e.querySelector('img')||{}).currentSrc}))")
    print(f"\nkartu Shopee: {len(kartu)}")
    for i, k in enumerate(kartu, start=1):
        print(f"  {i}. {(k.get('judul') or '')[:36]:38s} {k.get('href')}")
        print(f"     gambar: {k.get('img')}")

    gagal = pg.evaluate("""() => [...document.querySelectorAll('#shopeeSection img')]
        .filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src)""")
    print("\ngambar gagal dimuat:", gagal if gagal else "tidak ada")
    pg.close()
