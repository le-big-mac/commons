"""check_quotes_search.py : my own check of the searcher's numbered quotations against the files it saved (run with -I; the files are data).
For each line of _log/quotations.tsv: is the quotation in the named file, after Unicode NFKC, curly quotes to straight, runs of white space to
one space, and a word broken at a line's end by a hyphen rejoined?  And is each numbered quotation of the report in the list?"""
import re, sys, unicodedata
D = '/home/agent2/hopper-data/who-knows/'; R = '/home/agent2/hopper/who-knows/who-knows-report.md'
def norm(s, join=False):
    s = unicodedata.normalize('NFKC', s).replace('‘', "'").replace('’', "'").replace('“', '"').replace('”', '"').replace('–', '-').replace('—', '-')
    if join: s = re.sub(r'(\w)-\s*\n\s*(\w)', r'\1\2', s)
    return re.sub(r'\s+', ' ', s).strip()
rows = [l.rstrip('\n').split('\t') for l in open(D + '_log/quotations.tsv', encoding='utf-8') if l.strip()]
bad = 0; nums = set()
for r in rows:
    n, f, q = r[0], r[1], r[2]; nums.add(n)
    t = open(D + f, encoding='utf-8', errors='replace').read()
    ok = norm(q) in norm(t) or norm(q) in norm(t, join=True)
    if not ok: bad += 1; print('NOT FOUND: Q%s in %s: %s' % (n, f, q[:80]))
rep = open(R, encoding='utf-8').read()
inrep = set(re.findall(r'\(Q(\d+)', rep)); missing = sorted(inrep - nums, key=int); extra = sorted(nums - inrep, key=int)
# every quoted string beside a (Qn) in the report must be the listed string
diff = 0
for r in rows:
    m = re.search(r'"([^"]{15,}?)"\s*\(Q%s[,)]' % r[0], rep) or re.search(r'"([^"]{15,}?)"\s*\(Q%s;' % r[0], rep)
    if m and norm(m.group(1)).rstrip('.') not in norm(r[2]) and norm(r[2]).rstrip('.') not in norm(m.group(1)): diff += 1; print('REPORT DIFFERS FROM LIST: Q%s: %s | %s' % (r[0], m.group(1)[:70], r[2][:70]))
print('SEARCHER QUOTATIONS: %d in the list, %d not found in their files; in the report %d numbers, %d of them not in the list (%s), %d in the list and not in the report (%s); %d whose words in the report differ from the list'
      % (len(rows), bad, len(inrep), len(missing), ' '.join(missing), len(extra), ' '.join(extra), diff))
