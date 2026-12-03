"""reader2, third look: counted table rows whose odds cell holds more than one odds but is not of the plain 'a; b' form (so not split and not listed in not-split.json)."""
import json, re, io
F = '/home/agent3/odds2/final/'; HOME = '/home/agent3/'
I = json.load(open(F + 'items.json', encoding='utf-8')); NS = json.load(open(F + 'not-split.json', encoding='utf-8'))
listed = set((x['file'], x['line']) for x in NS['multi_first_only'])
MULTI = re.compile(r'^\**\s*0\.\d+\s*\**(\s*[;,]\s*\**\s*0\.\d+\s*\**)+\.?$')
cache = {}; seen = set()
for r in I:
    if 'part' in r or (r['file'], r['line']) in seen: continue
    seen.add((r['file'], r['line']))
    if r['file'] not in cache: cache[r['file']] = io.open(HOME + r['file'], encoding='utf-8', errors='replace').read().split('\n')
    line = cache[r['file']][r['line'] - 1]
    if not line.startswith('|'): continue
    cells = [c.strip() for c in line.strip().strip('|').split('|')]
    oc = [c for c in cells if re.match(r'^\**\s*0\.\d+', c) and len(c) < 40]
    if not oc: continue
    k = len(re.findall(r'0\.\d+', oc[0]))
    if k > 1 and not MULTI.match(oc[0]):
        print('odds cell %r, not of the plain form; listed in not-split.json: %s\n   %s:%d\n   %s' % (oc[0], (r['file'], r['line']) in listed, r['file'], r['line'], line[:600]))
    # also: wording cell holds bracketed odds while the odds cell is single
    if k == 1:
        w = ' '.join(cells[:cells.index(oc[0])])
        extra = re.findall(r'\(0\.\d+\)', w)
        if extra: print('single odds cell %r but bracketed odds in the wording: %s\n   %s:%d\n   %s' % (oc[0], extra, r['file'], r['line'], line[:400]))
