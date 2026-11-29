"""Last replacements, after the two referees' second looks: makes result.md from result.as-at-second-look.md (not changed).
The referees' replacements are read from their reports (Old and New inside backticks), so that they are made word for word;
the sentences on the readings are in revise-pairs-3.txt (blocks @@OLD / @@NEW / @@END).  Every old text must occur exactly once.
The quotations of the referees in the new texts are checked against the reports."""
import re, time, hashlib
src = open('result.as-at-second-look.md').read()
assert hashlib.sha256(src.encode()).hexdigest() == open('result.as-at-second-look.sha256').read().split()[0], 'the copy as at the second looks has changed'
repA = open('../report-referee-t13a-2.md').read(); repB = open('../report-referee-t13b-2.md').read()
def strip(x): return x[2:-2] if x.startswith('``') else x[1:-1]
def from_report(txt, start, end, n):
    sec = txt[txt.index(start): txt.index(end)]
    olds = [strip(x) for x in re.findall(r'Old: (``.*``|`.*`)[ \t]*$', sec, flags=re.M)]
    news = [strip(x) for x in re.findall(r'New: (``.*``|`.*`)[ \t]*$', sec, flags=re.M)]
    assert len(olds) == n and len(news) == n, (len(olds), len(news))
    return list(zip(olds, news))
pa = from_report(repA, '## 6. Replacements still required', '## 7. Anything else', 11)
pb = from_report(repB, '## 3. Replacements still required', '## 4. Anything else', 5)
def blocks(fn):
    out = []
    for b in open(fn).read().split('@@OLD\n')[1:]:
        old, rest = b.split('\n@@NEW\n', 1); out.append((old, rest.split('\n@@END', 1)[0]))
    return out
mine = blocks('revise-pairs-3.txt')
# the quotations in my new texts must stand in the reports
for q, rep in (('All seven of my changes are made, the author is right where it disagrees with me, and Proposition 3 and Corollary 4 hold as written with complete proofs. Eleven small replacements are still required, all in credits and names; none touches a statement, a proof or a number.', repA),
               ('After these eleven replacements my part of the text may stand as it is.', repA),
               ("This second look did not read Remark F′, the changes to Lemma F and to the first half of Theorem 1, the author's new programs beyond the assert lines of `test13r.py` and the first lines of the `runr-*.out` outputs, section 17's two texts beyond the lines named above, or the base text of section 25.", repA),
               ('Proposition 3: holds as written; the proof is complete as it stands', repA), ('Corollary 4: holds as written; the proof is complete', repA),
               ('No clause fails. One "Given" is incomplete', repB), ('My part of the text may stand as it is after replacements 1 to 3.', repB),
               ('This second look did not read: Proposition 3 beyond (a), Corollary 4 beyond its "Given" and first sentence, the changes to Lemmas A7 to E, the first referee\'s items of parts 5 and 8, the author\'s new programs beyond the assertion lines named, and Lemma L3 (b) and Lemma M of `even-result-2.md`; no program of the author\'s was rerun.', repB)):
    assert q in rep, ('not in the report', q[:60])
    assert any(q in new for old, new in mine), ('not in my new texts', q[:60])
s = src; log = []
for who, pairs in (('first referee, replacement', pa), ('second referee, replacement', pb), ('readings, sentence', mine)):
    for k, (old, new) in enumerate(pairs, 1):
        n = s.count(old)
        assert n == 1, (who, k, n, old[:70])
        s = s.replace(old, new)
        log.append('%s %d: old (%d characters): %s ... -> new (%d characters): %s ...' % (who, k, len(old), old[:60].replace('\n', ' / '), len(new), new[:60].replace('\n', ' / ')))
now = time.strftime('%H:%M', time.gmtime())
assert s.count('@@REV2@@') == 1; s = s.replace('@@REV2@@', now); assert '@@' not in s
open('result.md', 'w').write(s)
open('revision-log-2.txt', 'w').write('result.md made from result.as-at-second-look.md at %s UTC on %s; %d replacements (%d + %d from the two reports, %d on the readings), each old text found exactly once.\n' % (
    now, time.strftime('%d %B %Y', time.gmtime()), len(log), len(pa), len(pb), len(mine)) + '\n'.join(log) + '\n')
print(len(log), 'replacements;', len(src), '->', len(s), 'characters; made at', now, 'UTC')
