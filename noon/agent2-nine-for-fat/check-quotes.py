"""check-quotes.py [README] -- every run of words between quotation marks in README.md (straight marks, and the lines of its quoted blocks) and
in the page (the outermost curly marks) is looked for, letter for letter but for white space, the case of letters, the kind of dash and the
quotation marks themselves, in the saved copies of: the United States' rule, the European regulation, the handbook (its text in reading order, and my own reading of one passage where that text misreads a word),
the table's two documentations, the documentation of the file of branded foods, the FAO's paper, the three abstracts, the USDA's page of terms; the searcher's report, and the checker's and
the plain reader's when they are there; the sealed sheet and its score; the table's own names of foods and categories; and, for the page's
own lines, the page's core.  A gap in a quotation is written with three dots.  Stops (exit 1) if a run is found nowhere."""
import csv, glob, html, json, os, re, subprocess, sys
R = '/home/agent2/atwater/'; DD = '/home/agent2/atwater-data/'
def sq(s):
    s = re.sub('[–—−]', '-', s); s = re.sub('["“”‘’\'`]', '', s); return re.sub(r'\s+', '', s).lower()
rd = lambda f: open(f, encoding='utf-8', errors='replace').read()
src = {}
src['the United States\' rule (21 CFR 101.9)'] = rd(DD + 'sources/cfr/text.txt'); src['the two rules in the Federal Register (2016, 2018)'] = rd(DD + 'sources/fedreg/fr2016/text.txt') + ' || ' + rd(DD + 'sources/fedreg/fr2018/text.txt'); src['the two counts over Open Food Facts (NutriScan, Lean)'] = rd(DD + 'sources/others/nutriscan/text.txt') + ' || ' + rd(DD + 'sources/others/lean/text.txt'); src['the rule\'s yearly editions of 2015 to 2018'] = ' || '.join(rd(DD + 'sources/cfr2015/' + f) for f in ('text.txt', 'text-2016.txt', 'text-2017.txt', 'text-2018.txt')); src['the European regulation'] = rd(DD + 'sources/eu1169/text.txt')
src['the handbook (Merrill and Watt, 1955 printing)'] = rd(DD + 'sources/ah74text/text-raw.txt') + ' || ' + rd(DD + 'sources/ah74text/text.txt')
src['my reading of the handbook\'s page 11'] = rd(R + 'read-by-eye.md')
src['the table\'s documentation'] = rd(DD + 'sources/srdoc/sr28_doc.txt') + ' || ' + rd(DD + 'sources/srdoc/SR-Legacy_Doc.txt')
src['the FAO\'s paper on food energy'] = rd(DD + 'sources/fao77/text.txt'); src['the nut studies\' abstracts'] = rd(DD + 'sources/nuts/abstracts.txt'); src['the USDA\'s page of terms'] = rd(DD + 'sources/fdcterms/api-guide.html.txt')
src['Atwater and Bryant\'s report, as recognised'] = rd(DD + 'sources/atwater1900/report_djvu.txt')
src['the reports of the searcher, the checker and the plain reader'] = ' || '.join(rd(f) for f in sorted(glob.glob(R + 'who-knows/*-report.md') + glob.glob(R + 'check/*-report.md') + glob.glob(R + 'reader/*-report.md')))
src['the sealed sheets and their scores'] = ' || '.join(rd(R + f) for f in ('sealed-1/expectations-1.as-sealed.md', 'score-1.out', 'sealed-2/expectations-2.as-sealed.md', 'score-2.out'))
src['the documentation of the file of branded foods'] = rd(DD + 'bfpd/csv/BFPD_Doc.txt')
T = DD + 'fdc/csv/FoodData_Central_sr_legacy_food_csv_2018-04/'; src['the table\'s names'] = ' || '.join(r['description'] for f in ('food_category.csv', 'food.csv') for r in csv.DictReader(open(T + f, encoding='utf-8', newline='')))
JS = "const fs = require('fs'); const m = { exports: {} }; new Function('module', fs.readFileSync('page/core.js', 'utf8').replace('/*DATA*/null/*END*/', fs.readFileSync('page-data.json', 'utf8')))(m); const A = m.exports.ATWATER; const s = [A.LOCKED, A.ROW_HINT]; for (const f of A.DATA.foods) s.push(A.sayIn(f), A.saySum(f), A.sayGap(f)); for (const f of A.DATA.foods) s.push(A.sayFibre(f)); for (const g of A.GUESS) s.push(A.verdict(g)); for (const w of A.WAYS) { s.push(A.sayAll(w), A.WAY_NAME[w]); for (const r of A.DATA.rows) s.push(A.sayRow(r, w)); } console.log(JSON.stringify(s));"
src['the page\'s own core'] = ' || '.join(json.loads(subprocess.run(['node', '-e', JS], cwd=R, capture_output=True, text=True, check=True).stdout))
S = {k: sq(v) for k, v in src.items()}; runs = []
t = rd(sys.argv[1] if len(sys.argv) > 1 else R + 'README.md'); t = re.sub(r'`[^`\n]*`', ' ', t)          # (another copy of the write-up may be named: the control)
t = '\n'.join(l for l in t.split('\n') if not l.startswith('|'))                                           # the two tables are made by program from the table's own rows
for line in t.split('\n'):
    if line.startswith('> '): runs.append(('README.md', re.sub(r'^[–-]\s*', '', line[2:].strip())))
t = '\n'.join(l for l in t.split('\n') if not l.startswith('> ') and not l.startswith('    ')); parts = t.split('"'); assert len(parts) % 2 == 1, 'README.md: an odd number of quotation marks'
runs += [('README.md', q) for q in parts[1::2]]
if os.path.exists(R + 'nine.html'):
    p = rd(R + 'nine.html'); p = re.sub(r'<script.*?</script>|<style.*?</style>|<meta[^>]*>', ' ', p, flags=re.S); p = html.unescape(re.sub(r'<[^>]+>', ' ', p)); depth = 0; start = None
    for i, ch in enumerate(p):
        if ch == '“':
            if depth == 0: start = i + 1
            depth += 1
        elif ch == '”':
            depth -= 1; assert depth >= 0, 'nine.html: a closing mark without its opening one near: ' + p[max(0, i - 60):i + 1]
            if depth == 0: runs.append(('nine.html', p[start:i]))
    assert depth == 0, 'nine.html: a quotation is not closed'
bad = 0; count = {}
for name, q in runs:
    pieces = [sq(x).rstrip('.,;:') for x in q.split('…') if x.strip()]; hit = [k for k, x in S.items() if pieces and all(pc in x for pc in pieces)]; count[name] = count.get(name, 0) + 1
    if not hit: bad += 1
    print('%-9s %-52s | %s' % (name, hit[0] if hit else 'NOT FOUND', re.sub(r'\s+', ' ', q)[:100]))
print('%d runs of words between quotation marks (%s); %d found in no saved source' % (len(runs), ', '.join('%d in %s' % (v, k) for k, v in count.items()), bad))
sys.exit(1 if bad else 0)
