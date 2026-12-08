import sys, html, subprocess, os
body = open(sys.argv[1]).read().strip(); out = sys.argv[2]
paras = "".join(f"<p>{html.escape(p).replace(chr(10),'<br>')}</p>" for p in body.split("\n\n"))
doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>@page{{size:A4;margin:22mm 22mm}}
body{{font-family:'DejaVu Sans',Arial,sans-serif;font-size:10.2pt;line-height:1.5;color:#1a1a1a}}
.h{{border-bottom:1.2px solid #1f4e79;padding-bottom:6px;margin-bottom:18px}} .h b{{font-size:15pt}} .h div{{font-size:8.8pt;color:#333}}</style></head><body>
<div class="h"><b>Dawit (David) Abdisa</b><div>Suzhou, China · +86 132-3517-8205 · davidabdisa40@gmail.com<br>linkedin.com/in/helloworldceo · github.com/Helloworldceo · dawit-abdisa.netlify.app</div></div>
<p>8 December 2026</p>{paras}</body></html>"""
h = out.replace(".pdf", ".html"); open(h, "w").write(doc)
subprocess.run(["google-chrome","--headless","--no-sandbox","--disable-gpu","--no-pdf-header-footer",f"--print-to-pdf={out}",h],check=True,capture_output=True); os.remove(h)
