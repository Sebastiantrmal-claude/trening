#!/usr/bin/env python3
"""Vloží navrh/katalog-cviku.json do app/index.html (mezi značky /*@@CATALOG*/ ... /*CATALOG@@*/).
Spouštět po každé změně katalogu:  python3 app/tools/embed_catalog.py  (z /mnt/project-files/)
"""
import json, re, sys, pathlib

root = pathlib.Path(__file__).resolve().parents[2]
cat_path = root / 'navrh' / 'katalog-cviku.json'
html_path = root / 'app' / 'index.html'

catalog = json.loads(cat_path.read_text(encoding='utf-8'))
blob = json.dumps(catalog, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
html = html_path.read_text(encoding='utf-8')
new, n = re.subn(r'/\*@@CATALOG\*/.*?/\*CATALOG@@\*/', lambda m: '/*@@CATALOG*/' + blob + '/*CATALOG@@*/', html, flags=re.S)
if n != 1:
    sys.exit('Značka katalogu nenalezena (nebo je víckrát).')
html_path.write_text(new, encoding='utf-8')
print(f'OK: katalog v{catalog.get("catalogVersion")} vložen ({len(blob)} znaků).')
