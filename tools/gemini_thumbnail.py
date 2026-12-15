"""Create a blog thumbnail in the Gemini web app: gemini_thumbnail.py <out.png> <prompt.txt> [reference image ...]"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
out, prompt, refs = sys.argv[1], Path(sys.argv[2]).read_text(encoding="utf-8").strip(), [str(Path(x).resolve()) for x in sys.argv[3:]]
FIND = """()=>{const a=[...document.querySelectorAll('img')].filter(i=>i.naturalWidth>700&&i.getBoundingClientRect().width>250&&i.closest('model-response,message-content,generated-image,single-image'));return a.length?a[a.length-1].src:null}"""
with sync_playwright() as p:
    c = p.chromium.connect_over_cdp("http://127.0.0.1:9222").contexts[0]
    pg = c.new_page(); pg.set_viewport_size({"width": 1500, "height": 900})
    try:
        pg.goto("https://gemini.google.com/u/1/app?hl=en", timeout=60000); pg.wait_for_timeout(5000)
        b = pg.get_by_role("button", name="Chat", exact=True)
        if b.count(): b.first.click()
        if refs:
            pg.get_by_role("button", name="Upload & tools").click(); pg.wait_for_timeout(2000)
            with pg.expect_file_chooser(timeout=15000) as fc: pg.locator("text=/^Upload files/ >> visible=true").first.click()
            fc.value.set_files(refs); pg.wait_for_timeout(9000)
        pg.locator("rich-textarea [contenteditable=true], div.ql-editor").first.click(); pg.keyboard.insert_text(prompt); pg.wait_for_timeout(800)
        pg.locator("button[aria-label='Send message']:visible").first.click()
        img = None
        for _ in range(50):
            pg.wait_for_timeout(3000); img = pg.evaluate(FIND)
            if img: break
        if not img: print("NO IMAGE"); print(pg.inner_text("body")[-500:]); sys.exit(1)
        pg.wait_for_timeout(3000); pg.mouse.move(5, 5)
        pg.evaluate("""u=>{const i=[...document.querySelectorAll('img')].filter(x=>x.src===u).pop();const k=i.cloneNode();k.id='shot';k.style.cssText='position:fixed;left:0;top:0;width:1456px;height:auto;max-width:none;max-height:none;z-index:2147483647;border-radius:0;opacity:1';document.body.appendChild(k)}""", img)
        pg.wait_for_timeout(1200); pg.locator("#shot").screenshot(path=out); print("ok", out)
    finally: pg.close()
