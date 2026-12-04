"""make-numbers.py -- every figure of the write-up and the page, read from the tables and the programs' outputs (never typed): numbers.json;
and the page's table by five years: page-data.json."""
import json, re, collections
R = '/home/agent2/fall/'; DD = '/home/agent2/fall-data/'; N = {}
D = json.load(open(DD + 'printings.json')); P = D['printings']; S = D['scans']; E = json.load(open(DD + 'eye.json')); FF = ('fall', 'fail')
rd = lambda f: open(R + f, encoding='utf-8').read()
N['scans'] = len(S); N['printings'] = len(P); N['multi'] = sum(1 for r in P if r['n_scans'] > 1)
N['scans_restricted'] = sum(1 for s in S if s['restricted']); N['scans_para'] = sum(1 for s in S if s['source'] == 'paragraph'); N['scans_line'] = sum(1 for s in S if s['source'] == 'search line')
para = [r for r in P if 'paragraph' in r['sources']]; N['p_para'] = len(para); N['p_line'] = len(P) - len(para); N['p_restricted'] = sum(1 for r in P if r['restricted_only']); N['p_noyear'] = sum(1 for r in P if not r['year'])
c = collections.Counter(r['word'] for r in P); N['w_fail_rec'], N['w_fall_rec'] = c['fail'], c['fall']          # as recognised: the sealed score's words
WC = json.load(open(R + 'words-checked.json')); N['words_checked'] = 0
for r in P:
    k = [i for i in r['ids'] if i in WC]
    if k and r['word'] != WC[k[0]]['word']: r['word'] = WC[k[0]]['word']; N['words_checked'] += 1          # two scans of one article, corrected by eye after the score
murr = [r for r in P if re.search(r'indiana magazine of history|lincoln in indiana', r['title'], re.I)]; N['murr_scans'] = sum(r['n_scans'] for r in murr); N['murr_rows'] = len(murr)
c = collections.Counter(r['word'] for r in P); N['w_fail'], N['w_fall'], N['w_absent'], N['w_unclear'], N['w_mixed'] = c['fail'], c['fall'], c['absent'], c['unclear'], c['mixed']; N['w_ff'] = c['fail'] + c['fall']
N['lent_fail'] = sum(1 for r in P if r['restricted_only'] and r['word'] == 'fail'); N['lent_fall'] = sum(1 for r in P if r['restricted_only'] and r['word'] == 'fall')
N['w_fail_share'] = round(100 * c['fail'] / (c['fail'] + c['fall']))
C = json.load(open(R + 'dates-checked.json'))
for r in P: r['y'] = C[r['ids'][0]]['year'] if r['ids'][0] in C else r['year']        # the year checked against the volume, where I checked one
N['dates_checked'] = len(C); N['dates_none'] = sum(1 for v in C.values() if v['year'] is None)
# by twenty years
for y0 in range(1860, 2020, 20):
    g = [r for r in P if r['y'] and y0 <= r['y'] < y0 + 20 and r['word'] in FF]; a = sum(1 for r in g if r['word'] == 'fail'); N['t%d_fall' % y0] = len(g) - a; N['t%d_fail' % y0] = a; N['t%d_share' % y0] = round(100 * a / len(g))
    g0 = [r for r in P if r['year'] and y0 <= r['year'] < y0 + 20 and r['word'] in FF]; N['t%d_share_record' % y0] = round(100 * sum(1 for r in g0 if r['word'] == 'fail') / len(g0))
# families of "fail" and of "fall" (paragraph read)
def kind(r):
    if r['cause'] == 'which i deem': return 'I'
    if r['cause'] in ('which we deem', 'that we deem', 'we deem'): return 'we'
    if r['opens'] == 'possibility': return 'poss'
    if r['cause'] == 'we believe': return 'today'
    return 'other'
pf = [r for r in para if r['word'] == 'fail']; pl = [r for r in para if r['word'] == 'fall']; N['pf'] = len(pf); N['pl'] = len(pl)
c = collections.Counter(kind(r) for r in pf); N['f_I'], N['f_we'], N['f_poss'], N['f_today'], N['f_other'] = c['I'], c['we'], c['poss'], c['today'], c['other']; N['f_simpson'] = c['I'] + c['we']; N['f_simpson_share'] = round(100 * N['f_simpson'] / len(pf))
c = collections.Counter(kind(r) for r in pl); N['l_we'], N['l_today'], N['l_poss'] = c['we'], c['today'], c['poss']
def plain(t): return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()
N['course'] = sum(1 for r in pl if re.search(r'support of a course', plain(r['words']))); N['course_alone'] = sum(1 for r in pl if re.search(r'support of a course', plain(r['words'])) and r['form'] == 'alone')
N['holland'] = sum(1 for r in pf if r['goes'] == 'and it shall not'); N['never'] = sum(1 for r in pf if r['goes'] == 'it shall never')
N['today_alone'] = sum(1 for r in pf if kind(r) == 'today' and r['form'] == 'alone')
# the score's own figures
s = rd('score-1.out'); N['score'] = re.search(r'^SCORE: (.*)$', s, re.M).group(1); t = rd('score-1.tally.out')
m = re.search(r'TALLY: (\d+) lines on the sheet; (\d+) held \(([^)]*)\), (\d+) failed \(([^)]*)\), (\d+) void.*mean odds said ([\d.]+) of the (\d+) scored; Brier ([\d.]+)', t); N['lines'], N['held'], N['held_list'], N['failed'], N['failed_list'], N['void'], N['odds'], N['scored'], N['brier'] = int(m.group(1)), int(m.group(2)), m.group(3), int(m.group(4)), m.group(5), int(m.group(6)), m.group(7), int(m.group(8)), m.group(9)
N['held_share'] = '%.2f' % (N['held'] / N['scored'])
m = re.search(r'^ 5 .*?fall or fail: (\d+); their scans do not all agree in (\d+)', s, re.M); N['l5_n'], N['l5_dis'] = int(m.group(1)), int(m.group(2))
m = re.search(r'^ 6 .*?read "fail": (\d+); with "which I deem": ([\d.]+)', s, re.M); N['l6_n'] = int(m.group(1)); N['l6_share'] = round(100 * float(m.group(2)))
m = re.search(r'^ 7 .*?"slave power" in the paragraph: ([\d.]+)', s, re.M); N['l7_share'] = round(100 * float(m.group(1)))
m = re.search(r'^ 8 .*?"fail" in ([\d.]+) of (\d+) printings that quote the sentence alone, in ([\d.]+) of (\d+) with its neighbours', s, re.M); N['l8_alone'] = round(100 * float(m.group(1))); N['l8_alone_n'] = int(m.group(2)); N['l8_with'] = round(100 * float(m.group(3))); N['l8_with_n'] = int(m.group(4))
m = re.search(r'^10 .*?be it so": (\d+); "fall" stands there in ([\d.]+)', s, re.M); N['l10_n'] = int(m.group(1)); N['l10_share'] = round(100 * float(m.group(2))); N['l10_k'] = sum(1 for r in para if r['later'] == 'fall')
m = re.search(r'^11 .*?"The possibility": (\d+); "fail" in ([\d.]+)', s, re.M); N['l11_n'] = int(m.group(1)); N['l11_fail'] = sum(1 for r in para if r['opens'] == 'possibility' and r['word'] == 'fail')
m = re.search(r'^12 .*?deter me": (\d+);', s, re.M); N['l12_n'] = int(m.group(1))
m = re.search(r'^13 .*?read "fail": (\d+); going on "and it shall not deter me" in ([\d.]+)', s, re.M); N['l13_n'] = int(m.group(1)); N['l13_share'] = m.group(2); N['l13_k'] = sum(1 for r in para if r['year'] and 1866 <= r['year'] <= 1899 and r['word'] == 'fail' and r['goes'] == 'and it shall not')
m = re.search(r'^14 .*?after: (\d+); "fail" in ([\d.]+)', s, re.M); N['l14_n'] = int(m.group(1)); N['l14_share'] = round(100 * float(m.group(2)))
# the eye check
N['eye_strips'] = len(E); N['eye_A'] = sum(1 for e in E.values() if 'A' in e['samples']); N['eye_B'] = sum(1 for e in E.values() if 'B' in e['samples']); N['eye_E'] = sum(1 for e in E.values() if 'E' in e['samples'])
N['eye_same'] = sum(1 for e in E.values() if e['reader1'] == e['reader2']); N['eye_ocr_same'] = sum(1 for e in E.values() if e['ocr'] in FF and e['reader1'] == e['reader2'] == e['ocr']); N['eye_ocr_n'] = sum(1 for e in E.values() if e['ocr'] in FF)
ft = rd('eye/founders-table.out'); m = re.search(r'FOUNDERS: (\d+) strips; of the (\d+) from the Internet Archive the reader\'s word is the recognised word in (\d+)', ft); N['found_strips'], N['found_ia'], N['found_same'] = map(int, m.groups())
g = [r for r in P if r['y'] and r['y'] < 1865 and r['word'] in FF]; N['pre65'] = len(g); N['pre65_fail'] = sum(1 for r in g if r['word'] == 'fail')
g = [r for r in P if r['y'] and 1865 <= r['y'] <= 1869 and r['word'] in FF]; N['y65'] = len(g); N['y65_fail'] = sum(1 for r in g if r['word'] == 'fail'); gp = [r for r in g if r['word'] == 'fail' and 'paragraph' in r['sources']]; N['y65_para'] = len(gp); N['y65_simpson'] = sum(1 for r in gp if kind(r) in ('I', 'we')); N['y65_I'] = sum(1 for r in gp if kind(r) == 'I'); N['y65_we'] = sum(1 for r in gp if kind(r) == 'we')
late = [r for r in para if r['y'] and r['y'] >= 1900 and r['word'] in FF]; al = [r for r in late if r['form'] == 'alone']; wn = [r for r in late if r['form'] == 'with neighbours']
N['c_alone_n'] = len(al); N['c_alone_fail'] = sum(1 for r in al if r['word'] == 'fail'); N['c_with_n'] = len(wn); N['c_with_fail'] = sum(1 for r in wn if r['word'] == 'fail'); N['c_alone'] = round(100 * N['c_alone_fail'] / len(al)); N['c_with'] = round(100 * N['c_with_fail'] / len(wn))
N['today_first'] = min(r['y'] for r in pf if kind(r) == 'today' and r['y']); N['poss_first'] = min(r['y'] for r in pf if kind(r) == 'poss' and r['y']); N['today_alone_first'] = min(r['y'] for r in pf if kind(r) == 'today' and r['y'] and r['form'] == 'alone')
N['fail_line'] = sum(1 for r in P if r['word'] == 'fail' and 'paragraph' not in r['sources']); N['fall_line'] = sum(1 for r in P if r['word'] == 'fall' and 'paragraph' not in r['sources'])
N['later_fall_in_fall'] = sum(1 for r in para if r['later'] == 'fall' and r['word'] == 'fall'); N['later_n_fall'] = sum(1 for r in para if r['later'] in FF and r['word'] == 'fall')
# the sealed odds' mean
N['odds_mean'] = '%.2f' % (sum(float(x) for x in re.findall(r'\*\*(0\.\d\d)\*\*', rd('sealed-1/expectations-1.as-sealed.md'))) / 14)
nb = rd('eye/neighbours-table.out')
m = re.search(r'Of the (\d+) strips the program calls alone, the reader finds neighbours in (\d+); of the (\d+) it calls with neighbours, the reader finds none in (\d+)', nb); N['nb_prog_alone'], N['nb_prog_alone_wrong'], N['nb_prog_with'], N['nb_prog_with_wrong'] = map(int, m.groups())
m = re.search(r'of the 40 strips recognised as "fail", (\d+) quote the sentence alone and (\d+) have its neighbours; of the 40 recognised as "fall", (\d+) and (\d+)', nb); N['nb_fail_alone'], N['nb_fail_with'], N['nb_fall_alone'], N['nb_fall_with'] = map(int, m.groups())
m = re.search(r'alone, about (\d+) with "fail" and (\d+) with "fall" \((\d+) in 100 "fail"\); with neighbours, about (\d+) and (\d+) \((\d+) in 100 "fail"\)', nb); N['nb_est_alone'], N['nb_est_with'] = int(m.group(3)), int(m.group(6))
m = re.search(r'1900 and after: "fail" alone (\d+), with neighbours (\d+); "fall" alone (\d+), with neighbours (\d+)', nb); N['nb_late_fail_alone'], N['nb_late_fail_with'], N['nb_late_fall_alone'], N['nb_late_fall_with'] = map(int, m.groups())
N['f_which_we'] = sum(1 for r in pf if r['cause'] == 'which we deem'); N['f_that_we'] = sum(1 for r in pf if r['cause'] in ('that we deem', 'we deem')); N['f_we_marks'] = sum(1 for r in pf if kind(r) == 'we' and r['marks']); N['f_we_nomarks'] = N['f_we'] - N['f_we_marks']
N['l_which_we'] = sum(1 for r in pl if r['cause'] == 'which we deem'); N['l_that_we'] = sum(1 for r in pl if r['cause'] in ('that we deem', 'we deem'))
b20 = [r for r in P if r['word'] == 'fail' and r['y'] and r['y'] < 1920]; N['b20_fail'] = len(b20); N['b20_I'] = sum(1 for r in b20 if r['cause'] == 'which i deem'); N['b20_we'] = sum(1 for r in b20 if 'paragraph' in r['sources'] and kind(r) == 'we')
lt = [r for r in para if r['later'] in FF]; tt = lambda r: re.sub(r'[^a-z0-9]', '', r['title'].lower())[:40]; lf = collections.Counter(tt(r) for r in lt if r['later'] == 'fall')
N['later_titles'] = len(set(tt(r) for r in lt)); N['later_fall_titles'] = len(lf); N['later_fall_top'] = lf.most_common(1)[0][1]; N['later_fall_deem'] = sum(1 for r in lt if r['later'] == 'fall' and r['cause'] == 'which we deem')
N['eye_lot'] = sum(1 for e in E.values() if e['ocr'] in FF and ('A' in e['samples'] or 'B' in e['samples'])); N['eye_named'] = N['eye_ocr_n'] - N['eye_lot']
N['today_alone_first'] = min(r['y'] for r in pf if kind(r) == 'today' and r['y'] and r['form'] == 'alone')
def loc(name):
    """the newspaper pages of a search of the Library of Congress on which the passage was found: (day, the word as recognised)"""
    out = []; day = None
    for l in rd(name).split('\n'):
        m = re.match(r'^(\d{4}-\d\d-\d\d)  ', l)
        if m: day = m.group(1)
        m = re.search(r'as recognised: .*?\b(fa[il]l) i[nu] the struggle', l)
        if m and day: out.append((day, m.group(1)))
    return sorted(set(out))
lb = loc('loc-before.out'); ls = loc('loc-spring65.out')
N['loc_pre65'] = sum(1 for d, w in lb if d < '1865'); N['loc_pre65_fall'] = sum(1 for d, w in lb if d < '1865' and w == 'fall'); N['loc_may65'] = len(ls); N['loc_may65_fail'] = sum(1 for d, w in ls if w == 'fail'); N['loc_first_fail'] = min(d for d, w in lb + ls if w == 'fail')
iadays = set(m.group(0) for r in P if r['y'] and r['y'] < 1865 and r['word'] in FF for m in [re.search(r'18\d\d-\d\d-\d\d', ' '.join(r['ids']) + ' ' + r['title'])] if m)
N['pre_both'] = sum(1 for d, w in lb if d < '1865' and d in iadays); N['pre_all'] = N['pre65'] + N['loc_pre65'] - N['pre_both']          # a paper of the same day in both libraries is one printing
lt2 = rd('eye/later-table.out'); m = re.search(r'Of the (\d+) strips recognised with "fall" in the later sentence the reader finds "fall" in (\d+); of the (\d+) recognised with "fail", "fail" in (\d+)', lt2)
N['later_eye_n'] = int(m.group(1)) + int(m.group(3)); N['later_eye_fall'] = int(m.group(2)); N['later_eye_fail'] = int(m.group(4)); N['later_eye_cut'] = len(re.findall(r'\| fai \(not sure\)', lt2)); assert N['later_eye_fail'] + N['later_eye_cut'] == int(m.group(3)) and N['later_eye_fall'] == int(m.group(1)) == 12
m = re.search(r'In italics in (\d+) of the (\d+); with none in (\d+); not to be told in (\d+)', rd('eye/italics-table.out')); N['ital_yes'], N['ital_n'], N['ital_none'] = int(m.group(1)), int(m.group(2)), int(m.group(3)); assert (N['ital_yes'], N['ital_n'], N['ital_none'], int(m.group(4))) == (5, 17, 12, 0)
T = collections.defaultdict(set)
for r in P:
    if r['word'] in FF: T[re.sub(r'[^a-z0-9]', '', r['title'].lower())[:40]].add(r['word'])
c = collections.Counter('both' if len(v) == 2 else list(v)[0] for v in T.values()); N['title_fail'], N['title_fall'], N['title_both'] = c['fail'], c['fall'], c['both']
json.dump(N, open(R + 'numbers.json', 'w'), indent=1); print('%d figures' % len(N))
# the page's table: by five years, fall and fail, and of the fail the wording where it is known
rows = []
for y0 in range(1860, 2025, 5):
    g = [r for r in P if r['y'] and y0 <= r['y'] < y0 + 5 and r['word'] in FF]
    rows.append(dict(y=y0, fall=sum(1 for r in g if r['word'] == 'fall'), fail=sum(1 for r in g if r['word'] == 'fail'),
                     simpson=sum(1 for r in g if r['word'] == 'fail' and 'paragraph' in r['sources'] and kind(r) in ('I', 'we')), poss=sum(1 for r in g if r['word'] == 'fail' and 'paragraph' in r['sources'] and kind(r) == 'poss'),
                     today=sum(1 for r in g if r['word'] == 'fail' and 'paragraph' in r['sources'] and kind(r) == 'today')))
N['pic_n'] = sum(r['fall'] + r['fail'] for r in rows); N['since1960_share'] = round(100 * sum(r['fail'] for r in rows if r['y'] >= 1960) / sum(r['fall'] + r['fail'] for r in rows if r['y'] >= 1960)); json.dump(N, open(R + 'numbers.json', 'w'), indent=1)
json.dump(rows, open(R + 'page-data.json', 'w')); print('page-data.json: %d spans of five years; %d printings in them' % (len(rows), sum(r['fall'] + r['fail'] for r in rows)))
