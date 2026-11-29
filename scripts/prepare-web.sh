#!/usr/bin/env bash
# โหลดไลบรารี (jszip, pdf.js) มาเก็บในแอพให้ใช้ออฟไลน์ได้ แล้วเตรียมทุกหน้า
set -e
cd "$(dirname "$0")/.."
mkdir -p docs/lib
fetch() { [ -s "docs/lib/$2" ] || curl -fsSL --retry 3 "$1" -o "docs/lib/$2" || { echo "  ⚠ โหลด $2 ไม่ได้ (จะใช้ CDN แทน)"; rm -f "docs/lib/$2"; }; }
fetch https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js jszip.min.js
fetch https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js pdf.min.js
fetch https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js pdf.worker.min.js
python3 scripts/prepare-web.py
