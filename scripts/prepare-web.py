#!/usr/bin/env python3
"""เตรียมทุกหน้าใน docs/ : ใส่ shim, ใส่ footer 'Made with 🩷 by Mimee', ปุ่ม 🏠, และชี้ไลบรารีไปไฟล์ในเครื่อง (ทำซ้ำได้ ไม่ซ้อน)"""
import glob, os, re

FOOT = "Made with 🩷 by Mimee"
LIBS = {
    "https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js": "lib/jszip.min.js",
    "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js": "lib/pdf.min.js",
    "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js": "lib/pdf.worker.min.js",
}
CSS = ('<style id="mimee-css">'
 '#mimee-foot{text-align:center;padding:22px 12px calc(26px + env(safe-area-inset-bottom,0px))}'
 '#mimee-foot span{display:inline-block;background:#fff0f7;color:#c21f77;border:1.5px solid #ffc4de;border-radius:999px;padding:6px 16px;'
 'font:600 14px/1.4 Prompt,"IBM Plex Sans Thai",system-ui,sans-serif}'
 '#mimee-home{position:fixed;left:12px;bottom:calc(12px + env(safe-area-inset-bottom,0px));z-index:2147482000;width:44px;height:44px;'
 'border-radius:50%;display:flex;align-items:center;justify-content:center;background:#fff;border:2px solid #ffb3d6;'
 'box-shadow:0 2px 10px rgba(0,0,0,.25);font-size:22px;text-decoration:none}'
 '</style>')

for p in sorted(glob.glob("docs/*.html")):
    name = os.path.basename(p)
    s = open(p, encoding="utf-8").read()
    o = s
    # 1) รวมข้อความเครดิตเดิมให้เป็นข้อความเดียวกัน
    s = re.sub(r"Made with\s*(?:🩷|♥|❤️?|&hearts;|&#9829;|&#10084;)\s*(?:by\s+)?Mimee(?:bear)?", FOOT, s)
    # 2) ไลบรารีในเครื่อง (ถ้าโหลดมาแล้ว)
    for url, local in LIBS.items():
        if os.path.exists("docs/" + local):
            s = s.replace(url, local)
    # 3) shim
    if "mimee-app.js" not in s:
        tag = '<script src="mimee-app.js"></script>'
        m = re.search(r"<meta\s+charset=[^>]*>", s, re.I)
        if m:
            s = s[:m.end()] + tag + s[m.end():]
        else:
            m = re.search(r"<!doctype[^>]*>", s, re.I)
            s = (s[:m.end()] + "\n" + tag + s[m.end():]) if m else tag + s
    # 4) footer + ปุ่มกลับเมนู
    extra = ""
    if "mimee-css" not in s:
        extra += CSS
    if FOOT not in s:
        extra += '<div id="mimee-foot"><span>%s</span></div>' % FOOT
    if name != "index.html" and 'id="mimee-home"' not in s:
        extra += '<a id="mimee-home" href="index.html" aria-label="กลับเมนู">🏠</a>'
    if extra:
        idx = s.lower().rfind("</body>")
        s = (s[:idx] + extra + s[idx:]) if idx >= 0 else s + "\n" + extra + "\n"
    if s != o:
        open(p, "w", encoding="utf-8").write(s)
        print("  ✓ เตรียม", p)
print("  เสร็จ: footer =", FOOT)
