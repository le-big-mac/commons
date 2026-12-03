"""make-numbers.py -- every figure of the write-up and the page, computed from the kept outputs and series, into numbers.json (written only
if changed).  A figure is named once here and used by name (@@N:name@@) in README.src.md, page/words.json and page/body.txt.
Shares are given as whole numbers "in 100", rounded once from the unrounded value, halves up."""
import csv, json, math, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
def rd(n): return open(os.path.join(here, n), encoding='utf-8').read()
def have(n): return os.path.exists(os.path.join(here, n))
def hu(x): return int(math.floor(x + 0.5))
def med(v): v = sorted(v); m = len(v) // 2; return v[m] if len(v) % 2 else (v[m - 1] + v[m]) / 2
N = {}
def pairs(csvname): return [(int(r['n']), r['key'], r['right_frags'].split('|'), r['wrong_frags'].split('|')) for r in csv.DictReader(open(os.path.join(here, csvname), encoding='utf-8'))]
def mean(S, fr, a, b): return sum(sum(S[f][a - 1800:b - 1800 + 1]) for f in fr) / (b - a + 1)
def share(S, p, a, b):
    w, r = mean(S, p[3], a, b), mean(S, p[2], a, b); return None if w + r == 0 else w / (w + r)
def total(S, p, a, b): return mean(S, p[3], a, b) + mean(S, p[2], a, b)
def ahead(S, P, a, b): return sum(1 for p in P if (share(S, p, a, b) or 0) > 0.5)
# --- the nineteen in the books, by the mended fragments (the page's and the write-up's figures)
P = pairs('mended-pairs.csv'); S = json.load(open(os.path.join(here, 'books-mended.json'))); K = {p[1]: p for p in P}
N['then_ahead'] = ahead(S, P, 1900, 1925); N['now_ahead'] = ahead(S, P, 2000, 2019)
for name, (a, b) in (('e1', (1800, 1849)), ('e2', (1850, 1899)), ('m1', (1926, 1969)), ('m2', (1970, 1999))): N['ahead_' + name] = ahead(S, P, a, b)
N['faded'] = sum(1 for p in P if total(S, p, 2000, 2019) < total(S, p, 1900, 1925)); N['grew'] = 19 - N['faded']
N['left_100'] = hu(100 * med([total(S, p, 2000, 2019) / total(S, p, 1900, 1925) for p in P])); N['left_100_7099'] = hu(100 * med([total(S, p, 1970, 1999) / total(S, p, 1900, 1925) for p in P]))
N['fell'] = sum(1 for p in P if share(S, p, 2000, 2019) < share(S, p, 1900, 1925)); N['rose'] = 19 - N['fell']
N['under_half'] = sum(1 for p in P if total(S, p, 2000, 2019) < 0.5 * total(S, p, 1900, 1925)); N['under_third'] = sum(1 for p in P if total(S, p, 2000, 2019) < total(S, p, 1900, 1925) / 3)
N['strong_then'] = sum(1 for p in P if share(S, p, 1900, 1925) >= 0.75)
N['med_then_100'] = hu(100 * med([share(S, p, 1900, 1925) for p in P])); N['med_now_100'] = hu(100 * med([share(S, p, 2000, 2019) for p in P]))
for key, nm in (('lily', 'lily'), ('assurance', 'sure'), ('Greeks', 'greeks'), ('teeth', 'teeth'), ('degrees', 'small'), ('infirmity', 'minds'), ('woods', 'fields'), ('rack', 'vision'), ('will', 'will'), ('pride', 'pride'), ('apple', 'core'), ('mine own', 'poor')):
    p = K[key]
    for tag, (a, b) in (('e1', (1800, 1849)), ('then', (1900, 1925)), ('m1', (1926, 1969)), ('now', (2000, 2019))): N['%s_%s' % (nm, tag)] = hu(100 * share(S, p, a, b))
N['teeth_times'] = '%.1f' % (total(S, K['teeth'], 2000, 2019) / total(S, K['teeth'], 1900, 1925)); N['pride_times'] = '%.1f' % (total(S, K['pride'], 2000, 2019) / total(S, K['pride'], 1900, 1925))
N['sure_left_100'] = hu(100 * total(S, K['assurance'], 2000, 2019) / total(S, K['assurance'], 1900, 1925))
dec = {d: ahead(S, P, d, d + 9) for d in range(1800, 2020, 10)}
N['d1800s'] = dec[1800]; N['d1900s'] = dec[1900]; N['d1910s'] = dec[1910]; N['d1920s'] = dec[1920]; N['d_peak'] = max(dec.values()); N['d_peak_decades'] = ' and '.join('%ds' % d for d in dec if dec[d] == N['d_peak'])
N['d_since1930_lo'] = min(dec[d] for d in dec if d >= 1930); N['d_since1930_hi'] = max(dec[d] for d in dec if d >= 1930)
lily = K['lily']; N['lily_first_decade'] = next('%ds' % d for d in range(1800, 2020, 10) if (share(S, lily, d, d + 9) or 0) > 0.5)
best = [max(range(1800, 2020, 10), key=lambda d: total(S, p, d, d + 9)) for p in P]; N['best_before_1900'] = sum(1 for d in best if d < 1900); N['best_before_1860'] = sum(1 for d in best if d < 1860)
SRC = {'Bible': [1, 3, 7, 14], 'Shakespeare': [2, 4, 5, 6, 9, 11, 12, 13, 15], 'poets': [8, 10, 16, 17, 18, 19], 'milton': [8, 10], 'little': [16, 17, 18, 19]}
for nm, ids in SRC.items():
    Q = [p for p in P if p[0] in ids]; t = nm.lower()[:5]; N[t + '_n'] = len(Q); N[t + '_then'] = ahead(S, Q, 1900, 1925); N[t + '_now'] = ahead(S, Q, 2000, 2019)
# --- the same fragments in the British, the American and the fiction books
for tag in ('gb', 'us', 'fiction'):
    if have('books-mended-%s.json' % tag):
        T = json.load(open(os.path.join(here, 'books-mended-%s.json' % tag))); t = tag[:3]
        N[t + '_then'] = ahead(T, P, 1900, 1925); N[t + '_m1'] = ahead(T, P, 1926, 1969); N[t + '_m2'] = ahead(T, P, 1970, 1999); N[t + '_now'] = ahead(T, P, 2000, 2019)
        N[t + '_left_100'] = hu(100 * med([total(T, p, 2000, 2019) / total(T, p, 1900, 1925) for p in P if total(T, p, 1900, 1925) > 0]))
# --- the three scorings of the sheet's lines: how many of nineteen, by each choice of fragments
for tag, cs, bs in (('sealed', None, 'books-fowler.json'), ('alt', 'blind-frags/pairs.csv', 'books-alt.json'), ('mended', 'mended-pairs.csv', 'books-mended.json')):
    if cs is None:
        sys.path.insert(0, here); from fowler19 import PAIRS; Q = [(p[0], p[1], p[4], p[5]) for p in PAIRS]
    else: Q = pairs(cs)
    T = json.load(open(os.path.join(here, bs)))
    N['then_ahead_' + tag] = ahead(T, Q, 1900, 1925); N['now_ahead_' + tag] = ahead(T, Q, 2000, 2019); N['strong_then_' + tag] = sum(1 for p in Q if share(T, p, 1900, 1925) >= 0.75)
    N['fell_' + tag] = sum(1 for p in Q if share(T, p, 2000, 2019) < share(T, p, 1900, 1925)); N['faded_' + tag] = sum(1 for p in Q if total(T, p, 2000, 2019) < total(T, p, 1900, 1925))
    N['left_' + tag] = '%.3f' % med([total(T, p, 2000, 2019) / total(T, p, 1900, 1925) for p in Q])
    N['n_frags_' + tag] = sum(len(p[2]) + len(p[3]) for p in Q)
# --- the two choices of fragments set side by side
sys.path.insert(0, here); from fowler19 import PAIRS as _MINE
_alt = {p[0]: (set(x.lower() for x in p[2]), set(x.lower() for x in p[3])) for p in pairs('blind-frags/pairs.csv')}
N['same_frags'] = sum(1 for p in _MINE if (set(x.lower() for x in p[4]), set(x.lower() for x in p[5])) == _alt[p[0]])
# --- the older lists: the second sheet's own figures, read from its scoring run; and the after-looks' (looks2.out)
if have('score-2.first.out'):
    t = rd('score-2.first.out')
    def g(pat, *names):
        m = re.search(pat, t); assert m, pat
        for nm, v in zip(names, m.groups()): N[nm] = v
    g(r'before the first list for (\d+) of (\d+) \((0\.\d+);', 'w_at_k', 'w_at_n', 'w_at_f')
    g(r'wrong ahead for (\d+) of (\d+) named by two or more lists \((0\.\d+)\) and (\d+) of (\d+) named by one \((0\.\d+)\)', 'w_many_k', 'w_many_n', 'w_many_f', 'w_one_k', 'w_one_n', 'w_one_f')
    g(r'wrong ahead now for (\d+) of (\d+) \((0\.\d+)\)', 'w_now_k', 'w_now_n', 'w_now_f')
    g(r'lower now than at the time for (\d+) of (\d+) \((0\.\d+);', 'w_fell_k', 'w_fell_n', 'w_fell_f')
    g(r'both forms together: (\d+) of (\d+) \((0\.\d+);', 'w_faded_k', 'w_faded_n', 'w_faded_f')
    g(r'median of now over then (0\.\d+)', 'w_left')
    g(r'recast or cut (0\.\d+) \((\d+) sayings\), a changed word (0\.\d+) \((\d+)\)', 'w_recast', 'w_recast_n', 'w_word', 'w_word_n')
    g(r'forty years earlier for (\d+) of (\d+) \((0\.\d+);', 'w_rise_k', 'w_rise_n', 'w_rise_f')
    for k in ('w_at_f', 'w_many_f', 'w_one_f', 'w_now_f', 'w_fell_f', 'w_faded_f', 'w_left', 'w_recast', 'w_word', 'w_rise_f'): N[k + '100'] = hu(100 * float(N[k]))
    W = list(csv.DictReader(open(os.path.join(here, 'wider-pairs.csv'), encoding='utf-8'))); N['w_n'] = len(W); N['w_n_one'] = sum(1 for r in W if int(r['n_lists']) == 1); N['w_n_many'] = N['w_n'] - N['w_n_one']
    SAY = list(csv.DictReader(open(os.path.join(here, 'gather/sayings.csv'), encoding='utf-8'))); N['say_all'] = len(SAY); N['say_meas'] = sum(1 for r in SAY if not r['unmeasurable'].strip()); N['say_unmeas'] = N['say_all'] - N['say_meas']
    N['say_seen'] = sum(1 for r in csv.DictReader(open(os.path.join(here, 'seen-pairs.csv'), encoding='utf-8')))
    LISTS = list(csv.DictReader(open(os.path.join(here, 'gather/lists.csv'), encoding='utf-8'))); N['lists_entries'] = len(LISTS); _ids = {r['list_id'] for r in LISTS}; N['lists_distinct'] = sum(1 for r in LISTS if not (r['reprint_of'].strip() and r['reprint_of'].split()[0] in _ids))   # an entry repeats another if the list it reprints has an entry of its own
    _PAIRS = list(csv.DictReader(open(os.path.join(here, 'gather/pairs.csv'), encoding='utf-8'))); N['slips'] = sum(1 for r in _PAIRS if r['kind'] == 'slip'); N['pairs_rows'] = len(_PAIRS)
    m = re.search(r'(\d+) sayings were left out by your rule: (\d+) because no list prints a wrong form, (\d+) because none prints a right form', rd('sayings-report.md')); N['no_wrong'] = m.group(2); N['no_right'] = m.group(3)
    N['lamp_only'] = sum(1 for r in W if {x.strip() for x in next(q for q in SAY if q['id'] == r['id'])['list_ids'].split(';')} == {'lamp00sonsgoog'})
if have('looks2.out'):
    t = rd('looks2.out')
    C = re.findall(r'F\s*([+-]\d+) to F\s*([+-]\d+)\s+(\d+)\s+(\d+) \((0\.\d+)\)\s+(0\.\d+)', t.split('the 126 and the 22 seen')[0])
    assert len(C) == 10, len(C)
    for a_, b_, n_, k_, f_, m_ in C: N['c_%s' % a_.replace('-', 'm').replace('+', 'p')] = hu(100 * int(k_) / int(n_))      # from the two counts (the referee found one figure rounded twice from the printed fraction)
    m = re.search(r'mean over these (\d+) lists: at the time (0\.\d+), now (0\.\d+)', t); N['lists_once_n'], N['lists_once_at100'], N['lists_once_now100'] = m.group(1), hu(100 * float(m.group(2))), hu(100 * float(m.group(3)))
    nl = t.split('without the sayings that only The Lamp')[1].split('the sayings that only The Lamp names')[0]
    m = re.search(r'recast or cut (0\.\d+) \((\d+) sayings\), a changed word (0\.\d+) \((\d+)\)', nl); N['nolamp_recast100'], N['nolamp_word100'] = hu(100 * float(m.group(1))), hu(100 * float(m.group(3)))
    m = re.search(r'forty years earlier for (\d+) of (\d+)', nl); N['nolamp_rise_k'], N['nolamp_rise_n'] = m.group(1), m.group(2)
    lo = t.split('the sayings that only The Lamp names')[1].split('without the disputed sayings')[0]
    m = re.search(r'recast or cut (0\.\d+) \((\d+) sayings\), a changed word (0\.\d+) \((\d+)\)', lo); N['lamp_recast100'], N['lamp_word100'] = hu(100 * float(m.group(1))), hu(100 * float(m.group(3)))
if have('looks2.out') and 'E. The twenty sayings' in rd('looks2.out'):
    E = re.findall(r'(would trust|would not trust|cannot say)\s+(\d+) sayings\s+at the time (\d+) of (\d+)\s+now (\d+) of (\d+)', rd('looks2.out')); assert len(E) == 3
    N['ctx_trust'], N['ctx_trust_at_k'], N['ctx_trust_at_n'] = E[0][1], E[0][2], E[0][3]; N['ctx_not'] = E[1][1]; N['ctx_cannot'] = E[2][1]
    N['ctx_rest_n'] = int(E[1][3]) + int(E[2][3]); N['ctx_rest_at_k'] = int(E[1][2]) + int(E[2][2]); N['ctx_all'] = int(E[0][1]) + int(E[1][1]) + int(E[2][1])
    C2 = list(csv.DictReader(open(os.path.join(here, 'blind-frags/contexts2.csv'), encoding='utf-8'))); N['ctx_frags'] = len(C2)
# --- the newspapers of 1900 to 1925, by the mended fragments
if have('papers-mended.json'):
    PP = json.load(open(os.path.join(here, 'papers-mended.json'))); pw = {p[0]: (sum(PP[f] for f in p[3]), sum(PP[f] for f in p[2])) for p in P}
    N['news_ahead'] = sum(1 for n in pw if pw[n][0] > pw[n][1]); N['news_strong'] = sum(1 for n in pw if sum(pw[n]) > 0 and pw[n][0] / sum(pw[n]) >= 0.75)
    N['news_above_books'] = sum(1 for p in P if sum(pw[p[0]]) > 0 and pw[p[0]][0] / sum(pw[p[0]]) > share(S, p, 1900, 1925))
    N['news_few'] = sum(1 for n in pw if sum(pw[n]) < 20); N['news_pages'] = sum(sum(v) for v in pw.values()); N['news_pages_c'] = '{:,}'.format(N['news_pages'])
    for key, nm in (('assurance', 'sure'), ('woods', 'fields'), ('degrees', 'small'), ('Greeks', 'greeks'), ('lily', 'lily'), ('teeth', 'teeth')):
        w, r = pw[K[key][0]]; N['news_%s_w' % nm] = w; N['news_%s_r' % nm] = r; N['news_%s_100' % nm] = hu(100 * w / (w + r))
# --- the counts that the referee's reading asked for (looks3.py: the same functions that print looks3.out)
import looks3 as L3
_n = L3.named()
for tag, t in (('sealed', 's'), ('second', 'a'), ('mended', 'm')):
    N['h15_then_' + t], N['h15_now_' + t], N['h15_news_' + t], _ = _n[tag, '15']; N['h4_then_' + t], N['h4_now_' + t], N['h4_news_' + t], _ = _n[tag, '4']
_r = L3.now_range(); N['now_2000s'] = _r['d2000']; N['now_2010s'] = _r['d2010']; N['year_lo'] = min(_r['years'].values()); N['year_hi'] = max(_r['years'].values())
N['just_short'] = sum(1 for k, v in _r['near_now'] if v <= 0.5); N['just_over'] = sum(1 for k, v in _r['near_now'] if v > 0.5); N['led_by_little'] = sum(1 for k, v in _r['near_then'] if v > 0.5)
N['five_lo_1930'] = min(k for a_, k in _r['fives'].items() if a_ >= 1930); N['five_hi_1930'] = max(k for a_, k in _r['fives'].items() if a_ >= 1930); N['five_peak'] = max(_r['fives'].values())
N['five_12plus'] = ', '.join('%d to %d' % (a_, a_ + 4) for a_, k in _r['fives'].items() if k >= 12)
_k, _m, _on, _ob, _few = L3.news_enough(); N['news20_k'] = _k; N['news20_n'] = _m
_s4 = L3.saying4(); N['s4_sealed_100'] = hu(100 * _s4['sealed'][0]); N['s4_mended_100'] = hu(100 * _s4['mended'][0])
_u = L3.unsubstantial(); N['unsub_e1_100'] = hu(100 * _u[1800, 1849]); N['unsub_then_100'] = hu(100 * _u[1900, 1925]); N['unsub_now_100'] = hu(100 * _u[2000, 2019])
_t = L3.two_to_one(); N['twice_then'] = _t[0]; N['twice_now'] = _t[1]; N['lost_lead'] = len(_t[2]); N['gained_lead'] = len(_t[3])
_g = L3.fiction_thin(); N['fic_gaps'] = len(_g[0]); N['fic_absent'] = len(_g[1]); N['fic_out'] = len(_g[2]); N['fic_in'] = len(_g[3])
_w = L3.wider()
N['alike_n'], N['alike_at_k'], N['alike_at_n'], N['alike_now_k'], N['alike_now_n'] = _w['alike']; N['unlike_n'], N['unlike_at_k'], N['unlike_at_n'], N['unlike_now_k'], N['unlike_now_n'] = _w['unlike']
N['alike_at_100'] = hu(100 * N['alike_at_k'] / N['alike_at_n']); N['unlike_at_100'] = hu(100 * N['unlike_at_k'] / N['unlike_at_n']); N['alike_med_100'] = hu(100 * _w['med_alike']); N['unlike_med_100'] = hu(100 * _w['med_unlike'])
N['strict_many_k'], N['strict_many_n'] = _w['many_strict']; N['strict_one_k'], N['strict_one_n'] = _w['one_strict']
N['w_lists'] = _w['lists']; N['w_lists_lo'] = _w['lists_lo']; N['w_lists_hi'] = _w['lists_hi']; N['w_lists_derived'] = _w['derived']; N['w_first_lo'] = _w['first_lo']; N['w_first_hi'] = _w['first_hi']; N['w_first_1903'] = _w['first_1903']; N['lamp_named'] = _w['lamp_named']; N['lamp_only3'] = _w['lamp_only']
N['w_zero_frags'] = _w['zero_frags']; N['w_frags'] = _w['frags']; N['w_nodata'] = len(_w['nodata'])
_c = L3.ctx_split(); N['ctx_prov_k'], N['ctx_prov_n'], N['ctx_plain_k'], N['ctx_plain_n'] = _c
if have('referee/compare-blind.out'):
    m = re.search(r'COMPARED: (\d+) names; (\d+) the same, (\d+) different, (\d+) not answered', rd('referee/compare-blind.out')); N['blind_n'] = m.group(1); N['blind_same'] = m.group(2); assert m.group(1) == m.group(2)
# --- the two classers of the 126 (looks4.py)
if have('class-a/class.csv') and have('class-b/class.csv'):
    import looks4 as L4
    _o = L4.counts()
    N['cl_same'] = _o['same_class']; N['cl_same_clean'] = _o['same_clean']
    N['cl_both_n'], N['cl_both_at_k'], N['cl_both_at_n'], N['cl_both_now_k'], N['cl_both_now_n'] = _o['both']; N['cl_both_at_100'] = hu(100 * N['cl_both_at_k'] / N['cl_both_at_n']); N['cl_both_now_100'] = hu(100 * N['cl_both_now_k'] / N['cl_both_now_n'])
    N['cl_one_n'], N['cl_one_at_k'], N['cl_one_at_n'], _, _ = _o['one']; N['cl_none_n'], N['cl_none_at_k'], N['cl_none_at_n'], N['cl_none_now_k'], N['cl_none_now_n'] = _o['neither']
    N['cl_life_n'], N['cl_life_at_k'], N['cl_life_at_n'], N['cl_life_now_k'], N['cl_life_now_n'] = _o['life_both']
    N['cl_lost'], N['cl_gained'], N['cl_lower'], N['cl_moves_n'] = _o['both_moves']
    for nm in ('a', 'b'):
        for c in ('clean', 'proverb', 'own-reading', 'comma', 'loose', 'doubtful-true', 'unread'): N['cl_%s_%s' % (nm, c.replace('-', '_'))] = _o[nm, c][0]
    N['cl_fw_a'], N['cl_ft_a'] = _o['bias_a']; N['cl_fw_b'], N['cl_ft_b'] = _o['bias_b']
    N['cl_der_n'], N['cl_der_at_k'], N['cl_der_at_n'], _, _ = _o['derived']
    _, N['cl_wo_at_k'], N['cl_wo_at_n'], N['cl_wo_now_k'], _ = _o['both_without_derived']; _, N['cl_wi_at_k'], N['cl_wi_at_n'], N['cl_wi_now_k'], _ = _o['both_with_derived']
    N['cl_wo_at_100'] = hu(100 * N['cl_wo_at_k'] / N['cl_wo_at_n']); N['cl_wi_at_100'] = hu(100 * N['cl_wi_at_k'] / N['cl_wi_at_n'])
    N['cl_noted_n'], N['cl_noted_at_k'], N['cl_noted_at_n'], _, _ = _o['both_noted']; _, N['cl_unnoted_at_k'], N['cl_unnoted_at_n'], N['cl_unnoted_now_k'], _ = _o['both_unnoted']
    _, N['cl_alike_at_k'], N['cl_alike_at_n'], _, _ = _o['both_alike']; _, N['cl_unlike_at_k'], N['cl_unlike_at_n'], _, _ = _o['both_unlike']
    N['cl_lower_live'], N['cl_live_n'] = _o['both_moves_live']
# --- the Library's unsteady count: one phrase, the same years, four askings (the scoring run's, loc-check.out's, loc-check2.out's two)
if have('loc-check.out') and have('loc-check2.out') and have('papers-mended.json'):
    t = rd('loc-check.out'); N['loc_run'] = json.load(open(os.path.join(here, 'papers-mended.json')))['fresh fields and pastures new']
    N['loc_again'] = int(re.search(r'1900 to 1925\s+(\d+)', t).group(1)); N['loc_nodates'] = int(re.search(r'no dates given\s+(\d+)', t).group(1)); N['loc_all'] = int(re.search(r'1770 to 1963\s+(\d+)', t).group(1))
    _two = [int(x) for x in re.findall(r'(\d+) pages', rd('loc-check2.out'))]; assert len(_two) == 2; N['loc_third'], N['loc_fourth'] = _two
    for nm, pat in (('plain_nc', r'a plain unvarnished tale\s+(\d+)'), ('plain_c', r'a plain, unvarnished tale\s+(\d+)'), ('poor_nc', r'a poor thing but mine own\s+(\d+)'), ('poor_c', r'a poor thing, but mine own\s+(\d+)')): N['loc_' + nm] = int(re.search(pat, t).group(1))
if have('papers-mended-draw2.json'):
    P1 = json.load(open(os.path.join(here, 'papers-mended.json'))); P2 = json.load(open(os.path.join(here, 'papers-mended-draw2.json')))
    w2 = {p[0]: (sum(P2[f] for f in p[3]), sum(P2[f] for f in p[2])) for p in P}; w1 = {p[0]: (sum(P1[f] for f in p[3]), sum(P1[f] for f in p[2])) for p in P}
    N['d2_ahead'] = sum(1 for n in w2 if w2[n][0] > w2[n][1]); N['d2_same_lead'] = sum(1 for n in w2 if (w2[n][0] > w2[n][1]) == (w1[n][0] > w1[n][1]))
    N['d2_pages'] = '{:,}'.format(sum(sum(v) for v in w2.values())); r = sorted(P2[f] / P1[f] for f in P1 if P1[f] > 0); N['d2_ratio_lo'] = '%.2f' % r[0]; N['d2_ratio_hi'] = '%.2f' % r[-1]; N['d2_ratio_med'] = '%.2f' % med(r)
    N['d2_frags_same'] = sum(1 for f in P1 if P1[f] == P2[f]); N['d2_frags'] = len(P1)
# --- the tallies, read from the tally programs' own outputs
def tally(fn, pre):
    if not have(fn): return
    m = re.search(r'TALLY: (\d+) held, (\d+) failed, (\d+) not scor\w+, of (\d+); expected by my odds ([0-9.]+) of the (\d+) scored; Brier score ([0-9.]+)', rd(fn))
    N[pre + 'held'], N[pre + 'failed'], N[pre + 'unscored'], N[pre + 'lines'], N[pre + 'expected'], N[pre + 'scored'], N[pre + 'brier'] = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5), m.group(6), m.group(7)
tally('score-1.tally.out', 't1_'); tally('score-2.tally.out', 't2_')
txt = json.dumps(N, indent=1, sort_keys=True, ensure_ascii=False); out = os.path.join(here, 'numbers.json')
if not have('numbers.json') or rd('numbers.json') != txt: open(out, 'w', encoding='utf-8').write(txt)
print('numbers.json: %d figures' % len(N))
