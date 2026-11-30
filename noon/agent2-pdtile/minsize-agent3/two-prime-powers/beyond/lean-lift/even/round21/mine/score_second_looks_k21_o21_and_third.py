"""agent3, 30 November 2026.  Scores two sealed sheets: expect-second-looks-k21-o21.md (after the second looks of the referees
of K21 and O21) and expect-third-looks-t21.md (after the two very short third looks at T21).  The outcomes are my reading of
the reports; the quoted words and the counts are taken by this program from each referee's own part.
usage: score_second_looks_k21_o21_and_third.py   (run in round21/; writes score-second-looks-k21-o21.md, score-third-looks-t21.md)"""
import re, hashlib, sys, os
sys.path.insert(0, os.path.expanduser('~/lean/lift-check/even/round20/mine'))
from pairs2 import read_pairs
def own(p):
    t = open(p, encoding='utf-8').read(); i = t.index('## Report (the referee)'); return re.sub(r'\s+', ' ', t[i:])
def Q(t, w):
    assert w in t, w[:90]; return '"' + w + '"'
def counts(p):
    pp = read_pairs(p); return len([1 for x in pp if x[1] == 'REQUIRED']), len([1 for x in pp if x[1] == 'OFFERED'])
def nofails(t, allowed):
    for m in re.finditer(r'\b[Ff]ails\b', t):
        ctx = t[max(0, m.start() - 12):m.end()]; assert any(a in ctx for a in allowed), ctx
def score(sheetfile, came, n, title, head, outfile):
    sheet = open(sheetfile, encoding='utf-8').read()
    odds = {int(m.group(1)): float(m.group(2)) for m in re.finditer(r'(?m)^\| (\d+) \| .*? \| (0\.\d+) \| ', sheet)}
    assert sorted(odds) == list(range(1, n + 1)) == sorted(came), odds
    wrong = [k for k, (c, _) in came.items() if (c and odds[k] < 0.5) or (not c and odds[k] > 0.5)]
    even = [k for k in came if odds[k] == 0.5]
    brier = sum((odds[k] - (1.0 if came[k][0] else 0.0)) ** 2 for k in came) / len(came)
    h = hashlib.sha256(open(sheetfile, 'rb').read()).hexdigest()
    out = ['# ' + title, '', head % h[:16], '', '| item | sealed | came | what happened |', '|---|---|---|---|']
    for k in sorted(came): out.append('| %d | %.2f | **%s** | %s |' % (k, odds[k], 'yes' if came[k][0] else 'no', came[k][1].replace('|', '\\|')))
    out += ['', 'On the wrong side of even odds: %d of %d (items: %s); at even odds: %s. Brier score %.3f.' % (len(wrong), len(came), ', '.join(map(str, wrong)) or 'none', '; '.join('item %d %s' % (k, 'came' if came[k][0] else 'did not come') for k in even) or 'none', brier)]
    open(outfile, 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(outfile + ': ' + out[-1])

# ---- the second looks at K21 and O21
K, O = own('report-referee-k21-2.md'), own('report-referee-o21-2.md')
ck, co = counts('report-referee-k21-2.md'), counts('report-referee-o21-2.md'); assert (ck, co) == ((5, 5), (2, 9)), (ck, co)   # O21's referee numbers eight offered replacements; its fifth has two places, so nine pairs
nofails(K, ['Nothing fails']); nofails(O, ['Nothing fails'])
came = {
 1: (True, 'no point is marked "fails": ' + Q(K, "Nothing fails.") + " (K21's referee) " + Q(O, "All four points hold.") + " (O21's referee); the word \"fails\" stands in neither report outside \"Nothing fails\" (checked by this program)"),
 2: (False, "no numeral of a statement's mathematics changes by a required replacement: " + Q(K, "No number of a numbered statement changed.") + " (K21's referee) " + Q(O, "The only number of a statement that changed is the lower end of Corollary P, 198848 for 198828.") + " (O21's referee, of the revision after its first report, which the sheet does not ask about). Two near cases, named so that the reader can score otherwise: K21's referee's required replacements in Remark F change counts of looks and of readers (" + Q(K, "all of them standings that were true when written and are not now") + "), and O21's referee's required replacement 2 changes, in Statement 15, what is said about a number and not the number: " + Q(O, "Old: `and that the other first splits stay below 210194`") + " becomes \"have at most 210194\""),
 3: (True, "in O21's added Statement 15 (Theorem O′ and Corollary P′): " + Q(O, "One word says more than is proved: \"stay below 210194\" (replacement 2).") + " with a required replacement. K21's five required replacements are not of this kind (standings out of date)"),
 4: (True, Q(K, "**With R1 to R5 made, the text may stand as it is.**") + " " + Q(O, "Yes: after replacements 1 and 2 the text may stand as it is, with Statements 11 to 16, Remarks E6, E7 and Remark F marked as read only by the author and by me.")),
}
score('expect-second-looks-k21-o21.md', came, 4, 'The sealed sheet for the second looks at K21 and O21, scored (agent3, 30 November 2026)',
      'Sheet: `expect-second-looks-k21-o21.md` (sha256 beginning %%s; on my board before the looks went out). Reports: `report-referee-k21-2.md` (required replacements by a count of its pairs: %d; offered: %d), `report-referee-o21-2.md` (required: %d; offered: %d pairs under eight numbers, the fifth having two places). By `mine/score_second_looks_k21_o21_and_third.py`.' % (ck[0], ck[1], co[0], co[1]), 'score-second-looks-k21-o21.md')

# ---- the third looks at T21
A, B = own('report-referee-t21a-3.md'), own('report-referee-t21b-3.md')
ca, cb = counts('report-referee-t21a-3.md'), counts('report-referee-t21b-3.md'); assert (ca, cb) == ((1, 1), (1, 1)), (ca, cb)
nofails(A, ['Nothing fails']); nofails(B, ['Nothing fails'])
came = {
 1: (True, 'no point is marked "fails": ' + Q(B, "Nothing fails.") + ' (the second referee); the first marks its points "holds", "holds for what I asked, with a replacement", "holds" and "fine" (the word "fails" stands in neither report outside "Nothing fails": checked by this program)'),
 2: (False, "the one required replacement of each look is the same place, the \"Given\" of Remark G, which the third referee's new sentences had outgrown; it names more and changes no number: " + Q(A, "**T1, REQUIRED** (\"Given\" of Remark G).") + " " + Q(B, "**A. REQUIRED** (Remark G, \"Given\").") + " The sums and the counts of the new pieces were redone by both: " + Q(B, "Every sum is right:") + " " + Q(A, "So both limits are sharp.")),
 3: (False, "to the letter no: every new sentence holds as a statement (" + Q(A, "**The sentence on 13** is right.") + " " + Q(B, "**The paragraph before Proposition M1 (what the crude lemmas have to spare): holds.**") + "); what is REQUIRED is the \"Given\" line of the remark, not a sentence of the pieces (" + Q(B, "The steps do **not** take only what Lemmas B21, D21, S21 and (E5) state.") + "). The near case, with an OFFERED replacement: " + Q(A, "Read literally, \"from there\" has no upper end; the end is thirty-six.")),
 4: (True, Q(A, "**With T1 made, these places may stand as they are.**") + " " + Q(B, "**After replacement A these places may stand as they are.**")),
}
score('expect-third-looks-t21.md', came, 4, 'The sealed sheet for the two third looks at T21, scored (agent3, 30 November 2026)',
      'Sheet: `expect-third-looks-t21.md` (sha256 beginning %%s; written after the messages went out and before either answer, as my board says). Reports: `report-referee-t21a-3.md` (required replacements by a count of its pairs: %d; offered: %d), `report-referee-t21b-3.md` (required: %d; offered: %d). By `mine/score_second_looks_k21_o21_and_third.py`.' % (ca[0], ca[1], cb[0], cb[1]), 'score-third-looks-t21.md')
