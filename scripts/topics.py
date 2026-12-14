#!/usr/bin/env python3
"""Themen-Daten von Sefaria sichern (nicht im Export enthalten): die Liste /api/topics?limit=0 und je Thema
/api/v2/topics/<slug>?with_refs=1&with_links=1&annotate_time_period=0 – genau die Anfragen, die Safran stellt.
Schonend: zwei Anfragen gleichzeitig, kurze Pause, Wiederaufnahme möglich (vorhandene Dateien werden übersprungen).
Aufruf: python3 scripts/topics.py ZIELORDNER"""
import json, os, subprocess, sys, time, urllib.parse, concurrent.futures as cf
D = sys.argv[1]; os.makedirs(os.path.join(D, 't'), exist_ok=True)
lp = os.path.join(D, 'list.json')
if not os.path.exists(lp): subprocess.run(['curl', '-sf', '-o', lp, 'https://www.sefaria.org/api/topics?limit=0'], check=True)
slugs = [t['slug'] for t in json.load(open(lp)) if t.get('slug')]
def get(slug):
    p = os.path.join(D, 't', urllib.parse.quote(slug, safe='') + '.json')
    if os.path.exists(p) and os.path.getsize(p) > 0: return 0
    u = 'https://www.sefaria.org/api/v2/topics/' + urllib.parse.quote(slug, safe='') + '?with_refs=1&with_links=1&annotate_time_period=0'
    for a in range(4):
        r = subprocess.run(['curl', '-sf', '-o', p + '.part', u])
        if r.returncode == 0:
            try: json.load(open(p + '.part')); os.replace(p + '.part', p); time.sleep(0.3); return 0
            except Exception: pass
        time.sleep(5 * (a + 1))
    return 1
with cf.ThreadPoolExecutor(2) as ex: bad = sum(ex.map(get, slugs))
print('fertig, Fehler:', bad, flush=True)
