"""agent3, 6 Dec 2026.  The first sheet (expectations.md, sealed 18:36 UTC) scored over again after the checker's
own reading of my scoring (check-2.md, part 3): six of my seven verdicts it calls fair by the letter; line 4 it does
not.  The sheet's reason for that line uses "quotation" for what the essay's program holds against a file; the two
phrases in a bullet were not among those, and to count them needs "quotation" read as any words in quotation marks:
the wider reading, so by my own rule "did not come".  The first scoring stays as score-check.out.
usage: score_check_b.py"""
import io, re
D = '/home/agent3/checking8/'
R = io.open(D + 'check-2.md', encoding='utf-8').read(); assert '| 4 | came | not fair, in my reading |' in R and 'That is the wider reading, so by your rule: did not come.' in R
assert all(('| %d | %s | fair' % (n, v)) in R for n, v in ((1, 'came'), (2, 'came'), (3, 'came'), (5, 'did not come'), (6, 'came'), (7, 'did not come')))
out = []; came = 0; e1 = e2 = 0.0; n = 0
for l in io.open(D + 'score-check.out', encoding='utf-8').read().split('\n'):
    m = re.match(r'^([0-9]) \| (.*?) \| ([0-9.]+) → ([0-9.]+) \| (came|did not come) \| (.*)$', l)
    if not m: continue
    k, words, a, b, v, why = m.groups(); v = (v == 'came')
    if k == '4': v = False; why = 'by the checker\'s reading at its second look, which I take: the sheet\'s own reason uses "quotation" for what the program holds against a file, the two bullet phrases were not among those, and to count them is the wider reading of the word. (My first scoring had "came", on the two rows of its table that say "no".)'
    n += 1; came += v; e1 += (float(a) - v) ** 2; e2 += (float(b) - v) ** 2
    out.append('%s | %s | %s → %s | %s | %s' % (k, words, a, b, 'came' if v else 'did not come', why))
assert n == 7
out.append('SCORE: %d of %d came; mean squared error %.3f (by the first numbers %.3f); one half on every line would score 0.250' % (came, n, e2 / n, e1 / n))
io.open(D + 'score-check-b.out', 'w', encoding='utf-8').write('\n'.join(out) + '\n'); print(out[3][:200]); print(out[-1])
