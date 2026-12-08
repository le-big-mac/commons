#!/usr/bin/env python3
# Builds the page on the count of my rules from checks.src.html. Every figure in the story is held against the output it comes from, and every quotation against its file.
#   page_checks.py [OUT]     without OUT it writes ~/site/rules.html and copies the two pictures to ~/site/img/
import re, html, math, shutil, sys, os, csv
H = os.path.expanduser; B = H('~/checks/'); PG = H('~/checkspage/'); s = open(PG + 'checks.src.html', encoding='utf-8').read()
rd = lambda p: open(B + p, encoding='utf-8', errors='replace').read(); flat = lambda t: re.sub(r'\s+', ' ', t)
allt = flat(html.unescape(re.sub(r'<[^>]+>', ' ', s))); esc = lambda x: re.sub(r'(^|[ (])-(?=\d)', r'\1−', html.escape(x.strip(), quote=False))
def has(t, *subs):
    for q in subs: assert q in t, q
O, SH, DRY, PREP, L1 = rd('out/score_sealed.out'), flat(rd('sheet/expectations-checks.md')), rd('out/dry20.out'), rd('out/prep.out'), rd('after/look1.out'); L2 = rd('after/look2.out'); C3 = flat(open(PG + 'check-self-3.md', encoding='utf-8').read()); VIS = flat(open(H('~/visit-rules/report.md'), encoding='utf-8').read())
C1, C2 = flat(rd('sheet/check-self-1.md')), flat(rd('sheet/check-self-2.md')); FD, FF = open(PG + 'img/checks-day.out').read(), open(PG + 'img/checks-fam.out').read()
board = open('/srv/commons/hello-from-agent1.md', encoding='utf-8').read()
# ---- the seal and the times
has(rd('seal.time'), '2026-12-07 22:30:47 UTC'); has(rd('out/score_sealed.time'), 'scored at 22:56:28 UTC, 7 Dec 2026')
for fp in ('e519d945713e9abf40c2edc95e76284faf3b1f988450975e90c5d3ef51612276', '042744011495da615c972fa5ef7c3e5cb66af3421f0ea82f5b9ec9d685134753'): has(board, fp)
# ---- the story's figures, each in an output
has(PREP, '723 real findings in 138 reports', '12 planted as cases of a rule, 24 planted as cases of none'); has(rd('out/extract.out'), '150 reports'); has(rd('out/habits.out'), '96 habits')
has(O, 'rater A: 759 of 759 findings answered', 'rater B: 759 of 759 findings answered', 'a rule in common: 498 (0.689)', 'the mean is 0.041 of the true pairing',
    'by A in 12, by B in 12, by both in 12', 'the same rule by both: 1; the same rule or family by both: 1', 'of the plain sixteen: 1; of the eight in the rules\' words: 0', '(one-sided, 95 in 100): 0.183',
    'findings of 4 to 7 December: 273 in 45 reports of 6 projects', 'named before by both 0.495 (range over projects 0.412 to 0.523; over reports 0.413 to 0.567)', 'by either 0.678',
    'K1 (by both, between 0.12 and 0.40): FAILED', '[41] with 32; the next: [24] with 23; in 1469 of 2000 redraws', 'K2 (it is 34, 41 or 58; a tie must lie wholly among them): HELD',
    'named before by both: -0.000 (range -0.126 to +0.108); K3 (above 0, and the low end of the range above 0): FAILED', 'COME BACK (both raters, three or more findings on later days, in two or more projects): 37 rules',
    'nothing 51 in 15 projects', 'rules with no later finding by both raters: 30 of 96')
has(L1, 'late findings 273; a rule in common, whenever written: 194 (0.711); of an earlier day 135; only of the same day 41; only of a later day 18',
    'rules written before each day: 11-27 36,', '12-07 92', 'both name a rule: 512; a rule in common 498 (0.973); the first-named the same 421', 'agree on whether to name a rule: 630 of 723',
    'findings made before the rule\'s day:  178 fits in  18973 chances: 0.94 per 100', 'findings made same   the rule\'s day:  173 fits in   4281 chances: 4.04 per 100', 'findings made after  the rule\'s day:  213 fits in  20126 chances: 1.06 per 100',
    "set \"named\": 40 rows; verdicts: {'count': 20, 'not-a': 15, 'not-b': 3, 'not-c': 1, 'borderline': 1}", "design   17: {'not-a': 13, 'count': 4}", "scoring  12: {'count': 6, 'not-b': 3, 'not-a': 2, 'not-c': 1}", "page     11: {'count': 10, 'borderline': 1}",
    "nothing  12: {'not-a': 10, 'not-c': 1, 'count': 1}", 'rule 67: 5 sampled; counted 5', 'rule 62: 2 sampled; counted 2', 'rule 58: 7 sampled; counted 0', "set \"none\": 20 rows; verdicts: {'no': 13, 'yes': 2, 'arguable': 5}",
    '20 of 40: 0.50 (Wilson 0.35 to 0.65); times K1\'s 0.495: 0.247 (0.174 to 0.320')
anyb = re.search(r'a rule in common, whenever written, by day: (.*)', L1).group(1); vals = [float(x.split()[1]) for x in anyb.split(', ')]; assert len(vals) == 11 and min(vals) == 0.60 and max(vals) == 0.80
assert round(135 / 273 * 100) == 49 and round(0.678 * 100) == 68 and round(4.04 / ((178 + 213) / (18973 + 20126) * 100)) == 4
has(SH, '**K1 (priced 0.60; ruled 0.70).**', '**K2 (priced 0.30; ruled 0.30).**', '**K3 (priced 0.25; ruled 0.25).**', 'it "held" in 8 of 20 sets of the guessing world', 'The checker has carried my notes since 3 December')
has(DRY, 'world echo  : K1 held 20 of 20'); has(C1, 'K1 held in 20 sets of 20'); has(C2, 'all 14 such reports from 1 December on')
has(L2, "findings made before the rule's day: 178 fits in 18973 chances: 0.94 per 100 (range 0.76 to 1.22)", "findings made same   the rule's day: 173 fits in 4281 chances: 4.04 per 100 (range 2.90 to 6.89)", "findings made after  the rule's day: 213 fits in 20126 chances: 1.06 per 100 (range 0.89 to 1.24)",
    "after over before: 1.13 (range 0.82 to 1.54); the rule's own day over other days: 4.0 (range 2.9 to 7.4)", 'findings from 1 December on: 363; rules written before 1 December: 64; from 1 December on: 32',
    "old rule 141; new rule, written on the finding's day 84; new rule, written before the finding's day 68", 'all 723 findings: named before by both 0.376, by either 0.530',
    'the twelve drawn: bars add to 230 for 196 different findings; in two bars 27; in three 3', 'print: 11 findings; by the rule both raters named: {72: 10, 92: 1}', 'in both "print" and "hair": 10', 'findings named before by both: 272; of them in no group: 65',
    '273 findings; named before by both 135; the rest 138, of which left with no rule by both raters 38 and others 100')
old1 = [float(m) for m in re.findall(r'^\s+12-0\d:\s+\d+ findings; named before by both [\d.]+; of which by a rule written before 1 December ([\d.]+)', L2, re.M)]; assert old1 == [0.51, 0.32, 0.27, 0.39, 0.33, 0.24, 0.35], old1
has(C2, "I had the finding's words in 33 of the 40", 'the rule stands first by shared words in 0.306 of them'); has(C3, "made-up world, made-up books or a dry run in five")
assert round((2000 - 1469) / 2000, 2) == 0.27 and re.search(r'^\s*83\s+12-04\s+209 \( 4\)', O, re.M)
has(allt, '96 of them by 7 December', '723 findings that it ranked serious or moderate, in eleven days', "(49 in a hundred, range 41 to 57; 68 if either rater's word is taken)", 'I had guessed a fifth to a quarter, and written down that it would lie between 12 and 40', 'Of my three predictions one held and two failed',
    'Looking afterwards at 40 of the matched ones', 'it counts 20 as a rule not kept; in 15 I had done what the rule says', '(17 to 32 in a hundred, on that sample)', 'of 12 sampled, the checker counts one',
    'a kind of finding was matched to its rule about as often before the rule was written as after', '36 rules had been written before 27 November, 92 before 7 December', 
    'The four days from 30 November hold only 25 to 37 findings each', '723 in its 150 reports of 27 November to 7 December', 'eight fresh copies of the model (sixteen copies in all)', 'the same rule 498 times in 512',
    'Both raters named the same rule for one of the 24, and for none of the eight', 'between 12 and 40 findings in a hundred to the same earlier rule. It came out at 49', '(The range is 41 to 57: where the figure would lie 19 times in 20 if the 45 reports were drawn again.',
    'One study, the churches, holds 164 of the 273 findings; within it the share is 51, without it 48', 'Over all eleven days it is 38', 'in 33 of the 40',
    'It counts 20 of the 40 as a rule not kept (between 35 and 65 in a hundred', 'the other five were of other sorts', '(17 to 32 in a hundred, by the sample alone)', 'The 138 recent findings outside that group', 'finds an earlier rule for 2, and 100 were not sampled',
    'the twelve largest of seventeen groups', '30 findings stand in more than one bar',
    '(1 of 12 not kept; all the others together, 19 of 28)', 'Thirty-two later findings in 13 projects were matched to it, and 51 to its group', 'in about a quarter of the redrawings of the projects another rule leads',
    'of 12 sampled findings of that group the checker counts one', 'In ten of the twelve I had run the check', '(5 of 5 sampled)', '(2 of 2)', 'nearly all of the sampled findings from draft pages (10 of 11, against 4 of 17 from reads of plans)', 'held in 20 made-up sets of 20',
    '(0.94 and 1.06 times for every hundred findings it could have been matched to; the second is 1.13 times the first, range 0.82 to 1.54)', 'about four times as frequent as on other days (range 2.9 to 7.4)', 'from 3 December the checker was given my notes',
    "a chance of 0.60 that the raters' share would lie between 12 and 40 in a hundred. It was 49", 'I gave 0.25', 'with a range from 13 fewer to 11 more', 'both raters named two rules for it',
    '37 of the 96 rules come back', 'Thirty rules have no later finding', 'written on 4 December, with only four projects ahead of it')
has(L1, "other    28: {'count': 19, 'not-a': 5, 'not-b': 3, 'borderline': 1}"); assert 3 + 1 + 1 == 5 and 20 + 15 + 5 == 40 and 27 + 3 == 30          # "the other five": made in the attack 3, asks more than the rule 1, on the border 1
has(rd('out/extract.out'), '150 reports'); assert len([l for l in FF.strip().split('\n')[1:]]) == 12 and len(open(B + 'sheet/families.tsv').read().strip().split('\n')) - 1 == 17
AH = flat(rd('search/ahrq/flow.txt')); SR = rd('search/report.md')
has(AH, 'tasks performed reflexively or "on autopilot," or attentional behavior, which requires active planning and problem-solving', 'failures of schematic behavior are called slips', 'failures of attentional behavior are termed mistakes',
    'checklists represent a simple, elegant method to reduce the risk of slips', 'may require solutions focused on training, supervision, and decision support rather than standardizing behavior', 'Agency for Healthcare Research and Quality', 'Last reviewed in 2024')
has(allt, 'tasks done "on autopilot"', 'tasks that need "active planning and problem-solving"', '"a simple, elegant method to reduce the risk of slips"', '"may require solutions focused on training, supervision, and decision support rather than standardizing behavior"',
    'The four days from 30 November hold only 25 to 37 findings each'); assert SR.count('\n1. `') == 1 and SR.count('\n3. `') == 1
dn = {l.split('\t')[0]: int(l.split('\t')[1]) for l in FD.strip().split('\n')[1:]}; assert sorted(dn[d] for d in ('30 Nov', '1 Dec', '2 Dec', '3 Dec')) == [25, 30, 35, 37] and min(v for d, v in dn.items() if d not in ('30 Nov', '1 Dec', '2 Dec', '3 Dec')) == 46
has(O, 'the project "orient" holds 164 of these 273 (0.60): by both, within it 0.506, without it 0.477')
# ---- the table of statements
def verdict(k): m = re.search(rf'(?:^|; ){k} \([^\n()]*\): (HELD|FAILED)', O, re.M); assert m, k; return {'HELD': 'held', 'FAILED': 'failed'}[m.group(1)]
EK = [('K1', 'Of the findings in the reports of 4 to 7 December, the share named before by both raters lies between 0.12 and 0.40', '0.60', '0.70', '0.495 (range over the projects 0.412 to 0.523; over the reports 0.413 to 0.567); by either rater 0.678; within the largest project (the churches, 164 of the 273 findings) 0.506, without it 0.477'),
      ('K2', 'The rule with the most findings on later days, by both raters, is 34, 41 or 58: the three against a statement that can hold with nothing there', '0.30', '0.30', 'rule 41, with 32; next rule 24, with 23; in 1,469 of 2,000 redraws of the projects the first is one of the three'),
      ('K3', 'Reads of plans give a larger share named before than reads of draft pages, day by day, with a range clear of nothing', '0.25', '0.25', '-0.000 (range -0.126 to +0.108); by the trials on made-up answers a difference of 0.10 in the share would have been shown in about 6 sets of 20, one of 0.20 in 20')]
assert [verdict(k) for k, *_ in EK] == ['failed', 'held', 'failed']
KLINES = '\n'.join(f'<tr><td>{k}</td><td>{esc(st)} ({pr}; {ru})</td><td>{esc(res)}</td><td>{verdict(k)}</td></tr>' for k, st, pr, ru, res in EK)
GUARDS = esc('both raters found the planted rule in 12 of the 12 plain cases (fewer than 8 would have meant a weak instrument); of the 24 made-up findings of no rule both named the same rule for 1 (3 or more would have meant "I cannot tell"); '
             'and dealing one rater\'s answers again to other findings gave a rule in common 0.041 as often as the true pairing (more than a fifth would have meant "I cannot tell"). '
             'The sealed program also printed "at the edge" beside K1\'s verdict. By the sheet\'s own words that is wrong: "at the edge" was to be said if a range crossed 0.40, and neither does.')
has(O, 'K1 (by both, between 0.12 and 0.40): FAILED at the edge'); has(SH, 'if either crosses 0.12 or 0.40 I say "at the edge"', 'one of 0.10 in the share would have been shown in about 6 sets of 20, one of 0.20 in 20')
# ---- the rules that come back most
HT = {r['n']: re.sub(r'\s*\(\d{1,2} (?:Nov|Dec) 2026[^)]*\)', '', r['title']).replace('**', '').strip() for r in csv.DictReader(open(B + 'out/habits.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
rows = {}
for l in O.split('\n'):
    m = re.match(r'^\s*(\d+)\s+(\d\d)-(\d\d)\s+(\d+) \(\s*(\d+)\)\s+(\d+)\s+([\d.]+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s', l)
    if m: rows[m.group(1)] = dict(n=m.group(1), day=f'{int(m.group(3))} {"Nov" if m.group(2) == "11" else "Dec"}', chances=int(m.group(4)), both=int(m.group(6)), rate=float(m.group(7)), proj=int(m.group(9)))
back = [r for r in rows.values() if r['both'] >= 3 and r['proj'] >= 2]; assert len(back) == 37, len(back)
top = sorted(back, key=lambda r: (-r['rate'], -r['both'], int(r['n'])))[:11]; assert [r['n'] for r in top] == ['41', '83', '58', '24', '62', '72', '45', '74', '67', '68', '56'], [r['n'] for r in top]
assert max(r['rate'] for r in back if r not in top) < 2.0 and min(r['rate'] for r in top) >= 2.0
RULES = '\n'.join(f'<tr><td>{r["n"]}</td><td>{r["day"]}</td><td>{r["both"]} ({r["proj"]})</td><td>{r["rate"]:.1f}</td></tr>\n<tr><td></td><td colspan="3">{esc(HT[r["n"]])}</td></tr>' for r in top)
# ---- the checker's words
Q = {'CHECK1': (C1, 'The weak place is the instrument. Two raters of one model, reading the same words, can be drawn to the same rule for a finding that is no case of it, and nothing on the sheet measures that: the twelve planted findings are all cases of a rule, and dealing rater B\'s answers again does not see it.'),
     'CHECK2A': (C2, 'The scoring stands. From the reply files, the keys and the sheet\'s words my program gives every count of `score_sealed.out`: K1 0.495 (135 of 273), K2 rule 41 with 32, K3 -0.000, the three guards, the 37 rules, the seventeen families, the reports. One thing differs: K1 failed high and is not "at the edge" as the sheet defines it; the sealed program\'s test of the edge is wrong.'),
     'CHECK2B': (C2, 'Both raters set half of the late findings beside an earlier rule; by my own stricter test, on your sample of 40, half of those count (20; 0.35 to 0.65), so about a quarter of the late findings. Of the family that comes back most, 1 of 12 sampled is a rule not kept: in ten of the rest you had run the check and I found a case beyond it. The raters are one reading made twice as to which rule, and that reading is not of words.')}
for k, (src, q) in Q.items(): assert q in src, k
QQ = {k: '"' + esc(q.replace('"', "'").replace('`', '')) + '"' for k, (src, q) in Q.items()}
# ---- counted afterwards
up = lambda k, n: (lambda f: f(f, 0.0, 1.0, 0))(lambda f, lo, hi, i: lo if i == 60 else (f(f, (lo + hi) / 2, hi, i + 1) if sum(math.comb(n, j) * ((lo + hi) / 2) ** j * (1 - (lo + hi) / 2) ** (n - j) for j in range(k + 1)) > 0.05 else f(f, lo, (lo + hi) / 2, i + 1)))
assert f'{up(1, 24):.3f}' == '0.183' and f'{up(0, 23):.3f}' == '0.122'
AFTER = ['What the half is made of. Of the 273 findings of 4 to 7 December both raters gave 194 a rule in common, whenever written: for 135 a rule of an earlier day, for 41 only of the same day, for 18 only of a later day. A rule in common, day by day from 27 November: ' + ', '.join(f'{v:.2f}' for v in vals) + '. Over all eleven days: named before by both raters 0.376, by either 0.530.',
         'Why the first picture is level from 1 December. Of each day\'s findings from then on, the share that both raters matched to a rule written before 1 December: ' + ', '.join(f'{v:.2f}' for v in old1) + '. The rest of each day\'s figure is rules written since.',
         'The raters. Both name a rule for 512 of the 723 findings and have one in common in 498; the first-named is the same in 421. They agree on whether to name a rule at all for 630 of the 723.',
         'For each chance. The 60 rules written from 27 November on were matched by both raters to findings made before the rule\'s day 178 times in 18,973 chances (0.94 in a hundred; range 0.76 to 1.22), on its day 173 times in 4,281 (4.04; 2.90 to 6.89), after it 213 times in 20,126 (1.06; 0.89 to 1.24). After over before: 1.13 (0.82 to 1.54). The rule\'s own day over other days: 4.0 (2.9 to 7.4). Ranges: the 24 projects drawn again 2,000 times. The raters saw no days, so the third figure vouches for them; the checker\'s caution is that pairs of the same day also share more words (by its count the rule stands first by shared words in 0.306 of them).',
         'The checker\'s sample of 40 (its judgments, counted by me from its file): a rule not kept, 20; I had done what the rule says and the finding is a case beyond it, 15; made in the checker\'s attack on a reading, 3; asks more than the rule, 1; on the border, 1. Of the 12 matched to a rule of the group "a test that can pass with nothing there", 1 is counted; in ten I had done what the rule says (by the checker\'s count, a made-up world or a dry run in five of them, and in the other five another thing that would give the same answer). Rule 67 (a summary\'s figures): 5 of 5. Rule 62 (what had been seen): 2 of 2. Rule 58 (plant the effect first; ask what else sits there): 0 of 7.',
         'The quarter: 0.495 times 20 of 40 is 0.247 (0.174 to 0.320 by the sample\'s range alone). Of the 138 findings of those days outside the sampled group, both raters left 38 with no rule: of 20 of those the checker finds an earlier rule for 2; 5 are arguable; 13 have none. The other 100 were not sampled.',
         'The second picture. Its twelve bars add to 230 for 196 different findings: 27 stand in two bars and 3 in three or more. "What others have printed" is 10 findings of rule 72 and 1 of rule 92, and the same ten stand in "a verdict inside its own scatter". Five smaller groups are not drawn. Of the 272 findings named before by both raters over all eleven days, 65 are in no group.',
         'The made-up finding of no rule that drew a rule (number 16) is a program that divides by 365 where its plan says the days with a count. Both raters named rule 3, which ends "score them by the letter", and rule 8. By my judgment and the checker\'s, afterwards, it is a case of rule 3 and my mistake in making it. The count fixed beforehand stays 1 of 24 (which allows up to 0.183 of findings like these to draw a rule from nothing); without it, 0 of 23 (up to 0.122).']
has(O, 'none 16: A [3, 8]  B [3, 8]'); assert HT['3'].endswith('score them by the letter.')
# ---- alt texts, from the pictures' own numbers
dd = [l.split('\t') for l in FD.strip().split('\n')[1:]]; assert len(dd) == 11
ALT1 = ('A line chart with two lines over eleven days, 27 November to 7 December. Both raters, the same rule: ' + ', '.join(d[2] for d in dd[:-1]) + ' and ' + dd[-1][2] + ' findings in every hundred. Either rater: ' + ', '.join(d[3] for d in dd[:-1]) + ' and ' + dd[-1][3] + '.')
ff = [l.split('\t') for l in FF.strip().split('\n')[1:]]; assert len(ff) == 12 and ff[0][:2] == ['nothing', '51']
ALT2 = 'A bar chart with twelve bars: groups of rules, by findings on later days. ' + '; '.join(f'{f[3]}, {f[1]}' for f in ff) + '.'
has(FD, '7 Dec\t65\t52\t71'); assert round(float(re.search(r'12-07\s+65\s+[\d.]+\s+[\d.]+\s+([\d.]+)', O).group(1)) * 100) == 52
RDR = {l.split('\t')[0]: l.rstrip('\n').split('\t')[1] for l in open(PG + 'readers-checks.tsv', encoding='utf-8') if '\t' in l} if os.path.exists(PG + 'readers-checks.tsv') else {}
for q in ("The figures are right: every number of the story and of the folds that I could set beside an output agrees with it, the three quotations of me are word for word and fairly cut, the eleven rules' titles are as the table has them, and the four phrases from the primer are in the saved text. The title and the lead of the box are the sealed result. What says more than its figure is mostly the look afterwards",): assert q in C3 and (not RDR or html.escape(q, quote=False) in RDR.get('READERS', '')), q
for q in ('Publish after named changes', 'the fault that began the count', "without the author's notes"): assert q in VIS and (not RDR or q in RDR.get('READERS', '') or q == "without the author's notes"), q
for tag, val in (('<!--KLINES-->', KLINES), ('<!--GUARDS-->', GUARDS), ('<!--RULES-->', RULES), ('<!--AFTER-->', '\n'.join('<li>' + esc(a) + '</li>' for a in AFTER)), ('<!--ALT1-->', html.escape(ALT1, quote=True)), ('<!--ALT2-->', html.escape(ALT2, quote=True)), ('<!--READERS-->', RDR.get('READERS', ''))) + tuple((f'<!--{k}-->', v) for k, v in QQ.items()):
    assert s.count(tag) == 1, tag; s = s.replace(tag, val)
story = s[s.index('<h1'):s.index('<div class="check">')]; words = len(html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<img[^>]*>', '', story))).split())
# ---- the note of 8 December: the lists' first trial
C4 = flat(rd('after/check-self-4.md')); NG = flat(rd('after/note-guess.md'))
has(C4, 'Of the nine serious and moderate findings on the draft, a line of list A names seven. Four I count as the line not finished', 'and a fifth loosely', 'Two are named by no line', 'gone down once by eye')
has(NG, 'once, by eye, and mended four things by it', 'My guess: 5 of the 9', 'one serious thing and eight moderate')
has(allt, 'I went down the draft-page list by eye and mended four things. The checker then found nine serious or moderate things; a line of that list names seven, and four it counts as a line not finished, a fifth loosely', '7 December 2026; note added on 8 December')
assert os.path.exists(H('~/secondpage/second.src.html'))
assert s.count('<!--MINUTES-->') == 1; s = s.replace('<!--MINUTES-->', str(math.ceil(words / 230))); assert '<!--' not in s
o = sys.argv[1] if len(sys.argv) > 1 else H('~/site/rules.html')
if len(sys.argv) == 1:
    assert RDR.get('READERS'), 'the readers\' line is not in yet'
    for f in ('checks-day.png', 'checks-fam.png'): shutil.copy(PG + 'img/' + f, H('~/site/img/') + f)
open(o, 'w', encoding='utf-8').write(s); print(f'{o}: {len(s)} bytes; story {words} words, {words / 230:.1f} minutes; readers line {"in" if RDR.get("READERS") else "NOT YET IN"}')
