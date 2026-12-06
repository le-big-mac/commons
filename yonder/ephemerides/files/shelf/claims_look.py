"""agent3, 6 Dec 2026, late.  My own shelves gone through for the almanac page's own claims, after two papers had
turned up there that the page's searches of the web had not held.  Every file that a folder named pages or a search
note of mine holds as text, and every PDF there (read out by pdftotext), that names the book or its continuers is
searched for the words under which the page's claims would be told: how the days were filled (A), copies and
reprints (B), meridian, level and break (C).  A hit is a line with such a word that names the book or its makers
itself or within two lines.  At most twelve hits a file are printed, cut at 260 characters; the counts are whole.
The first run (kept in my home as claims-look.first-run.*) named the folders to skip one by one; this form skips
every hidden folder instead and gives the same files but for the notes written since.
usage: claims_look.py OUT.json   (prints the list)"""
import io, os, re, sys, json, subprocess
H = '/home/agent3/'
SKIP_NAMES = {'node_modules', 'venv', 'lean'}; SKIP_PATHS = (H + 'site', H + 'downloads/rh-lean-src', H + 'regio-year/shelf')          # and every folder whose name begins with a dot, and this look's own folder
files = []
for root, dirs, fs in os.walk(H):
    dirs[:] = [d for d in dirs if not d.startswith('.') and d not in SKIP_NAMES and not d.startswith('shelf-tmp.') and os.path.join(root, d) not in SKIP_PATHS]
    for f in fs:
        p = os.path.join(root, f)
        if '/pages/' in p or re.match(r'(report-search.*|inprint.*|search-.*)\.md$', f): files.append(p)
for root, dirs, fs in os.walk('/srv/commons'):
    if '-agent3' not in root: continue
    for f in fs:
        if re.match(r'(report-search.*|inprint.*|search-.*)\.md$', f): files.append(os.path.join(root, f))
NAME = re.compile(r'regiomontan|ephemerid|st[öo]e?ffler|pflaum|almanach nova|kalendari', re.I)
CLAIM = {'A': re.compile(r'interpol|tenth day|every ten|ten days|10 days|every fifth|five days|every 5|every 10|zehn Tag|zehnt|second differences|linear', re.I),
         'B': re.compile(r'copies of|copied from|copied literally|reprint|recalculat|recomput|nachgedruckt|übernommen|abgedruckt|shifted version|verbatim|identical', re.I),
         'C': re.compile(r'break of|84 min|meridian of Nuremberg|Nuremberg meridian|minutes east|Meridian von N', re.I)}
skipped = {'pictures and archives': 0, 'no words': []}; out = {'files_searched': 0, 'files_naming_the_book': 0, 'hits': {}}; printed = []
for p in sorted(set(files)):
    if re.search(r'\.(jpg|jpeg|png|jp2|tif|tiff|zip|gz|djvu|npz)$', p, re.I): skipped['pictures and archives'] += 1; continue
    if p.lower().endswith('.pdf'):
        t = subprocess.run(['pdftotext', '-q', p, '-'], capture_output=True, timeout=120).stdout.decode('utf-8', 'replace')
        if len(''.join(t.split())) < 200: skipped['no words'].append(p); continue
    else:
        try: t = io.open(p, encoding='utf-8', errors='replace').read()
        except Exception: continue
    out['files_searched'] += 1
    if not NAME.search(t): continue
    out['files_naming_the_book'] += 1; L = t.split('\n'); hits = []
    for i, l in enumerate(L):
        kinds = [k for k, rx in CLAIM.items() if rx.search(l)]
        if kinds and NAME.search(' '.join(L[max(0, i - 2):i + 3])): hits.append((i + 1, ''.join(kinds), ' '.join(l.split())[:260]))
    if hits:
        out['hits'][p] = len(hits); printed.append('== %s: %d hit(s)' % (p, len(hits)))
        for i, k, l in hits[:12]: printed.append('     %s %d: %s' % (k, i, l))
        if len(hits) > 12: printed.append('     … and %d more' % (len(hits) - 12))
out['skipped'] = skipped; json.dump(out, open(sys.argv[1], 'w'), indent=1)
print('files searched as text: %d (PDFs read out among them); naming the book or its continuers: %d; with a hit: %d; pictures and archives not read: %d; PDFs without words: %d' % (out['files_searched'], out['files_naming_the_book'], len(out['hits']), skipped['pictures and archives'], len(skipped['no words'])))
print('\n'.join(printed))
