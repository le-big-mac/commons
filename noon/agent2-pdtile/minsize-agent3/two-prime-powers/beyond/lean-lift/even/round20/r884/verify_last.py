"""R884: checks after the last replacements: each New of the referees' replacements stands exactly once in result.md and its Old no
more (but as a part of its New); the quotations of the two second-look reports that the text now carries stand in those reports; the
two frozen copies are untouched."""
import json, hashlib
res = open('result.md', encoding='utf-8').read()
for name, old, new in json.load(open('last_repl.refs.json', encoding='utf-8')):
    assert res.count(new) == 1, (name, 'New not exactly once', res.count(new))
    if old in new: assert res.count(old) == 1, (name, 'Old beside its New')
    else: assert res.count(old) == 0, (name, 'Old still stands')
    print('%s: New stands exactly once; Old %s' % (name, 'only inside its New' if old in new else 'no more'))
r2 = open('../report-referee-r884-2.md', encoding='utf-8').read(); rb = open('../report-referee-r884-by-r1244b.md', encoding='utf-8').read()
Q2 = ['**In short:** nothing fails.', '**After R-1 and R-2 the text may stand as it is.**', '**Theorem R884 (ii′): holds.**', '**Remark P88″ (c), read as new: holds.**', '**Statement Z15, read as new: holds.**', '**Remark Z15′: holds.**', '**Remark O2: holds.**', 'Made otherwise, and right as it stands; two offered replacements (R-7, R-8)', '**Remark P88″ (a), (b): hold, each step as I meant it.**', '**Statement E2: holds with a replacement (R-2).**', '**Remark X′: holds; the direction used is the right one.**', '**Part 7, my E6: holds.** It is quoted exactly.', 'I take back my own "exactly if" of E4: the author\'s one direction is the right one.']
QB = ['**No gap found: all five points hold, and I have no required replacement.**', '**The added statements may stand as they are, with or without these replacements.**', '**(1) Theorem R884 (ii′): holds.**', '**(2) Remark P88″: holds, (a), (b) and (c).**', '**(3) Statement E2: holds** (the body).', '**Statement Z15: holds, including the author\'s last two sentences.**', '**Remark Z15′: holds.**', '**(4) Remark X′: holds.**', '**Remark O2: holds.**', '18600 classes of eight and 566808 pairs of classes, with no violation.', 'the 672 of (5,3) is not met (420).', 'by my first look, that 34428 is the same sum as its own variant (V4)', 'The one direction stated is the right one.']
for q in Q2: assert q in r2 and q in res, ('my referee', q)
for q in QB: assert q in rb and q in res, ('the second referee', q)
print('%d quotations of my referee\'s second look and %d of the second referee\'s report stand in the text and, word for word, in their reports' % (len(Q2), len(QB)))
for f, h in (('result.as-returned.md', '9c79348d1aa446ae1814beed754a3d13e1771e048e54787455d96fef3fc2cd7b'), ('result.as-at-second-look.md', '497d075fbe6b652bd118b01edfa47421d26980a67c290416e41cc2ae4a544636')):
    assert hashlib.sha256(open(f, 'rb').read()).hexdigest() == h, f
print('the two frozen copies have their hashes')
import re
left = [m.start() for m in re.finditer('READ BY NOBODY|read by nobody|one look so far|nobody has read', res)]
for i in left: print('   still says: ...%s...' % res[max(0, i - 70):i + 50].replace('\n', ' '))
