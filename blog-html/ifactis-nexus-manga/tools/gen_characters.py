"""Create one character sheet per person in the Gemini web app (logged-in demo Chrome)."""
import sys, time, base64
from pathlib import Path
from playwright.sync_api import sync_playwright
Q=Path(__file__).resolve().parent.parent
STYLE=("Create an image: a clean manga character design sheet, modern Japanese business manga style, soft cel shading, plain white background, landscape 16:9. "
       "Show the same fictional adult character three times: full body front view, full body side view, and a large face close-up with a friendly expression. No text, no logos, no real person. Character: ")
C={
"mika":"Mika, office planner, woman about 30, black hair in a high ponytail, round red glasses, mustard yellow cardigan over a white blouse, dark gray trousers, white sneakers, holding a stack of printed spreadsheets.",
"sato":"Sato, shop floor leader, man about 50, short gray hair, gray mustache, strong build, green work jacket and green cap, dark trousers, safety shoes, holding a clipboard with paper records.",
"hoshino":"Mr. Hoshino, factory owner, man about 60, white swept-back hair, thin black rectangular glasses, navy blue vest over a light blue shirt, no tie, brown trousers.",
"phat":"Phat, software company employee, man about 28, short black hair with a side part, no glasses, orange hoodie, plain blue backpack, blue jeans, white sneakers.",
}
names=sys.argv[1:] or list(C)
with sync_playwright() as p:
    c=p.chromium.connect_over_cdp("http://127.0.0.1:9222").contexts[0]
    for n in names:
        pg=c.new_page(); pg.set_viewport_size({"width":1500,"height":900})
        try:
            pg.goto("https://gemini.google.com/app",timeout=60000)
            box=pg.locator("rich-textarea [contenteditable=true], div.ql-editor").first; box.wait_for(timeout=30000)
            box.click(); pg.keyboard.insert_text(STYLE+C[n]); pg.wait_for_timeout(600); pg.keyboard.press("Enter")
            img=None
            for _ in range(45):
                pg.wait_for_timeout(3000)
                img=pg.evaluate("""()=>{const a=[...document.querySelectorAll('img')].filter(i=>i.naturalWidth>700&&i.getBoundingClientRect().width>250&&i.closest('model-response,message-content,generated-image,single-image'));return a.length?a[a.length-1].src:null}""")
                if img: break
            pg.wait_for_timeout(3000)
            if not img: print(n,"NO IMAGE",pg.url); pg.screenshot(path=str(Q/"characters"/f"_fail-{n}.png")); print(pg.inner_text("body")[-600:]); continue
            el=pg.locator(f'img[src="{img}"]').last
            try:
                d=pg.evaluate("""async u=>{const b=await (await fetch(u)).blob();return await new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result);f.readAsDataURL(b)})}""",img)
                (Q/"characters"/f"{n}.png").write_bytes(base64.b64decode(d.split(",",1)[1])); how="original"
            except Exception:
                pg.mouse.move(5,5)
                pg.evaluate("""u=>{const i=[...document.querySelectorAll('img')].filter(x=>x.src===u).pop();const k=i.cloneNode();k.id='shot';k.style.cssText='position:fixed;left:0;top:0;width:1456px;height:auto;z-index:2147483647;border-radius:0;opacity:1;background:#fff';document.body.appendChild(k)}""",img)
                pg.wait_for_timeout(1200); pg.locator("#shot").screenshot(path=str(Q/"characters"/f"{n}.png")); how="screenshot"
            print(n,"ok",how)
        finally: pg.close()
