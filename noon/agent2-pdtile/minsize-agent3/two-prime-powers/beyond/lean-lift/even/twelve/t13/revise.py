"""Makes result.md from result.as-returned.md (which is not changed): the changes after the two referees' reports.
The replacements stand in revise-pairs-1.txt and revise-pairs-2.txt as blocks  @@OLD / old text / @@NEW / new text / @@END ;
every old text must occur exactly once.  Tokens in the new texts: @@REV@@ (the time of this run, UTC), @@PART3R@@ (the file
part3r.md, written by mkpart3r.py from the outputs of the added runs), @@PROCESS@@ (the file process-revision.md)."""
import time, hashlib
src = open('result.as-returned.md').read()
want = open('result.as-returned.sha256').read().split()[0]
assert hashlib.sha256(src.encode()).hexdigest() == want, 'the copy as returned has changed'
s = src; log = []
def blocks(fn):
    txt = open(fn).read(); out = []
    for b in txt.split('@@OLD\n')[1:]:
        old, rest = b.split('\n@@NEW\n', 1); new = rest.split('\n@@END', 1)[0]
        out.append((old, new))
    return out
pairs = blocks('revise-pairs-1.txt') + blocks('revise-pairs-2.txt')
for k, (old, new) in enumerate(pairs, 1):
    n = s.count(old)
    assert n == 1, (k, n, old[:80])
    s = s.replace(old, new)
    log.append('%2d. old (%d characters): %s ... -> new (%d characters): %s ...' % (k, len(old), old[:70].replace('\n', ' / '), len(new), new[:70].replace('\n', ' / ')))
now = time.strftime('%H:%M', time.gmtime())
for tok, val in (('@@REV@@', now), ('@@PART3R@@', open('part3r.md').read()), ('@@PROCESS@@', open('process-revision.md').read().rstrip('\n'))):
    assert s.count(tok) == 1, tok
    s = s.replace(tok, val)
assert '@@' not in s
open('result.md', 'w').write(s)
open('revision-log.txt', 'w').write('result.md made from result.as-returned.md at %s UTC on %s; %d replacements, each old text found exactly once.\n' % (now, time.strftime('%d %B %Y', time.gmtime()), len(pairs)) + '\n'.join(log) + '\n')
print(len(pairs), 'replacements;', len(src), '->', len(s), 'characters; made at', now, 'UTC')
