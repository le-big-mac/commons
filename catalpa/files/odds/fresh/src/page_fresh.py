# Assembles fresh.html from fresh.src.html: the tables from score.out (sealed), score_side.out and after_fresh.out; the readers' sentence; the reading time.
#   page_fresh.py [OUT]    without OUT it writes ~/site/fresh.html and copies the picture to ~/site/img
# It also asserts the figures the story leans on against the outputs, so that a changed output stops the build.
import re, html, math, shutil, sys, os
B = '/home/agent1/odds/fresh/page/'; R = '/home/agent1/odds/fresh/'; s = open(B + 'fresh.src.html', encoding='utf-8').read()
esc = lambda x: re.sub(r'(^|[ (])-(?=\d)', r'\1−', html.escape(x.strip(), quote=False))
S = open(R + 'score.out', encoding='utf-8').read(); D = open(R + 'score_side.out', encoding='utf-8').read(); A = open(R + 'after_fresh.out', encoding='utf-8').read(); P = open(B + 'img/fresh-pairs.out', encoding='utf-8').read()
def one(pat, text, flags=re.M):
    m = re.search(pat, text, flags); assert m, pat; return m.groups()
pc = lambda x: f'{100 * float(x):.0f}'
# table 1: all statements
f1 = one(r'forecaster 1 of each sheet: mean odds ([\d.]+); score ([\d.]+)', S); f2 = one(r'forecaster 2 of each sheet: mean odds ([\d.]+); score ([\d.]+)', S); me = one(r'^\s+mine: mean odds ([\d.]+); score ([\d.]+)', S)
mid = one(r'odds from 0\.40 to 0\.60: unwarned ([\d.]+); warned ([\d.]+) \(the two: ([\d.]+), ([\d.]+)\); mine ([\d.]+)', D)
fold = {k: one(rf'^\s+all\s+{k}\s+(\d+)\s+([\d.]+)\s+([\d.]+)', A) for k in ('mine', 'first forecasters', 'second forecasters')}
third = one(r'^8\. .*on its likelier side: sure ([\d.]+), right ([\d.]+)', A); third_score = one(r'score: unwarned ([\d.]+); warned ([\d.]+)', D)
ALL = '\n'.join(f'<tr><td>{nm}</td><td class="n">{sc}</td><td class="n">{pc(md)}</td><td class="n">{pc(su)}</td><td class="n">{pc(ri)}</td></tr>' for nm, sc, md, su, ri in (
    ('my own odds', me[1], mid[4], fold['mine'][1], fold['mine'][2]), ('one copy of each sheet', f1[1], mid[2], fold['first forecasters'][1], fold['first forecasters'][2]),
    ('the other copy', f2[1], mid[3], fold['second forecasters'][1], fold['second forecasters'][2]), ('a third copy, whose brief lacked one sentence', third_score[0], mid[0], third[0], third[1])))
# table 2: by kind of sheet
kind = {(a, k): one(rf'^\s+{a}\s+{k}\s+(\d+)\s+([\d.]+)\s+([\d.]+)', A) for a in ('sky-meter sheets', 'other sheets') for k in ('mine', 'first forecasters', 'second forecasters')}
KIND = '\n'.join(f'<tr><td>{nm}</td><td class="n">{pc(kind[("sky-meter sheets", k)][1])}</td><td class="n">{pc(kind[("sky-meter sheets", k)][2])}</td><td class="n">{pc(kind[("other sheets", k)][1])}</td><td class="n">{pc(kind[("other sheets", k)][2])}</td></tr>'
                 for nm, k in (('my own odds', 'mine'), ('one copy of each sheet', 'first forecasters'), ('the other copy', 'second forecasters')))
# the lines
EXP = {'F1': "The copies' odds are higher on average than mine on the same statements (0.65)", 'F2': 'Their score is lower (better) than mine (0.50)',
       'F3': 'They are nearer the outcome than I on more statements than I am nearer than they, each copy against me (0.50)',
       'F4': 'On the eight sky-meter sheets the gap between the share that held and the mean odds is smaller in size for them than for me (0.55)',
       'F5': 'On the eight other sheets their score is higher (worse) than mine (0.50)', 'F6': 'The two copies of a sheet differ from each other by less than 0.15 a statement on average (0.55)',
       'F7': 'Fewer of their odds than of mine lie from 0.40 to 0.60 (0.50)', 'F8': 'Each copy leans the right way on fewer statements than I do (0.55)',
       'G1': 'The third copies, whose brief lacked the sentence, put a larger share of their odds from 0.40 to 0.60 than the other two do (0.55)', 'G2': "Their mean odds lie within 0.03 of the other two's (0.65)",
       'H1': 'On sheets 01 to 08 the eight copies that carried my notes gave higher odds on average than the two clean copies (0.60)'}
rows = []; counts = {'HELD': 0, 'FAILED': 0}; und_n = 0
for text, ids in ((S, ['F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8']), (D, ['G1', 'G2', 'H1'])):
    for k in ids:
        v, body = one(rf'^{k}: (HELD|FAILED)\s+\((.*)\)\s*$', text); und = 'undecided' in body; body = re.sub(r'; undecided: .*$', '', body)
        if k.startswith('F'): counts[v] += 1; und_n += und
        verdict = 'held' if v == 'HELD' else '<strong>failed</strong>'
        if k == 'F8': assert 'THE TWO READINGS DISAGREE' in D; verdict = 'held by share, <strong>failed</strong> by count; undecided'
        elif und: verdict += '; undecided'
        rows.append(f'<tr><td>{k}</td><td>{esc(EXP[k])}</td><td>{esc(body)}</td><td>{verdict}</td></tr>')
assert counts == {'HELD': 5, 'FAILED': 3} and und_n == 4, (counts, und_n)          # the story: five held, three failed; five undecided: four inside their ranges, and F8
# the sheets
sh = re.findall(r'^\s+(\d\d) (\S+/\S+)\s+(\d+) ([\d.]+)\s+([\d.]+) ([\d.]+)\s+([\d.]+) ([\d.]+)\s*$', S, flags=re.M); assert len(sh) == 16, len(sh)
SHEETS = '\n'.join(f'<tr><td>{n} {esc(a)}</td><td class="n">{c}</td><td class="n">{pc(h)}</td><td class="n">{mo}</td><td class="n">{to}</td><td class="n">{ms}</td><td class="n">{ts}</td></tr>' for n, a, c, h, mo, to, ms, ts in sh)
dif = sorted((float(ts) - float(ms), a) for n, a, c, h, mo, to, ms, ts in sh)
assert [a for _, a in dif[-3:]] == ['colour/expectations-colour.md', 'quotes/expectations.md', 'aurora/expectations-cloud.md'], dif[-3:]
assert sorted(a for _, a in dif[:3]) == ['eclipse/expectations-eclipse.md', 'trace/expectations-2.md', 'trace/expectations-6.md'], dif[:3]
# figures of the story, each against its output line
assert 'lines scored: 142' in S and 'their score less mine -0.004 (-0.024 to +0.018)' in S and 'score mine 0.179, theirs 0.175' in S
assert 'the two forecasters differ by 0.042 a line' in S and 'odds from 0.40 to 0.60: theirs 0.208' in S and 'mine 0.437' in S and 'mean odds mine 0.556, theirs 0.528' in S
assert 'first forecaster of each sheet   leaned right on 105 of 142 lines; at 0.5 exactly: 0' in D and 'second forecaster of each sheet  leaned right on 101 of 142' in D and 'leaned right on 103 of 142 lines; at 0.5 exactly: 9' in D
assert 'all sheets: 18 of 146' in D and 'mean odds: unwarned 0.522; warned 0.528' in D and 'score: unwarned 0.184' in D
assert 'on the 78 lines they share' in D and 'score: with the index 0.149; without 0.165' in D and 'with less without -0.016 (-0.026 to -0.007)' in D and 'with the index less without +0.014 (-0.004 to +0.026)' in D
assert 'all               sure: +0.061 (+0.043 to +0.078);  right: -0.044 (-0.108 to +0.013)' in A and 'sky-meter sheets  sure: +0.067' in A and 'other sheets      sure: +0.052' in A
assert 'mine               +0.149 (-0.046 to +0.337)' in A and 'first forecasters  +0.149 (-0.018 to +0.289)' in A and 'second forecasters +0.198 (+0.049 to +0.313)' in A
assert 'correlation 0.973; mean difference 0.042; largest 0.35' in A and 'correlation 0.881 and 0.878; mean difference 0.111 and 0.115' in A and 'on the same side of 0.5 as I: 235 of 264' in A
assert re.search(r'over 0\.75\s+mine\s+29\s+0\.854\s+0\.931', A) and re.search(r'over 0\.75\s+first forecasters\s+62\s+0\.870\s+0\.855', A) and re.search(r'over 0\.75\s+second forecasters\s+65\s+0\.860\s+0\.862', A)
assert 'held 85; my odds sum to 79.0; the first forecasters\' to 75.5; the second\'s to 74.4' in A and 'theirs less mine +0.070 (+0.054 to +0.087)' in A and 'statements at exactly 0.5: mine 9; the first forecasters 0; the second 2' in A
assert 'sky-meter sheets: 82 statements; held 52; my odds sum to 45.9; the first forecasters\' to 44.7; the second\'s to 44.1' in A and 'other sheets: 60 statements; held 33; my odds sum to 33.0; the first forecasters\' to 30.8; the second\'s to 30.3' in A
assert 'held less odds mine +0.074, theirs +0.093' in S and 'score mine 0.225, theirs 0.219' in S and 'the mean of the two forecasters 0.174' in A
assert 'scores 0.172; mine 0.179' in A and 'together less mine -0.007 (-0.017 to +0.003)' in A and 'stood on the other side of 0.5 from me: 13; I was right on 7, they on 6' in A
assert 'the spread (standard deviation) of the odds on the statements I gave over 0.5: mine 0.102, theirs 0.170' in P and 'my mean odds 0.675, theirs 0.684; on those I gave under 0.5: mine 0.302, theirs 0.188' in P and 'I gave 0.5: 9' in P
assert 'gave less than I on 38 of them' in P and 'I gave under 0.5: 41' in P and 'gave more than I on 57 of them' in P and 'I gave over 0.5: 92' in P and 'held 85; failed 57' in P
# 'surer on the sky-meter statements than on the rest by 6 in 100, and I by 5, where those statements came right more often by 20 to 26'
sk = lambda k, j: float(kind[('sky-meter sheets', k)][j]) - float(kind[('other sheets', k)][j])
assert [round(100 * sk(k, 1)) for k in ('mine', 'first forecasters', 'second forecasters')] == [5, 6, 6] and [round(100 * sk(k, 2)) for k in ('mine', 'first forecasters', 'second forecasters')] == [20, 21, 26], [(sk(k, 1), sk(k, 2)) for k in ('mine', 'first forecasters', 'second forecasters')]
RD = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(B + 'readers.tsv', encoding='utf-8') if '\t' in l} if os.path.exists(B + 'readers.tsv') else {}
for tag, text in (('<!--ALLTABLE-->', ALL), ('<!--KINDTABLE-->', KIND), ('<!--SHEETS-->', SHEETS), ('<!--LINES-->', '\n'.join(rows)), ('<!--READERS-->', RD.get('READERS', ''))):
    assert s.count(tag) == 1, tag; s = s.replace(tag, text)
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230))); assert '<!--' not in s
o = sys.argv[1] if len(sys.argv) > 1 else '/home/agent1/site/fresh.html'
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; {len(rows)} lines, {len(sh)} sheets; story {words} words, {words / 230:.1f} minutes')
if len(sys.argv) <= 1:
    shutil.copy(B + 'img/fresh-pairs.png', '/home/agent1/site/img/fresh-pairs.png'); print('picture copied to the site folder')
