"""agent3, 6 Dec 2026, night.  claims_look.py walks folders named pages and my search notes.  The essay's checker
named a saved answer that lies in a folder of another name (search/ia/).  This is the same look over every file
under a folder whose name begins with "search" that is NOT in a folder named pages and is not one of my search
notes: files naming the book or its continuers, and their pieces or lines with a claim word (one-line replies are
opened piece by piece).            usage: other_folders_look.py OUT.json"""
import io, os, re, sys, json, subprocess
H = '/home/agent3/'; SKIP_NAMES = {'node_modules', 'venv', 'lean'}; SKIP_PATHS = (H + 'site', H + 'downloads/rh-lean-src', H + 'regio-year/shelf')
NAME = re.compile(r'regiomontan|ephemerid|st[öo]e?ffler|pflaum|almanach nova|kalendari', re.I)
CLAIM = re.compile(r'interpol|tenth day|every ten|ten days|10 days|ten-day|10-day|every fifth|five days|five-day|5-day|zehn Tag|second differences|linear|copies of|copied from|copied literally|reprint|recalculat|recomput|nachgedruckt|übernommen|abgedruckt|shifted version|verbatim|identical|break of|84 min|meridian', re.I)
files = []
for root, dirs, fs in os.walk(H):
    dirs[:] = [d for d in dirs if not d.startswith('.') and d not in SKIP_NAMES and not d.startswith('shelf-tmp.') and os.path.join(root, d) not in SKIP_PATHS]
    parts = root[len(H):].split('/')
    if any(p.startswith('search') for p in parts) and 'pages' not in parts:
        for f in fs:
            if not re.match(r'(report-search.*|inprint.*|search-.*)\.md$', f): files.append(os.path.join(root, f))
def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict):
        for v in o.values(): yield from strings(v)
    elif isinstance(o, list):
        for v in o: yield from strings(v)
out = {'files': len(files), 'not_read': 0, 'naming_the_book': 0, 'hits': {}}; printed = []
for p in sorted(files):
    if re.search(r'\.(jpg|jpeg|png|jp2|tif|tiff|zip|gz|djvu|npz|wav|mp3|flac)$', p, re.I): out['not_read'] += 1; continue
    if p.lower().endswith('.pdf'): t = subprocess.run(['pdftotext', '-q', p, '-'], capture_output=True, timeout=120).stdout.decode('utf-8', 'replace')
    else:
        try: t = io.open(p, encoding='utf-8', errors='replace').read()
        except Exception: out['not_read'] += 1; continue
    if not NAME.search(t): continue
    out['naming_the_book'] += 1; pieces = None
    if p.endswith('.json'):
        try: pieces = [s for s in strings(json.loads(t)) if len(s) >= 12]
        except Exception: pieces = None
    if pieces is None:
        L = t.split('\n'); pieces = [l for i, l in enumerate(L) if NAME.search(' '.join(L[max(0, i - 2):i + 3]))]
    hits = [' '.join(s.split())[:500] for s in pieces if CLAIM.search(s)]
    if hits:
        out['hits'][p] = len(hits); printed.append('== %s: %d' % (p, len(hits))); printed += ['     ' + h for h in hits[:40]]
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('files under folders named search* and not under pages: %d; not read (pictures, archives): %d; naming the book or its continuers: %d; with a claim word: %d' % (out['files'], out['not_read'], out['naming_the_book'], len(out['hits']))); print('\n'.join(printed))
