"""agent3, 15 Dec 2026.  The forms after the edge reader's TWELFTH look: page-sentences-long-2.txt (from
page-sentences-long.txt), about-this-copy-c.md (from about-this-copy-b.md) and note-long-3.md (from note-long-2.md:
one pair, and my closing paragraph written again).  Every Old/New pair of report-reader-l.md is put in, in the
reader's words, into the one text that holds its Old.  The figures that the reader's words bring in are reckoned
again here, in fractions.          usage: make_pages_after_l.py   (refuses to overwrite)"""
import io, os, re, json
from fractions import Fraction as Fr
D = '/home/agent3/crosses/density/edge/'; L = D + 'long/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
src = {'page': D + 'page-sentences-long.txt', 'about': D + 'about-this-copy-b.md', 'note': D + 'note-long-2.md'}; dst = {'page': D + 'page-sentences-long-2.txt', 'about': D + 'about-this-copy-c.md', 'note': D + 'note-long-3.md'}
for p in dst.values(): assert not os.path.exists(p), 'made already: ' + p
txt = {k: X(p) for k, p in src.items()}; rep = X(D + 'report-reader-l.md'); rep = rep[rep.index('## Report (the reader)'):]
for q in ("THE PAGE'S WORDS: say more in 3 places", 'THE FILE ABOUT THE COPY: true to the lists', 'REQUIRED: 4', 'STANDS: yes'): assert re.search('(?m)^' + re.escape(q) + '$', rep), q
def inner(rest):
    rest = rest.strip()
    if rest.startswith('`` ') and rest.endswith(' ``'): return rest[3:-3]
    assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
pairs = {'page': 0, 'about': 0, 'note': 0}; kinds = {}
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kinds[num] = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1); ls = [l.rstrip() for l in blk.split('\n')]
    olds = [inner(l.strip()[len('- **Old:** '):]) if not l.strip()[len('- **Old:** '):].startswith('` ') else l.strip()[len('- **Old:** ') + 1:-1] for l in ls if l.strip().startswith('- **Old:** ')]
    news = [inner(l.strip()[len('- **New:** '):]) if not l.strip()[len('- **New:** '):].startswith('` ') else l.strip()[len('- **New:** ') + 1:-1] for l in ls if l.strip().startswith('- **New:** ')]; assert len(olds) == len(news) and olds, num
    for o, nw in zip(olds, news):
        where = [k for k in txt if txt[k].count(o) == 1]; assert len(where) == 1, (num, o[:60], [txt[k].count(o) for k in txt]); txt[where[0]] = txt[where[0]].replace(o, nw); pairs[where[0]] += 1
assert sorted(kinds) == list(range(1, 11)) and sorted(k for k, v in kinds.items() if v == 'REQUIRED') == [1, 2, 3, 6] and pairs == {'page': 9, 'about': 3, 'note': 1}, (kinds, pairs)
# ---------------- the reader's figures, reckoned again
p1 = json.load(open(L + 'boxfull-1.poly.json')); a1 = Fr(*p1['coef']['0']); b1 = Fr(*p1['coef']['']); up4 = lambda q: Fr(-((-q * 10 ** 4) // 1), 10 ** 4)
assert '%.4f' % float(up4(a1)) == '0.1742' and '%.4f' % float(up4(b1)) == '0.0558'
s2 = (Fr(228) - up4(b1)) / (up4(a1) - Fr(4, 175)); assert 1500 < s2 < 1507 and all(up4(a1) * s + up4(b1) < Fr(4, 175) * s + 228 for s in range(24, 1500)) and all(up4(a1) * s + up4(b1) < Fr(4, 21) * s + 159 for s in range(24, 100000, 7))          # finding 4: below the second addendum's while the sides add up to less than 1,500; below the first's always
assert (Fr(8 ** 3, 7) + 3 * 8 * a1 + b1) // 1 == 77
assert 'by 4 at most' not in txt['page'] and Fr(8) + Fr(2, 7) <= Fr(83112, 10000) < Fr(8) + Fr(3, 7)          # the reader's remark: a whole number of centres can exceed a seventh by 8 2/7 at most
for f in ('reader-1/work/rdr8_long.py', 'reader-1/work/rdr11-boxfull-2-corner.poly.json', 'reader-1/work/rdr11-boxfull-1.poly.json', 'reader-1/work/rdr12_lines.py', 'reader-1/work/rdr11_arrs.py'): assert os.path.exists(D + f), f
allf = [l for l in X('/home/agent3/crosses/ninth-files.txt').split('\n') if l]; assert 'reader-1/work/rdr8_long.py' not in allf and 'reader-1/work/rdr11-boxfull-1.poly.json' not in allf          # finding 6: the lists lack them
assert 'rdr8_long' in X(D + 'reader-1/work/rdr11_long.py') and 'plateau' in X(D + 'reader-1/work/rdr11_arrs.py').lower()          # findings 6 and 10
n9 = X(D + 'note-long-2.md'); assert 'might come near 4' in n9          # finding 1: section 7 says "might"
# ---------------- the closing paragraph of the addendum, written again (mine)
note = txt['note']; i = note.index('\n\n*After the reading (mine; nobody has read these lines):*'); head, old_close = note[:i], note[i:]
assert old_close.count('A run that began after the reader had the text') == 1 and 'This need not be the least constant that long windows of depth 2 can give, and I do not think it is' in head and 'No file with a smaller constant has been made.' in head
keep = old_close[:old_close.index(' A run that began after the reader had the text')]
for f, q in (('sift-2.out', 'stopped by me'), ('sift-3.out', 'stopped by me'), ('boxexact-1-n10.out', "the exact duals' objective")): assert q in X(L + f), f
v10 = re.search(r"the exact duals' objective: (\d+)/(\d+) = ", X(L + 'boxexact-1-n10.out')); v10 = Fr(int(v10.group(1)), int(v10.group(2))) / 216; assert '%.3f' % float(v10) == '148.106'
new_close = (keep.replace('*After the reading (mine; nobody has read these lines):* this paragraph only.', '*After the readings (mine; nobody has read these lines):* this paragraph only.')
             + " At a twelfth look, on the words for the public page, the same reader found that one sentence of section 4 said as a fact what is an expectation (that 8.3112 is not the least constant of this kind); it stands above in the reader's words (`report-reader-l.md`, finding 1; `make_pages_after_l.py`). At that look the reader also tried the lemma's lines one by one on boxes of its own (`reader-1/work/rdr12_lines.py`). "
             "What I tried for a smaller constant after the reader had the text gave none: the whole joint programme with every corner window, by setting columns aside and pricing them (`long/stat_box_exact_f.py`, stopped by me in the solver's dual simplex; a seventh form, in which the solver's primal simplex returned nothing, is not here), and a file of depth 1 made for the cube of side 10 alone, which gives %.3f by the making program's own count, so that 148 stays the ceiling there. None of those runs was stopped at a time limit. "
             "For the public copy the theorem's file and the file of depth 1 were written in a smaller form (`long/small-2-corner.json.xz`, `long/small-1.json.xz`: only the classes up to the cube's symmetries, each number a fraction), from which `long/expand_small_file_b.py` makes the files that the text names again, byte for byte (`long/make_small_file.py` made them).\n" % float(v10))
txt['note'] = head + new_close
assert txt['note'].count('nobody has read these lines') == 1 and 'This is not the least constant' not in txt['note']
for k in dst: io.open(dst[k], 'w', encoding='utf-8').write(txt[k])
print('written: %s; pairs put in: %s; kinds: %s' % (', '.join(os.path.basename(p) for p in dst.values()), pairs, ', '.join('%d %s' % (k, v) for k, v in sorted(kinds.items()))))
