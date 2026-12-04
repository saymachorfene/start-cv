#!/usr/bin/env python3
"""À lancer après TOUTE modification du JavaScript de index.html :
   recalcule les empreintes SHA-256 des scripts et met à jour la politique CSP
   dans index.html, _headers et vercel.json.   Usage : python3 rehash.py"""
import re, hashlib, base64
html = open('index.html', encoding='utf-8').read()
scripts = re.findall(r'<script>(.*?)</script>', html, re.S)
hashes = ["'sha256-" + base64.b64encode(hashlib.sha256(t.encode('utf-8')).digest()).decode() + "'" for t in scripts]
new = "script-src " + " ".join(hashes) + ";"
pat = re.compile(r"script-src (?:'sha256-[^']+'\s*)+;")
for f in ('index.html', '_headers', 'vercel.json'):
    try:
        t = open(f, encoding='utf-8').read()
    except FileNotFoundError:
        continue
    t2, n = pat.subn(new, t)
    open(f, 'w', encoding='utf-8').write(t2)
    print(f, 'mis à jour' if n else 'aucune CSP trouvée')
