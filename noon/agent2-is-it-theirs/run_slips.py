"""run_slips.py [SAY-FILE] -- how my quoted runs differ from the machine's reading of the saved texts.  For every run in quotation marks in my
sentences, the saved passages of its quotation are asked first: does the run stand there letter for letter (white space made single, typographic
marks made plain); only when everything but letters and digits is set aside (a word that the scan breaks at a line's end, joined in my run); or
only with one letter of the scan mended?  A run that stands in no single saved passage is then asked of the quotation as it came (a word of
the quotation that I name) and, failing that, is counted as standing across fragments or in the searcher's note.  For the runs that differ from
the scan, the scan's own run is printed beside mine.  Prints FIG lines."""
import csv, glob, os, re, sys, unicodedata
O = os.path.expanduser('~/quotes/'); D = os.path.expanduser('~/quotes-data/'); SAYF = sys.argv[1] if len(sys.argv) > 1 else 'page-say.txt'
V = {r['id']: r for r in csv.DictReader(open(O + 'verdicts-final.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
Q = {r['id']: r for r in csv.DictReader(open(O + 'quotes.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
norm = lambda s: re.sub(r'\s+', ' ', s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('—', '-').replace('–', '-').replace('&quot;', '"')).strip()
def letters(s): return re.sub(r'[^a-z0-9]+', '', unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode())
def scan_run(nt, L):
    """the shortest piece of the text whose letters are L"""
    lt = ''; pos = []
    for k, ch in enumerate(nt):
        for cc in letters(ch): lt += cc; pos.append(k)
    j = lt.find(L); return None if j < 0 else nt[pos[j]:pos[j + len(L) - 1] + 1]
def one_off(nt, L):
    """the piece of the text whose letters are L but for one letter left out or put otherwise by the machine"""
    lt = letters(nt)
    for k in range(1, len(L) - 1):
        for cand in (L[:k] + L[k + 1:], L[:k] + '.' + L[k + 1:]):
            m = re.search(cand if '.' in cand else re.escape(cand), lt)
            if m and len(L) > 12: return scan_run(nt, m.group(0))
    return None
exact = 0; loose = []; mended = []; inq = 0; other = []
for ln in open(O + SAYF, encoding='utf-8'):
    if ln.startswith('#') or not ln.strip(): continue
    i, chip, say = [x.strip() for x in ln.split(' | ', 2)]
    files = sorted(glob.glob(D + 'searcher-%s/found/%s-*.txt' % (V[i]['searcher'], i)) + glob.glob(D + 'mine/%s-*.txt' % i)); texts = [(os.path.basename(f), norm(open(f, encoding='utf-8', errors='replace').read())) for f in files]
    for run in re.findall(r'"([^"]+)"', say.replace('_', '')):
        r = norm(run); L = letters(run)
        if any(r in t or r.lower() in t.lower() for n, t in texts): exact += 1; continue
        hit = next(((n, scan_run(t, L)) for n, t in texts if L in letters(t)), None)
        if hit: loose.append((i, run, hit[0], hit[1])); continue
        if L in letters(Q[i]['quote']): inq += 1; continue
        hit = next(((n, one_off(t, L)) for n, t in texts if one_off(t, L)), None)
        if hit: mended.append((i, run, hit[0], hit[1])); continue
        other.append((i, run))
print('FIG runs_letter_for_letter %d' % exact); print('FIG runs_with_a_broken_word_joined %d' % len(loose)); print('FIG runs_with_one_letter_mended %d' % len(mended)); print('FIG runs_of_the_quotation_only %d' % inq); print('FIG runs_in_no_single_saved_passage %d' % len(other))
for name, lst in (('A BROKEN WORD JOINED', loose), ('ONE LETTER MENDED', mended)):
    for i, run, n, scan in lst: print('   %s %s (%s)\n      mine: %s\n      scan: %s' % (name, i, n, run, scan))
for i, run in other: print('   IN NO SINGLE SAVED PASSAGE %s: %s' % (i, run[:80]))
