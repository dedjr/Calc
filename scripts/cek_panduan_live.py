#!/usr/bin/env python3
"""cek_panduan_live.py — verifikasi kartu judul di debatre.com + halaman panduan barunya."""
import urllib.request

from playwright.sync_api import sync_playwright

UA = {"User-Agent": "Mozilla/5.0 Chrome/131"}
with sync_playwright() as p:
    b = p.chromium.connect_over_cdp("http://127.0.0.1:9223")
    ctx = b.contexts[0] if b.contexts else b.new_context()
    pg = ctx.new_page()
    import time
    pg.goto(f"https://www.debatre.com/?cb={int(time.time())}", timeout=60000,
            wait_until="domcontentloaded")
    pg.wait_for_timeout(5000)
    kartu = pg.evaluate("""() => {
        const a = [...document.querySelectorAll('a')].find(x => (x.getAttribute('href')||'').includes('panduan-menghitung'));
        if (!a) return null;
        return {href: a.getAttribute('href'), target: a.getAttribute('target'),
                rel: a.getAttribute('rel'),
                judul: (a.querySelector('h2')||{}).innerText,
                panjang_teks: a.innerText.trim().length};
    }""")
    print("kartu di beranda:", kartu)
    print("jumlah <h3> di beranda:", pg.eval_on_selector_all("h3", "els=>els.length"))

    # buka kartu seperti klik pengguna (tab baru)
    hasil = None
    if kartu:
        with ctx.expect_page() as tab_baru:
            pg.click("a[href*='panduan-menghitung']")
            hasil = tab_baru.value
            hasil.wait_for_load_state("domcontentloaded")
            hasil.wait_for_timeout(2000)
        print("\ntab baru terbuka:", hasil.url)
        print("  judul:", hasil.title())
        print("  h1   :", hasil.inner_text("h1")[:70])
        print("  h3   :", hasil.eval_on_selector_all("h3", "els=>els.length"),
              "· li:", hasil.eval_on_selector_all("li", "els=>els.length"))
        hasil.close()
    pg.close()

print("\ncek langsung:")
for u in ("https://debatre.com/artikel/panduan-menghitung-baterai.html",
          "https://debatre.com/sitemap.xml"):
    with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=45) as r:
        isi = r.read().decode("utf-8", "ignore")
    print(f"  {u} → http {r.status} · {len(isi)} karakter")
    if u.endswith("sitemap.xml"):
        print("    memuat halaman panduan:", "ya" if "panduan-menghitung" in isi else "TIDAK")
