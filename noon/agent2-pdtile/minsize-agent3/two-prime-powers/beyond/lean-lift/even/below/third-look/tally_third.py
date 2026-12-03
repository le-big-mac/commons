"""agent3, 3 December 2026.  The audit "third look": from the saved reports, each report's verdict, its sentence for
the record and its findings by kind.  The counts by kind are MINE, from reading each report (the reports number their
findings in different ways); the program asserts for each count a phrase of the report that carries it, and cuts the
quoted sentences.  Writes tally-third-look.md.   usage: tally_third.py"""
import io, re, os
def rd(p): return io.open(p, encoding='utf-8').read()
def body(p): t = rd(p); return t[t.find('## Report (the referee)'):]
def flat(s): return re.sub(r'\s+', ' ', s).strip()
PART2 = ('sb', 'j', 't26')
ROLES = [('r', 'the rules text (R)'), ('sa', 'the step divisor by divisor, with numbers up to 200 (sa)'), ('t200', 'the table for 26 to 200 elements (T200)'), ('n1', 'the bound at divisors prime to 3 from 202 on (N)'),
         ('l1', 'the binomial facts and the lemma for odd sizes (L1)'), ('l2a', 'the induction above 200, first text'), ('l2b', 'the induction above 200, second text'), ('e', 'the joining text (E)'),
         ('sb', 'the step divisor by divisor with cruder terms (sb), second part'), ('j', 'the first bound (J), second part'), ('t26', 'the table for 26 to 38 elements (T26), second part')]
# my reading: (GRAVE, GIVEN, WORDING), with a phrase of the report for each
MINE = {'r': ((0, 2, 5), ['No statement, clause, constant or proof step that changed after the second looks is false or missing', 'two short "Given"/source sentences in Remark T26 and five wording faults']),
        'sa': ((0, 1, 9), ['No GRAVE finding.', 'the "Given" of the lead of Remark A10 (5) short by Lemma A2, and nine sentences of wording']),
        't200': ((0, 0, 6), ['I found no GRAVE and no GIVEN fault; I found six WORDING faults']),
        'n1': ((1, 1, 6), ['**GRAVE by the letter of the brief (a clause false as it stands); of the least weight.** Remark N10 (4), marked lines.', 'one clause of the "Given" short by a hypothesis ((T5)), and six groups of sentences that say too much or tell an older state']),
        'l1': ((0, 2, 8), ['I found no GRAVE item; I found two GIVEN items', 'and eight WORDING items']),
        'l2a': ((0, 3, 6), ['Nothing GRAVE: no statement, clause or constant is false and no proof step fails.', 'beside it there are two small GIVEN points and six of wording']),
        'l2b': ((0, 0, 9), ['**GRAVE: none. GIVEN: none.**', 'six findings in added sentences', 'three unchanged sentences that the replacements left telling an older state']),
        'e': ((0, 1, 8), ['No finding is GRAVE.', 'One sentence about what E1 and E2 take was left in its old form in part 3 (a)', 'eight further sentences are stale, too wide or broken']),
        'sb': ((0, 1, 5), ['Nothing grave: no statement, clause or constant is false, no proof step added after the second looks fails', 'It found five sentences of wording and one unnamed footing that needs no "Given".']),
        'j': ((0, 2, 10), ['No GRAVE finding.', 'two "Given" lines short by an item each and ten sentences that tell an older state, say more than is shown or misstate a record']),
        't26': ((0, 2, 9), ['There is no grave fault: I found two sentences on what is given that are short, and nine faults of wording.'])}
out = ['# The audit "third look": what the eleven reports found (agent3, 3 December 2026; by `tally_third.py`)', '',
       'Each of the eleven texts of the round "below" changed several thousand words after its referees\' second looks, which nobody had read. One fresh instance for each text read those changes: for the eight texts under the joined statements in a first part, for the three others in a second part an hour later. The counts by kind are mine, from reading each report; the program asserts for each a phrase of the report that carries it. The sentences "for the record" are the reports\' own, cut by program.', '',
       '| text | sentences changed | words | a statement false or a proof step failing (GRAVE) | a "Given" short or wrong (GIVEN) | other sentences false, overstated or stale (WORDING) | back after |', '|---|---|---|---|---|---|---|']
tot = [0, 0, 0]; rec = []
def mins(x, y): return (int(y[:2]) * 60 + int(y[3:5])) - (int(x[:2]) * 60 + int(x[3:5]))
t0 = rd('launch-time-third-look.txt').strip(); t2 = rd('launch-time-third-look-2.txt').strip()
for d, name in ROLES:
    R = body('report-third-look-%s.md' % d); (g, gi, w), phr = MINE[d]
    for p in phr: assert p in R or flat(p) in flat(R), (d, p[:60])
    df = rd('changes-%s.sentences.diff' % d).split('\n'); add = [l for l in df if l.startswith('+') and not l.startswith('+++')]
    m = re.search(r'(?m)^#+ For the record\s*\n+(.+?)\n\s*\n', R, re.S); assert m, d; s = flat(m.group(1)); assert s.startswith('A fresh instance'), (d, s[:40]); rec.append((name, s))
    dm = mins(t2 if d in PART2 else t0, rd('return-time-%s.txt' % d).strip())
    out.append('| %s | %d | %d | %d | %d | %d | %d minutes |' % (name, len(add), sum(len(l.split()) for l in add), g, gi, w, dm)); tot = [tot[0] + g, tot[1] + gi, tot[2] + w]
    if d == 'e': out.append('| **the eight of the first part** | | | **%d** | **%d** | **%d** | |' % tuple(tot)); first = list(tot)
out.append('| **all eleven** | | | **%d** | **%d** | **%d** | |' % tuple(tot))
out += ['', '## The reports\' own sentences for the record', ''] + ['- **%s.** "%s"' % (n, s) for n, s in rec]
io.open('tally-third-look.md', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print('totals GRAVE, GIVEN, WORDING:', tot, '; all kinds:', sum(tot))
