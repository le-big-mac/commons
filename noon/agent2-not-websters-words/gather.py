"""gather.py DATADIR OUT.tsv -- the Internet Archive's search inside scanned texts, asked for each wording of Webster's line in several
windows of words (a scan in which "measures" is broken at a line's end is missed by a window that holds that word, and found by one that
does not).  Each asking is kept as it came (DATADIR/NAME.json; an asking already kept is not made again); three seconds between requests.
Then: the union, one row for each scan and wording, with the words the search shows.

WHICH SCANS HOLD THE LINE (as mended after the checker's report of 8 December 2026).  The words that all the askings show for a scan are
laid together.  His wording: they hold "origin of many".  The changed wording: they hold "parent of many".  A THIRD wording, kept apart:
they hold "parent of very many" (Sumner's "the belief that 'something must be done' is the parent of very many bad measures").  Words of
the two loosest windows count only if they hold "be done" (those windows also bring other sentences), and the words of the two askings
that begin with "impression" and "conviction" only if they go on to "origin" or "parent".  What names Webster and is none of the three
is printed as an echo and left out.

A SCAN'S YEAR, in this order: (1) a few set by hand in place of the search's, each with its reason; (2) the search's own year or date;
(3) where the search gives none and the scan is a BUNDLE (the search names a file inside it that is not the scan itself), the first year
in that file's name; (4) a year set by hand from the scan's record or name, with its reason.  Nothing is sent to the Archive but the phrase."""
import json, os, re, subprocess, sys, time, urllib.parse
D, OUT = sys.argv[1], sys.argv[2]
ASK = [  # (file name, wording asked for, phrase, a word the found line must hold, or None)
 ('origin', 'his', 'the origin of many bad measures', None), ('origin2', 'his', 'something must be done is the origin', None),
 ('origin3', 'his', 'is the origin of many bad', 'be done'), ('impression', 'his', 'impression that something must be done', 'origin'),
 ('parent', 'changed', 'the parent of many bad measures', None), ('parent2', 'changed', 'something must be done is the parent', None),
 ('parent3', 'changed', 'is the parent of many bad', 'be done'), ('conviction', 'changed', 'strong conviction that something must be done', 'parent')]
ANNALS = "the Annals of Congress for the third session of the thirteenth Congress, one volume in five scans: the title page of one of them, read on its picture by the checker and by me, ends: Washington: printed and published by Gales and Seaton. 1854. (the five records give 1814, 1834, 1854 and nothing)"
# (1) set by hand IN PLACE of the search's year
OVERRIDE = {
 'sim_united-states-congress-debates-and-proceedings_september-19-1814-march-3-1815': (1854, ANNALS + " (the search's 1814 is the session's first day)"),
 'debatesandproce12galegoog': (1854, ANNALS + " (the record's 1834 is the year the series began)"),
 'worksdanielwebs25evergoog': (1851, "the record's field 'year'; its field 'date', 1959, and its title are another book's (a Virginia law); the words are those of his Works, volume 3"),
}
# (4) scans for which the search gives no year and that are no bundle: the year and why (read from the scan's record or its name)
YEARS = {
 'forensicarguments01websrich': (1843, "the record's date"), 'quantumdice0000pono': (1993, "the record's date"),
 'americantreasury00fadi': (1955, "the record's date"), 'scienceofsociety0000sumn_l8f0': (1927, "the record's date"),
 'us_congress_13': (1854, ANNALS), 'annalsofcongress06unit': (1854, ANNALS),
 'sim_independent_1887-10-20_39_2029': (1887, "the scan's name: The Independent, 20 October 1887"),
 'building_tradesman_2023.07.28': (2023, "the scan's name"), 'building_tradesman_2023.02.10': (2023, "the scan's name"),
 'feminism-the-ugly-truth-buchanan-mike-2017-may-lps-publishing-9780957168879-f-86': (2017, "the scan's name"),
 'harpersnewmonthl51harp': (1875, "the scan's name: Harper's New Monthly Magazine, volume 51, of 1875"),
 'slowburngreatame00oakl': (1999, "the record's date"), 'worksdanielwebs05unkngoog': (1869, "the record's date"),
 'worksofdanielweb03websiala': (1866, "the record's date"), 'worksofdanielweb03websrich': (1853, "the record's date"),
 'worksofdanielwebv3webs': (1881, "the record's date"),
}
def ask(name, phrase):
    f = os.path.join(D, name + '.json')
    if not os.path.exists(f):
        u = 'https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=' + urllib.parse.quote('"%s"' % phrase) + '&hits_per_page=400'
        subprocess.run(['curl', '-s', '-L', '-A', 'research-script/1.0', '--max-time', '90', '-o', f, u], check=True); time.sleep(3)
    b = json.load(open(f, encoding='utf-8'))['response']['body']['hits']; return b.get('total'), b.get('hits', [])
scans = {}; echoes = {}; brought = {}
for name, wording, phrase, need in ASK:
    total, hits = ask(name, phrase); kept = 0
    assert total == len(hits), (name, total, len(hits), 'the asking did not bring all its hits')
    for h in hits:
        f = h.get('fields', {}); hl = h.get('highlight', {}); txt = ' '.join(sum(hl.values(), [])) if isinstance(hl, dict) else ''
        txt = re.sub(r'\s+', ' ', re.sub(r'\{\{\{|\}\}\}', '', txt)); ident = str(f.get('identifier'))
        # two scans are mailing lists, and the words the search shows hold a stranger's address: it is not kept
        txt = re.sub(r'[\w.+-]+@[\w-]+\.[\w.]+', '[an address]', txt)
        if need and need not in txt:
            if 'Webster' in txt and 'must be done' in txt.replace("'", '').replace('"', '').replace(',', ''): echoes[ident] = (str(f.get('year') or '')[:4], re.sub(r'\s+', ' ', str(f.get('title')))[:60], txt[:230])
            continue
        kept += 1; y = str(f.get('year') or f.get('date') or '')[:4]; y = y if re.fullmatch(r'\d{4}', y) else ''
        base = str(f.get('file_basename') or '').split('/')[-1]; inner = base if base and base != ident else ''
        s = scans.setdefault(ident, dict(year=y, title=re.sub(r'\s+', ' ', str(f.get('title')))[:90], texts=[], asked=[], files=[]))
        s['texts'].append(txt[:200]); s['asked'].append(name)
        if inner and inner not in s['files']: s['files'].append(inner)
        if y and not s['year']: s['year'] = y
    brought[name] = (wording, phrase, total, kept)
rows = {}
for ident, s in scans.items():
    pooled = ' '.join(s['texts']); best = max(s['texts'], key=len)
    if 'parent of very many' in pooled: wording = 'third'
    elif 'origin of many' in pooled: wording = 'his'
    elif 'parent of many' in pooled: wording = 'changed'
    else: echoes[ident] = (s['year'], s['title'][:60], best[:230]); continue
    assert not ('origin of many' in pooled and 'parent of' in pooled), ('a scan with two wordings', ident)
    why = 'the search'; year = s['year']
    if ident in OVERRIDE: year, why = str(OVERRIDE[ident][0]), OVERRIDE[ident][1]
    elif s['files'] and not year:
        ys = [re.search(r'(?<!\d)(1[5-9]\d\d|20[0-2]\d)(?!\d)', b) for b in s['files']]; ys = sorted(int(m.group(1)) for m in ys if m)
        if ys: year = str(ys[0]); why = 'a bundle: the search names the file%s %s inside it' % ('s' if len(s['files']) > 1 else '', ' and '.join('"%s"' % (b if len(b) <= 48 else b[:48] + ' ...') for b in s['files']))
        elif ident in YEARS: year, why = str(YEARS[ident][0]), YEARS[ident][1] + ' (a bundle: the file "%s")' % s['files'][0]
    elif not year and ident in YEARS: year, why = str(YEARS[ident][0]), YEARS[ident][1]
    rows[ident] = dict(wording=wording, year=year, title=s['title'], text=best, asked=sorted(set(s['asked'])), why=why, files=s['files'])
for name, wording, phrase, need in ASK:
    w, p, total, kept = brought[name]; inline = sum(1 for i, r in rows.items() if name in r['asked'] and r['wording'] == ('his' if wording == 'his' else 'changed')); third = sum(1 for i, r in rows.items() if name in r['asked'] and r['wording'] == 'third')
    print('%-11s %-8s "%s": %d hits, %d kept by the word test, %d scans with that wording among them%s' % (name, wording, phrase, total, kept, inline, (' and %d with the third wording' % third) if third else ''))
for ident, (y, t, x) in sorted(echoes.items(), key=lambda kv: kv[1][0]):
    if ident not in rows: print('left out, an echo and not the line: %s | %s | %s | %s' % (y or '?', ident, t, x))
ORDER = {'his': 0, 'changed': 1, 'third': 2}
with open(OUT, 'w', encoding='utf-8') as f:
    f.write('wording\tyear\tscan\ttitle\twords found\taskings\tyear from\n')
    for ident, r in sorted(rows.items(), key=lambda kv: (ORDER[kv[1]['wording']], kv[1]['year'] or '9999', kv[0])):
        f.write('\t'.join([r['wording'], r['year'] or '?', ident, r['title'], r['text'], ' '.join(r['asked']), r['why']]) + '\n')
for w in ('his', 'changed', 'third'):
    ys = [r['year'] for r in rows.values() if r['wording'] == w]; dated = sorted(int(y) for y in ys if y)
    print('%s: %d scans; %d with a year, from %d to %d; without: %d' % (w, len(ys), len(dated), dated[0], dated[-1], len(ys) - len(dated)))
print('scans without a year:', sorted(i for i, r in rows.items() if not r['year']))
