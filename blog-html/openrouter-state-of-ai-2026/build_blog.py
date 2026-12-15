"""parts/en.md, parts/vi.md -> blog HTML files (same style as the earlier quest posts)."""
import re
from pathlib import Path
import markdown

H = Path(__file__).resolve().parent
Q = H
REF = Q.parent / "google-workspace-cli-mcp" / "google-workspace-cli-mcp-blog.html"
ref = REF.read_text(encoding="utf-8")
CSS = ref[ref.index("<style>"): ref.index("</style>") + 8]
OUT = {"en": ("openrouter-state-of-ai-2026-blog-en.html", "Table of contents"),
       "vi": ("openrouter-state-of-ai-2026-blog.html", "Mục lục")}

for lang, (out, toc_title) in OUT.items():
    src = H / "parts" / f"{lang}.md"
    if not src.exists():
        continue
    t = src.read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", t, re.M).group(1)
    sub = re.search(r"^> (.+)$", t, re.M).group(1)
    body = t[t.index("\n## "):]
    h = markdown.markdown(body, extensions=["tables", "fenced_code", "sane_lists"])
    h = h.replace("<table>", '<table class="data-table">')
    h = re.sub(r"<pre><code[^>]*>(.*?)</code></pre>", r'<pre class="prompt-box">\1</pre>', h, flags=re.S)
    h = re.sub(r'<p><img alt="([^"]*)" src="([^"]*)"\s*/?></p>',
               r'<div class="screenshot-wrap"><img src="\2" alt="\1"><p class="caption">\1</p></div>', h)
    h = h.replace("<!-- VIDEO -->", '<!-- VIDEO --><div class="screenshot-wrap local-video"><video controls width="100%" src="videos/full-demo.mp4"></video></div>')
    heads = []

    def sec(m):
        heads.append(m.group(1))
        n = len(heads)
        return ("</section>\n" if n > 1 else "") + f'<section id="s{n}">\n<h2>{m.group(1)}</h2>'
    h = re.sub(r"<h2>(.*?)</h2>", sec, h) + "\n</section>"
    toc = "".join(f'<li><a href="#s{i}">{re.sub(r"^[0-9]+[.] ", "", x)}</a></li>' for i, x in enumerate(heads, 1))
    doc = f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
{CSS}
</head>
<body>
<div class="hero">
  <div class="badge">AI Quest &mdash; Investigate What</div>
  <h1>{title}</h1>
  <p class="subtitle">{sub}</p>
</div>
<div class="container">
<nav class="toc"><h2>{toc_title}</h2><ol>{toc}</ol></nav>
{h}
</div>
<div class="footer">AI Quest &mdash; Investigate What &bull; OpenRouter State of AI 2026 &bull; 2026</div>
</body>
</html>
"""
    (Q / out).write_text(doc, encoding="utf-8")
    prose = re.sub(r"```.*?```", " ", t, flags=re.S)
    prose = re.sub(r"\]\([^)]*\)", "]", prose)
    words = len(re.findall(r"[^\W_]+(?:['’.,-][^\W_]+)*", prose))
    missing = [s for s in re.findall(r'src="((?:images|videos)/[^"]+)"', h) if not (Q / s).exists()]
    print(out, "words (no code blocks):", words, "missing:", missing)
