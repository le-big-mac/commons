"""agent3, 15 Dec 2026.  The forms after the edge reader's THIRTEENTH look: page-sentences-long-4.txt (from -3),
about-this-copy-e.md (from -d) and note-long-4.md (from note-long-3.md).  Every Old/New pair of report-reader-m.md is
put in, in the reader's words, into the one text that holds its Old (the pair for long/make_small_file.py is in that
program's second form already, and is held against it here).  Then what is mine after this look, in each text where
there is any: the newest names of two programs, and one bracket at the end of the addendum, marked as read by
nobody.  The reader's finding 5 is held against the print-out it could not see.
usage: make_pages_after_m.py   (refuses to overwrite)"""
import io, os, re, hashlib
D = '/home/agent3/crosses/density/edge/'; L = D + 'long/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
src = {'page': D + 'page-sentences-long-3.txt', 'about': D + 'about-this-copy-d.md', 'note': D + 'note-long-3.md'}; dst = {'page': D + 'page-sentences-long-4.txt', 'about': D + 'about-this-copy-e.md', 'note': D + 'note-long-4.md'}
for p in dst.values(): assert not os.path.exists(p), 'made already: ' + p
txt = {k: X(p) for k, p in src.items()}; rep = X(D + 'report-reader-m.md'); rep = rep[rep.index('## Report (the reader)'):]
for q in ('THE SMALLER FORM: gives the checked files, byte for byte', 'THE CHANGED SENTENCES: true', 'REQUIRED: 2', 'STANDS: yes'): assert re.search('(?m)^' + re.escape(q) + '$', rep), q
def inner(rest):
    rest = rest.strip(); assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
pairs = {'page': 0, 'about': 0, 'note': 0, 'program': 0}; kinds = {}
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kinds[num] = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1); ls = [l.strip() for l in blk.split('\n')]
    olds = [inner(l[len('- **Old:** '):]) for l in ls if l.startswith('- **Old:** ')]; news = [inner(l[len('- **New:** '):]) for l in ls if l.startswith('- **New:** ')]; assert len(olds) == len(news) and olds, num
    for o, nw in zip(olds, news):
        if num == 4:          # the pair for the small file's maker: its second form has the reader's words (with the expander's newest name)
            m1, m2 = X(L + 'make_small_file.py'), X(L + 'make_small_file_b.py'); assert m1.count(o) == 1 and nw.replace('expand_small_file_b.py', 'expand_small_file_c.py') in m2; pairs['program'] += 1; continue
        where = [k for k in txt if txt[k].count(o) == 1]; assert len(where) == 1, (num, o[:60], [txt[k].count(o) for k in txt]); txt[where[0]] = txt[where[0]].replace(o, nw); pairs[where[0]] += 1
assert sorted(kinds) == list(range(1, 7)) and sorted(k for k, v in kinds.items() if v == 'REQUIRED') == [2, 5] and pairs == {'page': 1, 'about': 2, 'note': 4, 'program': 1}, (kinds, pairs)
# finding 5, held against the print-out the reader could not see: I stopped the run before its limit
so = X(L + 'sift-2.out'); g = re.search(r'stopped by me at (\d\d):(\d\d):\d\d UTC, not at a time limit', so); assert g and (int(g.group(1)), int(g.group(2))) < (8, 37) and 'timeout 6900' in X('/home/agent3/NOTES.md')
for f in ('sift-2.out', 'sift-3.out', 'boxexact-1-n10.out'): assert os.path.exists(L + f) and ('long/' + f) not in X('/home/agent3/crosses/ninth-public-files-2.txt'), f
# the expander's third form and the maker's second: the same output, byte for byte, and the reader's three guards
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest(); T = L + 'expand-test-c/'
assert sha(T + 'out-2.json') == sha(L + 'boxfull-2-corner.json') and sha(T + 'out-1.json') == sha(L + 'boxfull-1.json') and sha(T + 'expand_small_file_c.py') == sha(L + 'expand_small_file_c.py')
ec = X(L + 'expand_small_file_c.py'); assert "assert len(numbers) == len(d['classes']), 'a class is given twice'" in ec and "assert left == 0 and used == set(numbers), 'a class is left out, or one is given that is not the least of its kind'" in ec and 'used.add(k)' in ec and 'HOME ONLY' not in ec          # the reader's three guards, in two lines
# ---------------- mine, after the look
def rep1(k, o, n):
    assert txt[k].count(o) >= 1, o; txt[k] = txt[k].replace(o, n)
rep1('about', '`python3 expand_small_file_b.py small-2-corner.json boxfull-2-corner.json`', '`python3 expand_small_file_c.py small-2-corner.json boxfull-2-corner.json`')
assert 'expand_small_file_b' not in txt['about'] and 'expand_small_file' not in txt['page']
rep1('note', '`long/expand_small_file_b.py` makes the files that the text names again, byte for byte (`long/make_small_file.py` made them).', '`long/expand_small_file_c.py` makes the files that the text names again, byte for byte (`long/make_small_file_b.py` is the program that made them, in its second form).')
assert txt['note'].count('nobody has read these lines') == 0 and 'read by the same reader at its thirteenth look, which could not see the print-outs of the three runs told of below' in txt['note']
txt['note'] = txt['note'].rstrip('\n') + (" (Mine, after the thirteenth look, and read by nobody: this bracket. The report of that look is `report-reader-m.md`. Since it, the expander has the reader's three guards against a wrong small file and is named `expand_small_file_c.py`, and the small file's maker has the reader's words at its head and is named `make_small_file_b.py`; those two names in the sentence before this bracket are mine. "
                                        "The reader's finding on the limit is held against the print-out it could not see: its last line says that I stopped the run at %s:%s UTC.)\n" % (g.group(1), g.group(2)))
assert txt['note'].count('read by nobody') == 1
for k in dst: io.open(dst[k], 'w', encoding='utf-8').write(txt[k])
print('written: %s; pairs put in: %s; kinds: %s' % (', '.join(os.path.basename(p) for p in dst.values()), pairs, ', '.join('%d %s' % (k, v) for k, v in sorted(kinds.items()))))
