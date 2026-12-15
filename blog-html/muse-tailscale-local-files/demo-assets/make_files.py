"""Create fictional demo files (no real company or customer data)."""
import csv, random
from pathlib import Path
random.seed(12)
W = Path(__file__).parent / "workspace"; I = W / "inbox"
items = ["Desk lamp", "Notebook", "USB cable", "Monitor arm", "Keyboard"]
for m in (9, 10, 11):
    with open(I / f"sales_2026-{m:02d}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["date", "item", "qty", "unit_price_usd"])
        for _ in range(40):
            w.writerow([f"2026-{m:02d}-{random.randint(1,28):02d}", random.choice(items), random.randint(1, 9), random.choice([5, 12, 25, 40, 60])])
(I / "meeting notes (final) v2.txt").write_text("Project Bluebird (fictional) weekly sync\n- An: finish login screen by 18 Dec\n- Binh: write test cases, blocked by missing API spec\n- Chi: send API spec to Binh by 16 Dec\n- Decision: demo moved to 22 Dec\n", encoding="utf-8")
(I / "IMG_0001 todo.txt").write_text("buy printer paper\nrenew demo domain\nback up photos\n", encoding="utf-8")
(I / "app.log").write_text("".join(f"2026-12-10 09:{i:02d}:00 {'ERROR db timeout' if i % 9 == 4 else 'INFO request ok'}\n" for i in range(60)), encoding="utf-8")
(W / "README.txt").write_text("Fictional files for the Muse + Tailscale demo.\n", encoding="utf-8")
print(*sorted(p.relative_to(W).as_posix() for p in W.rglob("*") if p.is_file()), sep="\n")
