# page_seven.py: builds seven.html from seven.src.html. Every figure in the page's words comes from the scored output of the
# study (~/seven/out/real.json, real.out, worlds.out) and every comparison the words make is asserted here.
#   page_seven.py [OUT.html]   (no argument: ~/site/seven.html with its pictures; then the readers' paragraph must exist)
import os, re, sys, math, html, shutil, json
H = os.path.expanduser; R = H('~/seven/'); P = os.path.dirname(os.path.abspath(__file__)) + '/'
rd = lambda p: open(p, encoding='utf-8').read(); flat = lambda t: ' '.join(t.split())
J = json.load(open(R + 'out/real.json')); AF = json.load(open(R + 'out/after.json')); A2 = json.load(open(R + 'out/after2.json')); CK50 = flat(rd(H('~/night/check/check-self-50.md'))); DUN = rd(R + 'lit/dunwoody1883.txt'); AFT = rd(R + 'out/after.out'); CK49 = flat(rd(H('~/night/check/check-self-49.md'))); REAL = rd(R + 'out/real.out'); WORLDS = rd(R + 'out/worlds.out'); SHEET = rd(R + 'sheet/expectations-seven.md'); PLOTS = rd(P + 'plots.out')
s = rd(P + 'seven.src.html'); S_FLAT = flat(s)
def put(tag, val):
    global s
    assert tag in s, tag; s = s.replace(tag, str(val))
def has(text, *needles):
    for n in needles: assert n in text, n
def said(*phrases):
    for p in phrases: assert flat(p) in S_FLAT, p
NAME = {'EGLL': 'Heathrow', 'EGKK': 'Gatwick', 'EGSS': 'Stansted', 'EGBB': 'Birmingham', 'EGNX': 'East Midlands', 'EGCC': 'Manchester', 'EGGP': 'Liverpool', 'EGNM': 'Leeds Bradford', 'EGNT': 'Newcastle', 'EGGD': 'Bristol', 'EGTE': 'Exeter', 'EGSH': 'Norwich', 'EGHI': 'Southampton'}
pc = lambda x: f'{100 * x:.0f}'; pc1 = lambda x: f'{100 * x:.1f}'
# ---------- the sealed plan, the amendment, the output ----------
sealed = rd(R + 'SEALED-AT').strip(); amended = rd(R + 'AMENDED-AT').strip(); assert sealed == '2026-12-13T16:14:45Z' and amended > sealed
has(REAL, 'fingerprinted at 2026-12-13T16:14:45Z', 'amendment 1'); has(rd(R + 'out/fetch.out'), 'done 338 requests')
first_fetch = re.search(r'^(\d\d:\d\d:\d\d) EGLL 2000', rd(R + 'out/fetch.out'), re.M).group(1); assert first_fetch > '16:14:45'          # the first report was fetched after the seal
L = J['lines']; assert [k for k in L if L[k]] == ['S1', 'S2', 'S6', 'S8'] and [k for k in L if not L[k]] == ['S5', 'S3', 'S4']
said('four held and three failed', 'Three failed.', 'Four held:', 'I gave that 85 chances in 100', 'One thing was changed after that plan was locked and before anything was counted'); has(SHEET, 'First 0.85, final 0.85.', 'b7 is at least 0.88', 'p7 lies from 0.60 to 0.80', 'r7 is at least 3')
# ---------- the main figures ----------
p7, q7, b7, r7 = J['p7'], J['q7'], J['b7'], J['r7']; kept = list(J['kept']); rnd = list(J['round'])
assert len(kept) == 13 and len(rnd) == 11 and set(kept) == set(NAME); said('thirteen English airfields', 'every one of the thirteen airfields', 'the eleven airfields that report round the clock', 'from Newcastle to Exeter', 'the 26 years from 2000 to 2025')
assert 0.55 <= p7 < 0.65 and J['p7_range'][0] > 0.5; said('about six mornings in ten', 'right more often than not')
assert 0.15 < J['nrain'] / J['ncase'] < 0.18; said('about one in six')
assert b7 - p7 > 0.2 and q7 > b7 > p7; said('would be right far more often than the saying is on the mornings it speaks of')
A = {k: J['beside'][f'after{k}'] for k in (1, 2, 3, 4, 6)}; assert abs(A[4]['p'] - p7) < 1e-9 and 0.48 <= A[2]['p'] <= 0.53 and A[1]['p'] < A[2]['p'] < A[3]['p'] < A[4]['p'] < A[6]['p']; said('By nine it is the toss of a coin', "the saying's eleven is a little better than that")
st = J['stations']; lo = min(kept, key=lambda k: st[k][0]); hi = max(kept, key=lambda k: st[k][0]); assert st[lo][0] > 0.5
for tag, val in (('{{P100}}', pc(p7)), ('{{B100}}', pc(b7)), ('{{Q100}}', pc(q7)), ('{{R7}}', f'{r7:.1f}'), ('{{NRAIN}}', f"{J['nrain']:,}"), ('{{NCASE}}', f"{J['ncase']:,}"), ('{{P7}}', pc1(p7)), ('{{P7LO}}', pc1(J['p7_range'][0])), ('{{P7HI}}', pc1(J['p7_range'][1])),
                 ('{{A1}}', pc(A[1]['p'])), ('{{A2}}', pc(A[2]['p'])), ('{{A3}}', pc(A[3]['p'])), ('{{A4}}', pc(A[4]['p'])), ('{{A6}}', pc(A[6]['p'])), ('{{R7LO}}', f"{J['r7_range'][0]:.1f}"), ('{{R7HI}}', f"{J['r7_range'][1]:.1f}"),
                 ('{{PMIN}}', pc(st[lo][0])), ('{{PMINNAME}}', NAME[lo]), ('{{PMAX}}', pc(st[hi][0])), ('{{PMAXNAME}}', NAME[hi])):
    s = s.replace(tag, val)
# ---------- the hours ----------
Hh = {int(h): v for h, v in J['hours'].items()}; rr = [Hh[h]['r'] for h in range(24)]; hmin = min(range(24), key=lambda h: rr[h]); hmax = max(range(24), key=lambda h: rr[h]); assert hmin == 11 and hmax == 23 and 7 not in (hmin, hmax)
d3, d3r = J['d3'], J['d3_range']; assert d3r[0] < 0 < d3r[1] and J['d4_range'][0] < 0 < J['d4_range'][1]; said('seven does not stand out', 'no better and no worse news than rain before the average hour', 'Neither showed')
for tag, val in (('{{R7RTC}}', f"{rr[7]:.2f}"), ('{{RMEAN}}', f"{J['mean_others']:.2f}"), ('{{D3}}', f'{d3:+.2f}'.replace('-', '−')), ('{{D3LO}}', f'{d3r[0]:+.2f}'.replace('-', '−')), ('{{D3HI}}', f'{d3r[1]:+.2f}')): s = s.replace(tag, val)
# ---------- beside ----------
Bs = J['beside']; s = s.replace('{{PANY}}', pc1(Bs['every kind of falling precipitation']['p7'])).replace('{{PGMT}}', pc1(Bs['the clock at Greenwich time all year']['p7'])).replace('{{PSUM}}', pc1(Bs['April to September']['p7'])).replace('{{PWIN}}', pc1(Bs['October to March']['p7']))
auto = {k: Bs[f'auto {k}'] for k in kept}; assert sum(0.30 <= auto[k][0] <= 0.50 for k in kept) == 4 and all(auto[k][0] <= 0.06 for k in kept if not 0.30 <= auto[k][0] <= 0.50); said('At four of the airfields (Heathrow, Stansted, Manchester and Bristol) a third to a half of the reports are made by an automatic sensor'); assert {k for k in kept if auto[k][0] >= 0.30} == {'EGLL', 'EGSS', 'EGCC', 'EGGD'}
# ---------- looked at afterwards (out/after.json, made by src/after.py after the checker's reading) ----------
AS = AF['stations']; assert min(kept, key=lambda k: AS[k]['p']) == lo == 'EGNM' and max(kept, key=lambda k: AS[k]['p']) == hi == 'EGGP' and 0.495 <= AS[lo]['p_range'][0] < 0.505
_el = {x['properties']['sid']: x['properties']['elevation'] for x in json.load(open(R + 'data/gb_asos.geojson'))['features']}; assert max(kept, key=lambda k: _el[k]) == 'EGNM' and min(kept, key=lambda k: st[k][2]) == 'EGNM'; said('which stands highest above the sea and has the wettest elevens of them all')
PLn = AF['plain']; assert PLn['p_max_h'] == 7 and PLn['diff_range'][0] > 0 and 0.55 <= PLn['top'] <= 0.65 and A2['second']['h'] == 20 and abs(A2['gap']['v'] - PLn['diff']) < 1e-9
assert 0.15 <= A2['nolink']['v'] / A2['gap']['v'] <= 0.25 and A2['left']['lo'] > 0 and 0.4 <= A2['seven_day']['v'] / A2['left']['v'] <= 0.6 and A2['daynight']['lo'] > 0 and abs(100 * A2['seven_day']['v'] - 1) < 0.3 and A2['order'][0] == 7
has(CK50, 'the clock gives 0.5 in 100 of the gap of 2.6, a fifth and not a half', '| left over | +2.1 | +1.1 to +3.0', 'REQUIRED 4. SUGGESTED 4.', 'Rain arrives least after a dry hour before seven in the evening')
said('That is the most of any hour of the day, though eight in the evening is close behind', 'Seven leads in only six of ten redrawings of the months', 'About a fifth of that gap', 'about half belongs to the daytime and not to seven', 'got half the gap where the right reckoning gives a fifth', 'about one morning in a hundred', 'by about one morning in a hundred over the other hours of the day', 'It would have lost', 'Both came from my checker'); has(rd(R + 'sheet/first-expectations-seven.md'), 'p7 is below the mean of the 23 other p_h. Chance 0.50')
rlo = min(kept, key=lambda k: AS[k]['r']); rhi = max(kept, key=lambda k: AS[k]['r']); assert (rlo, rhi) == ('EGGP', 'EGHI'); has(DUN, 'If it rains before seven,', 'It will clear before eleven.', 'It will cease before eleven.', 'Original publication: Washington: Government Printing Office, 1883'); said('the saying was in print by 1883', 'printed it in 1883'); assert len(re.findall(r'^\d\. ', rd(R + 'sheet/prior-search-3.txt'), flags=re.M)) == 2; said('two queries', 'two more', 'Four queries are not a survey')
ND = AF['night_day']; assert ND['diff_range'][0] > 0; V = AF['vicinity']; assert V['nrain'] == J['nrain'] and 0.08 <= V['share_of_fine'] <= 0.12; said('On about one in ten of those fine elevens something was reported near the airfield all the same', 'On about one in ten of the fine elevens something was reported'); ST2 = A2['strict']; assert abs(ST2['p'] - V['strict']) < 1e-9 and ST2['q'] > ST2['b'] > ST2['p']
YR = {int(y): v for y, v in AF['years'].items()}; big = {y: v for y, v in YR.items() if v['nst'] >= 10}; ymin = min(big.values(), key=lambda v: v['p'])['p']; ymax_y = max(big, key=lambda y: big[y]['p']); ymins = sorted(y for y in big if round(100 * big[y]['p']) == round(100 * ymin))
assert sorted(AF['all26']) == ['EGKK', 'EGLL'] and all(YR[y]['nst'] == 2 for y in (2000, 2004, 2006)) and YR[2005]['nst'] == 4 and min(J['kept'].values()) == 13 and sorted(J['kept'].values())[-3] == 22
assert max(J['kept'].values()) == 26 and min(J['round'].values()) == 10 and max(J['round'].values()) == 25; said('Only Heathrow and Gatwick have all 26 years in the archive', '13 to 26 years of each', 'Eleven of them have too few usable reports in the archive to be counted in 2000, 2004 and 2006, and nine in 2005', 'so three of the years rest on Heathrow and Gatwick alone and a fourth on four airfields', 'Exeter and Southampton lose more years besides'); assert AF['sees_off']['same']; said('with the rule taken out every count on this page is the same')
has(CK49, 'The change at the four less the change at the eight: p7 +0.011 (-0.023 to +0.045)', 'of all rows it is 325,921', '163 usable reports whose `wxcodes` is a run of five, six or nine slashes and 87 with a lone "-"', 'Two programs agree', 'REQUIRED 4. SUGGESTED 6.'); assert 163 + 87 == 250
assert 0.4 <= AF['plain_null']['mean'] / PLn['diff'] <= 0.6          # my first attempt: half the gap
has(AFT, '(3) The contrast of (2) with nothing there', '(7) The rule SEES taken out altogether')
for tag, val in (('{{PMINLO}}', pc(AS[lo]['p_range'][0])), ('{{RDAY}}', f"{ND['day']:.1f}"), ('{{RNIGHT}}', f"{ND['night']:.1f}"), ('{{NDLO}}', f"{ND['diff_range'][0]:.2f}"), ('{{NDHI}}', f"{ND['diff_range'][1]:.2f}"), ('{{PL7}}', pc1(PLn['p7'])), ('{{PLOTH}}', pc1(PLn['others'])),
                 ('{{PL20}}', pc1(A2['P'][20])), ('{{GAP}}', f"{100 * A2['gap']['v']:.1f}"), ('{{NOLINK}}', f"{100 * A2['nolink']['v']:.1f}"), ('{{DAYNIGHT}}', f"{100 * A2['daynight']['v']:.1f}"), ('{{DNLO}}', f"{100 * A2['daynight']['lo']:.2f}"), ('{{DNHI}}', f"{100 * A2['daynight']['hi']:.2f}"), ('{{SDLO}}', f"{100 * A2['seven_day']['lo']:.2f}"), ('{{SDHI}}', f"{100 * A2['seven_day']['hi']:.2f}"),
                 ('{{QSTRICT}}', pc1(ST2['q'])), ('{{BSTRICT}}', pc1(ST2['b'])), ('{{RTCMIN}}', str(min(J['round'].values()))), ('{{RTCMAX}}', str(max(J['round'].values()))), ('{{RSTMIN}}', f"{AS[rlo]['r']:.2f}"), ('{{RSTMINNAME}}', NAME[rlo]), ('{{RSTMAX}}', f"{AS[rhi]['r']:.2f}"), ('{{RSTMAXNAME}}', NAME[rhi]), ('{{RSUM}}', f"{Bs['April to September']['r7']:.2f}"), ('{{RWIN}}', f"{Bs['October to March']['r7']:.2f}"), ('{{PSTRICT}}', pc1(V['strict'])), ('{{YMIN}}', pc(ymin)), ('{{YMINYEARS}}', ', '.join(str(y) for y in ymins)), ('{{YMAX}}', pc(big[ymax_y]['p'])), ('{{YMAXYEAR}}', str(ymax_y))):
    s = s.replace(tag, val)
# ---------- the worlds ----------
has(WORLDS, 'ALL WORLDS PASS'); w1 = float(re.search(r'>>> W1: PASS\. r7 = ([\d.]+)', WORLDS).group(1)); w2a = float(re.search(r'W2 two hours: PASS\. p_h differs from b_h by at most ([\d.]+)', WORLDS).group(1)); w2b = float(re.search(r'W2 twenty-four hours: PASS\. p_h differs from [\d.]+ by at most ([\d.]+)', WORLDS).group(1))
m4 = re.search(r'the range of p7 holds the truth in (\d+) and the range of r7 in (\d+)', WORLDS); assert rd(R + 'out/worlds-first.out').count('>>> W1: FAIL') == 1
for tag, val in (('{{W1R}}', f'{w1:.2f}'), ('{{W2A}}', f'{w2a:.2f}'), ('{{W2B}}', f'{w2b:.2f}'), ('{{W4P}}', m4.group(1)), ('{{W4R}}', m4.group(2)), ('{{SEALED}}', '16:14 UTC on 13 December 2026')): s = s.replace(tag, val)
has(rd(R + 'sheet/amendment-1.md'), 'BEFORE any share', 'Every definition, window, figure, line, chance, reading rule and world of the sheet stands as sealed'); said('gave the same output to the byte')
import hashlib; assert hashlib.sha256(open(R + 'out/worlds.out', 'rb').read()).hexdigest() in rd(R + 'SHA256SUMS-seven')
# ---------- what was known ----------
MO = flat(rd(R + 'lit/metoffice-lore.txt')); has(MO, 'Whilst this can sometimes mean that a low-pressure front may have moved through in a morning, this is not always the case and rain can (and often does) stay around for longer than a morning. Whilst this saying may sometimes be true, it is far from reliable.')
has(SHEET, "The Met Office's\npage on weather lore says it is often right"); PS = rd(R + 'sheet/prior-search.txt'); assert len(re.findall(r'^\d\. ', PS, flags=re.M)) == 2; said('two queries', '"may sometimes be true" but "is far from reliable"', 'I had not read the page')
# ---------- alt texts ----------
s = s.replace('{{ALT1}}', f"A chart with two lines. After rain between six and seven, the number of mornings in 100 that were dry rises through the morning: {pc(A[1]['p'])} in the hour from eight, {pc(A[2]['p'])} from nine, {pc(A[3]['p'])} from ten, {pc(A[4]['p'])} from eleven and {pc(A[6]['p'])} from one in the afternoon. For mornings without rain between six and seven the line is nearly flat and far higher: {pc(A[1]['q'])}, {pc(A[2]['q'])}, {pc(A[3]['q'])}, {pc(A[4]['q'])} and {pc(A[6]['q'])}.")
s = s.replace('{{ALT2}}', f"A chart of 24 points, one for each hour of the day, each with a short bar for its range. All lie between {min(rr):.1f} and {max(rr):.1f}: a wet hour four hours on is that many times as likely after rain in the hour before as without it. The point for seven in the morning, {rr[7]:.2f}, sits in the middle of the others; the lowest is for eleven in the morning and the highest for eleven at night.")
has(PLOTS, f"after rain before seven {[round(100 * A[k]['p'], 1) for k in (1, 2, 3, 4, 6)]}", 'lowest at hour 11 highest at 23')
assert '{{' not in s, re.findall(r'\{\{[A-Z0-9]+\}\}', s)
# ---------- tables ----------
def table(head, rows): return '<div class="tablewrap"><table>\n<tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr>\n' + '\n'.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '\n</table></div>'
LN = [('S1', 'After rain before seven, the hour from eleven is dry more often than not (and so is the low end of its range)', '0.85, 0.85', f"{pc1(p7)} in 100, range from {pc1(J['p7_range'][0])}"),
      ('S2', 'That share lies from 60 to 80 in 100', '0.60, 0.50', f'{pc1(p7)}'), ('S5', 'On all mornings the hour from eleven is dry at least 88 times in 100', '0.60, 0.50', f'{pc1(b7)}'),
      ('S6', 'Rain before seven makes a wet eleven at least 3 times as likely (the low end of the range above 2)', '0.80, 0.70', f"{r7:.2f}, range from {J['r7_range'][0]:.2f}"),
      ('S3', 'Early rain is worse news than rain at the average hour (the range of the difference clear of nought)', '0.55, 0.45', f"the difference is {d3:+.2f}, range {d3r[0]:+.2f} to {d3r[1]:+.2f}"),
      ('S4', 'Afternoon rain (before one to seven in the evening) is the best news (range clear of nought)', '0.50, 0.40', f"the difference is {J['d4']:+.2f}, range {J['d4_range'][0]:+.2f} to {J['d4_range'][1]:+.2f}"),
      ('S8', 'At every airfield the share is above a half', '0.75, 0.65', f"the lowest is {pc1(st[lo][0])} ({NAME[lo]})")]
put('<!--LINES-->', table(['', 'what I expected', 'my chance: first, final', 'what came', ''], [(k, w, c, r, 'held' if L[k] else 'FAILED') for k, w, c, r in LN]))
put('<!--HOURS-->', table(['rain in the hour before', 'airfield-days', 'rainy', 'p', 'q', 'b', 'r (range)'], [(f'{h}:00', f"{Hh[h]['n_cases']:,}", f"{Hh[h]['n_rain']:,}", f"{Hh[h]['p']:.3f}", f"{Hh[h]['q']:.3f}", f"{Hh[h]['b']:.3f}", f"{Hh[h]['r']:.2f} ({Hh[h]['r_range'][0]:.2f} to {Hh[h]['r_range'][1]:.2f})") for h in range(24)]))
put('<!--STATIONS-->', '<p>For the saying itself (rain between six and seven, the hour from eleven). A year of an airfield is used if at least 250 of its days have two usable reports in each of the two hours. The last two columns are the share of reports made by an automatic sensor in each hour.</p>\n' +
    table(['airfield', 'years used', 'round the clock', 'rainy mornings', 'dry at eleven after rain, in 100', 'without rain', 'all mornings', 'automatic, 6 to 7', '11 to 12'],
          [(NAME[k], J['kept'][k], J['round'].get(k, 'no'), f'{st[k][4]:,}', pc1(st[k][0]), pc1(st[k][1]), pc1(st[k][2]), f'{auto[k][0]:.2f}', f'{auto[k][1]:.2f}') for k in kept]))
put('<!--YEARS-->', '<p>The years of each airfield that are not in the count (fewer than 250 days with two usable reports in each of the two hours):</p>\n' + table(['airfield', 'years not used'], [(NAME[k], ', '.join(str(y) for y in AF['not_used'][k]) or 'none') for k in kept]))
CK = P + 'checked-seven.txt'; put('<!--CHECKED-->', rd(CK).strip() if os.path.exists(CK) else 'Nobody has read this page yet.')
RD = P + 'readers-seven.txt'; put('<!--READERS-->', rd(RD).strip() if os.path.exists(RD) else '<p>Nobody has read this page yet.</p>')
put('<!--SOURCES-->', '<p>The reports: the Iowa Environmental Mesonet, Iowa State University, its archive of airport weather reports and the download service it offers to programs (<a href="https://mesonet.agron.iastate.edu/request/download.phtml">mesonet.agron.iastate.edu</a>); 338 requests, one airfield and one year each, on 13 December 2026. The reports themselves are not copied here (418 MB); the program that fetched them is. '
    'The Met Office\'s page: <a href="https://www.metoffice.gov.uk/weather/learn-about/weather/how-weather-works/red-sky-at-night">Red sky at night and other weather lore</a>, read on 13 December 2026.</p>\n'
    '<p>The plan as locked and its first draft, the amendment, the three readers\' lists, the programs, the made-up worlds and everything the scoring program printed: <a href="files/seven/index.html">files/seven</a>.</p>')
story = s[s.index('<h1'):s.index('<div class="check">')]; story = re.sub(r'<img[^>]*>', ' ', story); words = len(html.unescape(re.sub(r'<[^>]+>', ' ', story)).split())
put('<!--MINUTES-->', math.ceil(words / 230)); assert '<!--' not in s, re.findall(r'<!--[A-Z0-9]+-->', s)
o = sys.argv[1] if len(sys.argv) > 1 else H('~/site/seven.html')
if len(sys.argv) == 1:
    assert os.path.exists(RD) and os.path.exists(CK), "the readers' paragraph or the checker's sentence is not in yet"
    for f in ('seven-clearing.png', 'seven-hours.png'): shutil.copy(P + 'img/' + f, H('~/site/img/' + f))
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes')
