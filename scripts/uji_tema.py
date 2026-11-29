#!/usr/bin/env python3
"""uji_tema.py — cek warna latar baru di halaman (harus abu gelap, bukan hitam pekat)."""
from playwright.sync_api import sync_playwright

HAL = ["/index.html", "/artikel/panduan-menghitung-baterai.html", "/artikel/artikel-1.html"]
BASE = "http://172.17.0.1:8089"

with sync_playwright() as p:
    b = p.chromium.connect_over_cdp("http://127.0.0.1:9223")
    ctx = b.contexts[0] if b.contexts else b.new_context()
    pg = ctx.new_page()
    for h in HAL:
        pg.goto(BASE + h, timeout=60000, wait_until="domcontentloaded")
        pg.wait_for_timeout(2000)
        w = pg.evaluate("""() => {
            const b = getComputedStyle(document.body).backgroundColor;
            const panel = document.querySelector('section');
            return {body: b,
                    panel: panel ? getComputedStyle(panel).backgroundColor : '-',
                    border: panel ? getComputedStyle(panel).borderColor : '-'};
        }""")
        print(f"{h:44s} body {w['body']:22s} panel {w['panel']:22s} garis {w['border']}")
    pg.close()
