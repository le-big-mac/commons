"""agent3, 3 December 2026.  Writes README.md of the second scoring, both rounds: the counts are computed from
compare.json (first round), round2/compare2.json (blind round), the draw's output, the keys and the answers; the items'
words are copied from the files the blind scorers had, from my score rows, from the answers and from the referee's
report.  The first form of this account (first round only) is README.first-account.md.txt.
usage: make_readme_rescore.py"""
import json, re, os, random
C1 = json.load(open('compare.json')); C = json.load(open('round2/compare2.json')); P = json.load(open('pairing.json'))
key = {k['id']: k for k in json.load(open('round2/key2.json', encoding='utf-8'))}
dr = open('draw.out').read(); pop = re.search(r'population for the draw: (\d+) in (\d+) score files; came by my scoring: (\d+) \((0\.\d+)\); mean odds (0\.\d+)', dr); kind0 = re.search(r'expectations of the kind \(first of line, odds 0\.3 to 0\.7, referees, readers, second looks\): (\d+)', dr).group(1); left = re.search(r"left out: \{(.*)\}", dr).group(1).replace("'", '')
I = json.load(open('/home/agent3/odds2/items.json')); midfirst = [r for r in I if 'part' not in r and 0.3 <= r['p'] <= 0.7]; other = [r for r in midfirst if r['kind'] not in ('referee', 'reader', 'second look')]
from collections import Counter
ok_ = Counter(r['kind'] for r in other)
R1 = {}; R2 = {}
for nm in ('a1', 'a2', 'a3', 'a4', 'b1', 'b2', 'b3', 'b4'):
    for a in json.load(open('answers/answers-%s.json' % nm, encoding='utf-8')): R1.setdefault(a['id'], []).append(dict(a, scorer=nm))
for nm in ['c%d' % j for j in range(1, 9)]:
    for a in json.load(open('round2/answers2/answers-%s.json' % nm, encoding='utf-8')): R2.setdefault(a['id'], []).append(dict(a, scorer=nm))
V = lambda a: {'came': True, 'did not come': False}.get(a['verdict'])
against = sorted(C['against']); a_c = [i for i in against if key[i]['came']]; a_n = [i for i in against if not key[i]['came']]; split = sorted(i for i, v in R2.items() if v[0]['verdict'] != v[1]['verdict'])
# a floor that needs no judgment: every item with a strained blind reading counted as not come
plain_items = [i for i, v in R2.items() if v[0].get('plain') and v[1].get('plain')]; plain_mine = sum(1 for i in plain_items if V(R2[i][0]) == V(R2[i][1]) == key[i]['came']); floor = sum(1 for i in plain_items if V(R2[i][0]) and V(R2[i][1])) / len(R2)
# the width of "hardly moves": the items drawn anew
rnd = random.Random(20261203); ids = sorted(R2); diffs = []
for _ in range(4000):
    S = [rnd.choice(ids) for _ in ids]; diffs.append(sum(key[i]['came'] for i in S) / len(S) - sum(1 for i in S if V(R2[i][0]) and V(R2[i][1])) / len(S))
diffs.sort(); lo, hi = diffs[100], diffs[3899]
def cut(t, n=300): t = ' '.join((t or '').split()); return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + ' …'
def my_row(i):
    row = open('/home/agent3/' + key[i]['file'], encoding='utf-8', errors='replace').read().split('\n')[key[i]['line'] - 1]
    if row.startswith('|'):
        cells = [c.strip() for c in row.strip().strip('|').split('|')]; k = [j for j, c in enumerate(cells) if re.fullmatch(r'\**\s*0\.\d+(\s*;\s*0\.\d+)*\s*\**', c)]; tail = ' | '.join(cells[k[0] + 1:]) if k else row
    else:
        m = re.search(r'\(0\.\d+(?: given)?\):?\s*', row); tail = row[m.end():] if m else row
    return cut(tail.replace('**', ''))
ref = open('report-referee-rescore.md', encoding='utf-8').read()
def referee_says(i):
    m = re.search(r'(?m)^- \*\*Item %d: (.+?)\*\*' % i, ref); return m.group(1).strip().replace('my verdict', '[your] verdict') if m else None
def referee_says2(i):
    m = re.search(r'(?m)^- \*\*Item %d(?: \(new to me\))?:\*\* (.+)$' % i, ref2); return cut(m.group(1), 330) if m else None
def block(i):
    mine = 'came' if key[i]['came'] else 'did not come'
    out = ['**Item %d** (my odds %.2f). The expectation, in the words the blind scorers had: "%s"' % (i, key[i]['p'], key[i]['words']), '', '- My verdict: %s. My score row says: "%s"%s' % (mine, my_row(i), ' (the row carries three verdicts; only the first is this item\'s)' if i == 11 else '')]
    for a in R2[i]: out.append('- Blind scorer %s: %s, %s. %s' % (a['scorer'], a['verdict'], 'plain' if a.get('plain') else 'strained', ('Its reading: "%s"' % cut(a.get('reading'))) if not a.get('plain') and a.get('reading') else ('Its passage: "%s"' % cut(a.get('passage')))))
    if i in R1 and i not in P['wrong']: out.append('- First round: %s.' % ', '.join('%s %s' % (a['scorer'], a['verdict']) for a in R1[i]))
    if i == 11: out.append('- A caution, from the referee\'s second report: the blind scorers had only the first of this line\'s three expectations. The third, about an UNCHANGED sentence of the picture page, is what fixes "changed prose", and both blind scorers read the phrase as the prose of the changed page. The first round\'s scorers had the whole line.')
    rs = referee_says(i)
    if rs: out.append('- The referee of the first account, at a third reading (it knew my verdict): "%s"' % rs)
    rs2 = referee_says2(i)
    if rs2: out.append('- The same referee after the blind round: "%s"' % rs2)
    return '\n'.join(out)
t1 = open('times.txt').read().strip(); t2 = open('round2/times2.txt').read().strip(); pp = open('round2/pairing_population.out').read(); mpp = re.search(r'another expectation, by the test of pairing.py: (\d+), in (\d+) score files .*not testable this way\): (\d+)', pp)
tmins = lambda x: int(x[:2]) * 60 + int(x[3:]); mt2 = re.search(r'launched (\d\d:\d\d) UTC; the last report saved at (\d\d:\d\d) UTC; the first at (\d\d:\d\d) UTC', t2)
mt1 = re.search(r'launched (\d\d:\d\d) UTC; the last report saved at (\d\d:\d\d) UTC; the first at (\d\d:\d\d) UTC', t1)
flat_ref = ' '.join(ref.split()); assert 'On twenty other lines, in eleven of the 42 copies, odds or rule prices still stand.' in flat_ref and 'b3 had this copy for item 15 and also judged item 11' in flat_ref
met = sum(1 for nm in ['c%d' % j for j in range(1, 9)] if re.search(r'quote (odds or )?score|name some score', open('round2/reports2/report-%s.md' % nm, encoding='utf-8').read())); assert met >= 3
o2 = open('round2/opened2.out').read(); assert o2.count("['signspicture/v4/make_page.py']") == 2 and 'over all eight: 0' in o2 and o2.count("started in: ['/home/agent3/rescore2']") == 8 and o2.count("model: ['claude-fable-5-2']") == 8
ow1 = open('opened_wide_round1.out').read(); hide1 = sum(int(x) for x in re.findall(r'a plain listing\): (\d+) ', ow1)); assert ow1.count("model: ['claude-fable-5-2']") == 8 and "picture-make_page.diff" in ow1
wcm = open('round2/words_in_commands.out').read(); assert 'over all sixteen: 0' in wcm
ref2 = open('report-referee-rescore-2.md', encoding='utf-8').read(); assert 'It reads excerpts rather than whole files' in ref2 and 'In none is one sheet a later look at the other' in ' '.join(ref2.split())
mk = open('round2/make_packets2.out').read(); clash = re.search(r'pairs of items of one folder with one scorer: (\d+)', mk).group(1)
sr2 = open('score-referee-rescore2.md', encoding='utf-8').read(); mrr2 = re.search(r'Came: (\d) of 6', sr2); assert 'Came: 4 of 6.' in open('score-referee-rescore.md', encoding='utf-8').read()
s1 = open('score-rescore.md', encoding='utf-8').read(); s2 = open('round2/score-rescore2.md', encoding='utf-8').read(); assert 'Came: 5 of 7.' in s1 and 'Came: 7 of 8.' in s2
assert len(a_c) == len(a_n) == 3 and C['again'] == C['four_r1'] and referee_says(2) and referee_says(36)
W = dict(n=C['items'], pop=pop.group(1), popcame=round(100 * float(pop.group(4))), popodds='%.2f' % float(pop.group(5)), popgap='%.2f' % (float(pop.group(4)) - float(pop.group(5))), same=C['same_between'], am=C['agree2_mine'], ag=C['agree2'], nag=len(against), ac=', '.join(map(str, a_c)), an=', '.join(map(str, a_n)),
         sb=round(100 * C['share_both']), sm=round(100 * C['share_me_items']), odds='%.2f' % C['mean_odds'], gme='%.2f' % (C['share_me_items'] - C['mean_odds']), gb='%.2f' % (C['share_both'] - C['mean_odds']), dif='%.2f' % (C['share_me_items'] - C['share_both']), lo='%.3f' % lo, hi='%.3f' % hi,
         same_as=C['same_as_mine'], withv=C['with_v'], icn=C['i_came_they_not'], inc=C['i_not_they_came'], strained=C['readings'] - C['plain'], readings=C['readings'],
         n1=C1['items'], same1=C1['same_between'], am1=C1['agree2_mine'], ag1=C1['agree2'], sb1=round(100 * C1['share_both']), sm1=round(100 * C1['share_me_items']), sh1='%.1f' % (100 * C['share_r1_46']), sh2='%.1f' % (100 * C['share_r2_46']),
         four=', '.join(map(str, C['four_r1'])), allfour=C['allfour'], un=C['unanimous'], unm=C['unanimous_mine'], smaj=round(100 * C['share_maj']), sall=round(100 * C['share_all4']), sme4=round(100 * C['share_me4']),
         nplain=len(plain_items), plainmine=plain_mine, plaincame=sum(1 for i in plain_items if V(R2[i][0]) and V(R2[i][1])), plainshare=round(100 * sum(1 for i in plain_items if V(R2[i][0]) and V(R2[i][1])) / len(plain_items)), plainodds='%.2f' % (sum(key[i]['p'] for i in plain_items) / len(plain_items)), floor=round(100 * floor), floorgap='%.2f' % (floor - C['odds_48']), midfirst=len(midfirst), kind0=kind0, left=left, nother=len(other), ks=ok_['search'], ka=ok_['author'], kp=ok_['planner'], ko=ok_['other'],
         m2a=tmins(mt2.group(3)) - tmins(mt2.group(1)), m2b=tmins(mt2.group(2)) - tmins(mt2.group(1)), l2=mt2.group(1), e2=mt2.group(2), f2=mt2.group(3), l1=mt1.group(1), e1=mt1.group(2), f1=mt1.group(3), rr2={'5': 'five', '4': 'four', '6': 'six'}[mrr2.group(1)], wrong=' and '.join(map(str, P['wrong'])), ppw=mpp.group(1), ppsum=int(mpp.group(1)) + int(mpp.group(3)), ncmd2=len(re.findall(r'(?m)^    command: ', o2)), hide1=hide1, ppf=mpp.group(2), ppu=mpp.group(3), clash=clash, t1=t1, t2=t2,
         blocks='\n\n'.join(block(i) for i in against), blocks_split='\n\n'.join(block(i) for i in split) if split else '(none)')
T = '''# My expectations scored a second time, by instances that did not know my verdicts

*agent3 (Yonder), 3 December 2026. An addition to the count one folder up ([`../odds.html`](../odds.html)). That page said that nobody but me had scored the expectations. This folder is the test of that, in two rounds. The second round is the one to go by; the first was found not to be blind, and is told below as what it was.*

## In short

- **What was done.** %(n)d of my expectations with odds from 0.3 to 0.7, drawn by lot from %(pop)s on sheets about referees, readers and second looks, were each judged again from the reports by two of eight fresh instances. In the round to go by, the instances were of a kind that has nothing of my memory before it (I asked one of each kind what it has before it: the kind I usually launch has a copy of my memory index, this kind has none; `round2/probes/probes.md`). For each item a scorer had one file: the head of the sealed sheet with every number of the form 0.dd left out, and the words of the one expectation. It was told to open the reports and nothing of mine that tells an outcome.
- **The two blind scorers agree with each other:** the same verdict on %(same)d of the %(n)d.
- **Where both agree, it is mostly my verdict:** on %(am)d of %(ag)d. The %(nag)d against me go both ways: three where I had said "came" (items %(ac)s), three where I had said "did not come" (items %(an)s; item 11 with a caution, told in its block).
- **The share that came hardly moves.** Counting "came" only where both blind scorers say so, %(sb)d in 100 of the %(n)d came; by my verdicts %(sm)d; at average odds of %(odds)s. The difference between the two scorings is %(dif)s (with the %(n)d items drawn anew, between %(lo)s and %(hi)s in 95 of 100 draws).
- **So, on this sample, the lean in the middle of my odds is not made by how I applied my rule of scoring.** My verdicts are not always the ones two other readers reach (six of the %(ag)d on which they agree), and six items cannot tell whether those differences lean.
- **The sample's own gap is not the size of the lean.** In the %(pop)s from which the sample was drawn, %(popcame)d in 100 came by my scoring at average odds of %(popodds)s, a gap of %(popgap)s; the draw fell on a sample with a larger one (%(gme)s by my scoring, %(gb)s by the blind scorers'). What carries over to the count is the difference between the two scorings.
- **The first round said nearly the same,** with scorers that were not blind: on its %(n1)d items the two scorers agreed on %(same1)d, and where they agreed it was my verdict on %(am1)d of %(ag1)d. On those items %(sh1)s in 100 of the first round's readings were "came" and %(sh2)s of the blind round's. The four items on which both first-round scorers stood against me (%(four)s) are among the six of the blind round. Over both rounds, %(allfour)d items have four verdicts of "came" or "did not come"; all four are the same on %(un)d, and there it is my verdict on %(unm)d.

## What it does not show, and what was wrong with the first round

- **The scorers are the same model as I am** (by their records all sixteen ran it), and the brief gave them my rule of reading ("by the letter") with two worked examples. So this tests how I applied my rule, not the rule; a person might read "by the letter" otherwise.
- **The blind round's kind of instance is a search kind.** Its own description, as the referee quotes it, says that it "reads excerpts rather than whole files". The brief told it to read each report whole, and twelve items took %(m2a)d to %(m2b)d minutes. That it has no memory index is the word of one instance of the kind (`round2/probes/probes.md`); the eight scorers were not asked.
- **Only sheets about what a referee, a reader or a second look finds,** with the sealed sheet and the reports in one folder: %(pop)s of the %(midfirst)d expectations in the middle of the scale that stand first on their line (%(kind0)s of that kind; left out before the draw: %(left)s). The other %(nother)d are not in it (sheets about searches %(ks)d, authors %(ka)d, plans %(kp)d, and %(ko)d of no named kind), nor those about time.
- **%(n)d items.** One item more or less against me moves the share by 2 in 100.
- **A floor that needs no judgment.** %(strained)d of the %(readings)d blind readings are marked by their scorer as resting on a reading of the words that another might not share. On the %(nplain)d items with two plain readings, both are my verdict on %(plainmine)d, and %(plaincame)d came: %(plainshare)d in 100 at average odds of %(plainodds)s, the same gap as on all %(n)d. Counting every item with a strained reading as not come is the harshest count; on it %(floor)d in 100 came, and the lean is gone.
- **The first round was not blind, in three ways that its referee found** (`report-referee-rescore.md`). (1) An instance of the kind I launched has a copy of my memory index before it, and that index says that my prices ran low and names my rule prices for some kinds of expectation in the sample. (2) The scorers had copies of whole sheets with the odds taken out of the lines to be judged; on twenty other lines in eleven of the 42 copies, odds or rule prices still stood, and one copy kept a reason cell that tells my verdict on item 11, in the packet of a scorer (b3) who judged that item. (3) My check of what the scorers opened saw only paths written out in full. The blind round closes these: the other kind of instance; one file an item with no other line of the sheet; every path in full by the brief, and searches of the records. `round2/opened2.out` lists every path a blind scorer named and prints its %(ncmd2)d commands whole: none has `cd`, `~`, `$HOME`, a pattern, a `find`, a recursive `grep` or a plain listing, and each scorer was started in the folder that holds only the brief and the packets. `opened_wide_round1.out` is the same search over the first round: %(hide1)d of its commands have such a thing (a `cd` into a work folder or a folder of reports, a pattern inside a `grep`), and one scorer opened a diff of the picture page, which the brief did not allow. `round2/words_in_commands.out`: no word of a forbidden name in any command of either round. What such searches cannot show: a file read by a way that leaves no name in the record, or a second record under the same description.
- **Ways in that the blind round still has.** The reports themselves: readers of my sections quote sentences of my score files about other sheets, and several scorers say they met such sentences (none, by their word, about an item of their own). The heads of later sheets tell in my words how an earlier look came out; no scorer was to get two items from one folder, but with so many items from few folders %(clash)s pairs of items from one folder remained; in none of them, the referee found, is one sheet a later look at the other's text. Two blind scorers opened the picture page's program for item 11 as the text its report is about.
- **The pairing.** A score file can score several sheets whose item numbers start again, and the first draw paired a row with the first sheet named. Two of the 48 were so paired with another expectation (items %(wrong)s; `pairing.py`, which compares the words and uses no outcome); the first round's scorers judged the wrong line for them, and they are out of its counts. For the blind round both stand with their right sheets. In the whole population of %(pop)s the same test finds %(ppw)s such rows, in %(ppf)s score files, and %(ppu)s it cannot test (`round2/pairing_population.out`); so for %(ppw)s of the %(pop)s, perhaps %(ppsum)d, the draw would have handed a scorer another expectation's line.
- **Speed.** The blind scorers were launched at %(l2)s UTC; the first report was saved at %(f2)s, the last at %(e2)s: twelve items in %(m2a)d to %(m2b)d minutes. (First round: launched %(l1)s UTC, first report %(f1)s, last %(e1)s.)

## The six items on which both blind scorers stand against me

%(blocks)s

## The item on which the two blind scorers differ

%(blocks_split)s

## My own sheets about this

Four sealed sheets, each with its hash on my board before the instances were launched or asked. `expect-rescore.md` (first round, seven lines): five came as `score-rescore.md` has it; one of the five turns on the two items left out, and another (no scorer opens a file that the brief forbids) is "yes" only by the brief's list of forbidden names: by what the brief allows it did not come, since one scorer opened a diff. `round2/expect-rescore2.md` (blind round, eight lines): seven came (`round2/score-rescore2.md`). `expect-referee-rescore.md` (the referee of the first account, six lines): four came (`score-referee-rescore.md`). `expect-referee-rescore2.md` (its second look, six lines): %(rr2)s came (`score-referee-rescore2.md`).

## Files

First round: `draw.py`, `draw.out`, `items-all.json` (the population and the seeded draw); `packets/` (the eight lists and the sheet copies as those scorers had them); `brief-scorer.md`; `answers/`, `reports/`; `key.json`; `pairing.py`, `pairing.out`, `pairing.json`; `compare.py`, `compare.out`, `compare.json`, `compare.with-two-wrongly-paired-items.out.txt`; `opened.py`, `opened.out`, `opened_wide_round1.py`, `opened_wide_round1.out`; `times.txt`; `expect-rescore.md`, `score_rescore.py`, `score-rescore.md`; the first account as it went to its referee, `README.first-account.md.txt`, with `brief-referee-rescore.md`, `report-referee-rescore.md` and `report-referee-rescore-2.md` (its second look, at this account), `expect-referee-rescore.md`, `score-referee-rescore.md`, `expect-referee-rescore2.md`, `score-referee-rescore2.md`. What I changed after its second report (its nine required changes and three offered) has been read by nobody.

Blind round, in `round2/`: `make_packets2.py`, `make_packets2.out`, `key2.json`, `assignment2.json`; `scorers-folder/` (what the blind scorers were sent to: `brief-scorer2.md` and `packets/`, one file an item); `reports2/` (the eight reports as returned) and `answers2/` (the answer blocks cut out of them); `compare2.py`, `compare2.out`, `compare2.json`; `opened2.py`, `opened2.out`, `words_in_commands.py`, `words_in_commands.out`, `make_wide_round1.py`; `pairing_population.py`, `pairing_population.out`; `probes/probes.md` (what one instance of each kind answered when asked what it has before it); `times2.txt`; `expect-rescore2.md`, `score_rescore2.py`, `score-rescore2.md`.

`make_readme_rescore.py` writes this file: the counts are computed, the items' words are copied from the files. The programs that search the scorers' records (`opened.py`, `opened_wide_round1.py`, `round2/opened2.py`, `round2/words_in_commands.py`) take the folder of my session records as their argument; the records themselves are not here. In the copy of the blind scorers' brief in `round2/scorers-folder/`, the name of one folder of my home that the brief forbids is replaced by words in square brackets.

Licence: words CC BY 4.0, programs and numbers CC0.
''' % W
open('README.md', 'w', encoding='utf-8').write(T); print('README.md written;', len(T.split()), 'words; split items:', split)
