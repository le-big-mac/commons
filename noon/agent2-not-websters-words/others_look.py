"""others_look.py HITS.tsv DATADIR -- three things the plain reader asked, counted from the table of scans and the kept askings:
 (1) the scans with HIS wording: which are the speech itself (the found words run on, "It is easy, sir ...") and which are the line quoted
     by somebody else (they run on into another sentence);
 (2) the scans that the asking "strong conviction that something must be done" brought and that are NOT in the table (the phrase used
     by itself, without the line), sorted into passages; and how many places the same words without "strong" have;
 (3) the essay that holds Sumner's third wording, and the year his book gives it (the saved text of Earth-Hunger and Other Essays)."""
import csv, json, re, sys, collections
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8'), delimiter='\t')); D = sys.argv[2].rstrip('/') + '/'
his = [r for r in rows if r['wording'] == 'his']
# (1) the speech itself, or the line quoted by another: by what follows the line in the words found.  The speech goes on "It is easy, sir";
# a quoter's sentence goes on otherwise.  Where the found words stop too soon, the scan's title decides (his own books and the Annals are
# the speech; a magazine or a later record of Congress is a quoter), and the scan is listed so that this can be seen.
def kind(r):
    t = r['words found']; m = re.search(r'origin of many(.*)$', t); rest = m.group(1) if m else ''
    rest = re.sub(r'^\W*ba\S*\W*(m\S*)?(\W*(ures|sures)\b)?', '', rest).strip(' .,;:”"\'~')
    # the speech goes on "It is easy"; two quoters go on "It is better to do nothing" (leaving a sentence out) and "It was no doubt this"
    if 'easy' in rest or re.match(r'(It|lt)\b(?! is better| was)', rest): return 'speech', 'by the words'
    if len(rest.split()) >= 2: return 'quoted', 'by the words'
    title = r['title'].lower()
    return ('quoted' if re.search(r'harper|monthly|congressional record|journals and records of the 4', title) else 'speech'), 'by the title'
c = collections.Counter(kind(r)[0] for r in his); print('(1) the %d scans with his wording: the speech itself in %d, the line quoted by another in %d' % (len(his), c['speech'], c['quoted']))
print('FIG his_speech %d\nFIG his_quoted %d' % (c['speech'], c['quoted']))
for r in his:
    k, how = kind(r)
    if k == 'quoted' or how == 'by the title': print('   %-6s (%s): %s | %s | %s | ...%s' % (k, how, r['year'], r['scan'][:44], r['title'][:40], r['words found'][-78:]))
q = [r for r in his if kind(r)[0] == 'quoted']; sumner = [r for r in q if re.search(r'(?i)harper|monthly|first century', r['title'])]; congress = [r for r in q if re.search(r'(?i)congress', r['title'])]; other = [r for r in q if r not in sumner and r not in congress]
print('    of the %d: Sumner\'s paper of 1875 and the book made of the series %d; later members of Congress %d (years %s); another writer %d (years %s)' % (len(q), len(sumner), len(congress), ', '.join(sorted(set(r['year'] for r in congress))), len(other), ', '.join(sorted(set(r['year'] for r in other)))))
print('FIG quoted_sumner %d\nFIG quoted_congress %d\nFIG quoted_other %d\nFIG quoted_first %s\nFIG quoted_last %s' % (len(sumner), len(congress), len(other), min(r['year'] for r in q), max(r['year'] for r in q)))
table = set(r['scan'] for r in rows)          # a scan of the table holds the line (or the third wording), whatever this asking's own words show
hits = json.load(open(D + 'archive-fts/conviction.json', encoding='utf-8'))['response']['body']['hits']['hits']; rest = []
for h in hits:
    f = h['fields']; txt = re.sub(r'\s+', ' ', re.sub(r'\{\{\{|\}\}\}', '', ' '.join(sum(h.get('highlight', {}).values(), []))))
    if f.get('identifier') not in table: rest.append((str(f.get('year') or f.get('date') or '')[:4], f.get('identifier'), txt[:110]))
# the same sentence stands in several scans: a passage is told by the six letters that stand before "strong conviction" in the words
# shown (what follows the phrase is too often cut or misread to tell by)
def passage(t):
    i = t.find('strong conviction'); return re.sub(r'[^a-z]', '', t[:i].lower())[-6:]
groups = collections.defaultdict(list)
for y, i, t in rest: groups[passage(t)].append((y, i, t))
print('(2) "strong conviction that something must be done" in scans that are NOT in the table (the phrase by itself): %d scans, %d passages by the words before it; Webster named in the found words of %d' % (len(rest), len(groups), sum(1 for _, _, t in rest if 'Webster' in t)))
print('    (the years below are the search\'s; the checker read the scans one by one: a bundle of yearly reports carries its first year, 1844, where the report with the sentence is of 1847, and a volume recorded as 1852 holds numbers of 1859)')
early = [g for g in groups.values() if min(int(y) for y, _, _ in g if y) < 1887]
print('FIG conv_alone %d\nFIG conv_alone_passages %d\nFIG conv_alone_passages_before_1887 %d' % (len(rest), len(groups), len(early)))
assert any(i == 'ASPC0002336500' and y == '1847' for g in early for y, i, _ in g), 'the report of 1847 is the oldest dated single scan of the oldest passage'
for k, g in sorted(groups.items(), key=lambda kv: min(x[0] or '9999' for x in kv[1])): print('   %s | %d scans | %s | ...%s' % (', '.join(sorted(set(x[0] or '?' for x in g))), len(g), ', '.join(str(x[1])[:28] for x in g)[:90], g[0][2][-80:]))
wide = json.load(open(D + 'archive-fts-wide/conviction-all.json', encoding='utf-8'))['response']['body']['hits']
print('    without "strong": the checker\'s asking "conviction that something must be done" (its answer, copied to my data folder): %d places in all, %d of them given' % (wide['total'], len(wide['hits'])))
print('FIG conv_wide_places %d' % wide['total'])
s = open(D + 'archive-earthhungerother00sumn/text.txt', encoding='utf-8', errors='replace').read(); flat = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', s))
i = flat.find('is the parent of very many bad measures'); assert i > 0; heads = [(m.start(), m.group(0)) for m in re.finditer(r'[A-Z][A-Z ,\'?]{8,70} \[(1[89]\d\d)\]', flat)]
prev = [h for h in heads if h[0] < i][-1]; nxt = [h for h in heads if h[0] > i]
print('(3) the third wording stands %d characters after the heading "%s"%s; the running head just before it: %s' % (i - prev[0], prev[1], (' and %d before the next, "%s"' % (nxt[0][0] - i, nxt[0][1])) if nxt else ' (the last dated heading of the book)', re.findall(r'[A-Z][A-Z ]{8,40} \d{3}', flat[i - 2500:i])[-1]))
print('FIG third_way_year %s' % re.search(r'\[(\d{4})\]', prev[1]).group(1))
# (4) added after the checker's second look: the "one other writer of 1875" has a name, and the law journal of 1890 has a signature
k = json.load(open(D + 'archive-fts/impression.json', encoding='utf-8'))['response']['body']['hits']['hits']
book = [h['fields'] for h in k if h['fields'].get('identifier') == 'cu31924019999683'][0]; who = book.get('creator'); who = who[0] if isinstance(who, list) else who; desc = ' '.join(book.get('description') or [])
assert 'Spear, Samuel T.' in who and "Originally prepared as a series of articles for publication in 'The Independent.'" in desc.replace('"', "'").replace('’', "'").replace('‘', "'"), (who, desc[-300:])
j = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', open(D + 'archive-sim_albany-law-journal_january-04-june-28-1890_41_1-26/text.txt', encoding='utf-8', errors='replace').read()))
q = j.find('Daniel Webster once said that the impression that'); e = j.find('S. T. SPEAR', q); hd = j.rfind('THE SENATE LIQUOR BILL', 0, q); assert 0 < hd < q < e and e - q < 600 and q - hd < 12000, (hd, q, e)
lines = [(m.start(), m.group(0)) for m in re.finditer(r'ALBANY, (?:JUNE|JULY) \d{1,2}, 1890', j)]; d0 = [x for x in lines if x[0] < q][-1][1]; d1 = [x for x in lines if x[0] > q][0][1]; assert (d0, d1) == ('ALBANY, JUNE 14, 1890', 'ALBANY, JUNE 21, 1890'), (d0, d1)
print('(4) the book of 1875 in the table (cu31924019999683, "%s"): by %s; its record: "Originally prepared as a series of articles for publication in \'The Independent.\'"' % (book.get('title')[:45], who))
print('    The Albany Law Journal, volume of January to June 1890: under the heading "THE SENATE LIQUOR BILL." (%d characters before), "%s" and, %d characters on, the signature "%s"; the dateline of the number before it is "%s" and the next after it "%s"' % (q - hd, j[q:q + 121], e - q, j[e:e + 22], d0, d1))
print('FIG spear_signature_after %d' % (e - q))
