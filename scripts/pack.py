#!/usr/bin/env python3
"""Packt eine heruntergeladene Kopie des Sefaria-Exports (scripts/download.py) in ZIP-Archive unter 95 MB
(GitHub nimmt im Repository keine Dateien über 100 MB). Ein Bereich, dessen Archiv zu groß wird, wird nach Unterordnern
aufgeteilt, bis jedes Archiv passt. Die Pfade im Archiv sind Sefarias Pfade (json/…, links/…, schemas/…).
Aufruf: python3 scripts/pack.py QUELLE ZIEL  (QUELLE: Ordner mit json/ links/ schemas/ misc/)"""
import os, re, sys, zipfile
SRC, OUT = sys.argv[1], sys.argv[2]
LIMIT = 95_000_000
os.makedirs(OUT, exist_ok=True)
def files(d):
    for r, _, fs in sorted(os.walk(d)):
        for f in sorted(fs): yield os.path.join(r, f)
def zname(rel): return re.sub(r'[^A-Za-z0-9.]+', '-', rel).strip('-') + '.zip'
def pack(rel, paths):
    out = os.path.join(OUT, zname(rel))
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for p in paths: z.write(p, os.path.relpath(p, SRC))
    return out
def go(rel):
    d = os.path.join(SRC, rel)
    raw = sum(os.path.getsize(p) for p in files(d))
    out = pack(rel, files(d)) if raw < 6 * LIMIT else None  # JSON packt etwa 1:4 bis 1:6; deutlich zu Großes gleich aufteilen
    if out and os.path.getsize(out) <= LIMIT: print(os.path.basename(out), os.path.getsize(out) // 1_000_000, 'MB', flush=True); return
    if out: os.remove(out)
    subs = sorted(x for x in os.listdir(d) if os.path.isdir(os.path.join(d, x)))
    loose = [os.path.join(d, x) for x in sorted(os.listdir(d)) if os.path.isfile(os.path.join(d, x))]
    if loose:  # Dateien direkt im Ordner (z. B. links0.csv …): einzeln je Archiv, falls nötig
        for p in loose:
            o = pack(os.path.relpath(p, SRC), [p]); print(os.path.basename(o), os.path.getsize(o) // 1_000_000, 'MB', flush=True)
    for s in subs: go(os.path.join(rel, s))
for top in ['json', 'links', 'schemas', 'misc']: go(top)
