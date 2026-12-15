from pathlib import Path
from playwright.sync_api import sync_playwright
H=Path(__file__).resolve().parent
with sync_playwright() as p:
    pg=p.chromium.connect_over_cdp("http://127.0.0.1:9222").contexts[0].new_page(); pg.set_viewport_size({"width":1200,"height":1600}); pg.goto((H/"charts.html").as_uri())
    for s in pg.query_selector_all("section"): s.screenshot(path=str(H/"images"/(s.get_attribute("id")+".png")))
    pg.screenshot(path=str(H/"images"/"_all.png"),full_page=True); pg.close()
