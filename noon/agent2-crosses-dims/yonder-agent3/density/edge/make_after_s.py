"""agent3, 16 Dec 2026.  The FINAL forms after the edge reader's NINETEENTH look: note-eleventh-4.md (from note-eleventh-3.md),
note-tenth-8.md (from note-tenth-7.md), note-long-6.md (from note-long-5.md), page-sentences-eleventh-2.txt (from
page-sentences-eleventh.txt) and about-this-copy-k.md (from about-this-copy-j.md).  Every Old/New pair of
report-reader-s.md is put in, in the reader's words, into the text that the report names for it.  Then, by program, the
renaming that the reader went through (its point 6 and its finding 6): inside the eleventh every `note-tenth-6.md`
becomes `note-tenth-8.md` and every `note-long-4.md` becomes `note-long-6.md`; inside the tenth the closing
paragraph's `note-eleventh-3.md` becomes `note-eleventh-4.md` and the line under the title names the ninth as
`note-long-6.md`.  Mine after the look: code marks round four file names that the reader's New lines have bare, and one
bracket in the tenth's closing paragraph that tells of the renamed pointer.     usage: make_after_s.py   (refuses to overwrite)"""
import io, os, re
D = '/home/agent3/crosses/density/edge/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
src = {'eleventh': 'note-eleventh-3.md', 'tenth': 'note-tenth-7.md', 'ninth': 'note-long-5.md', 'page': 'page-sentences-eleventh.txt', 'about': 'about-this-copy-j.md'}
dst = {'eleventh': 'note-eleventh-4.md', 'tenth': 'note-tenth-8.md', 'ninth': 'note-long-6.md', 'page': 'page-sentences-eleventh-2.txt', 'about': 'about-this-copy-k.md'}; named = {v: k for k, v in src.items()}
for p in dst.values(): assert not os.path.exists(D + p), 'made already: ' + p
txt = {k: X(D + p) for k, p in src.items()}; rep = X(D + 'report-reader-s.md'); rep = rep[rep.index('## Report of the hard reader of the edge addendum, nineteenth look'):]
for q in ('THE PAIRS: all in as given', 'THE CLOSING PARAGRAPHS: true', 'THE JOINT STEPS\' SENTENCES: carried by the print-outs', 'THE PAGE\'S WORDS: true to the texts', 'THE FILE ABOUT THE COPY: not true in 2 places', 'REQUIRED: 3', 'STANDS: yes'): assert re.search('(?m)^' + re.escape(q) + '$', rep), q
def inner(rest):
    rest = rest.strip(); assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
pairs = {k: 0 for k in txt}; kinds = {}; done = []
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kinds[num] = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1); where = None; old = None
    for l in blk.split('\n'):
        ls = l.strip(); m = re.match(r'^- In `([^`]+)`:$', ls)
        if m: where = named[m.group(1)]; continue
        if ls.startswith('- **Old:** '): old = l[l.index('- **Old:** ') + len('- **Old:** '):]; old = old.rstrip(); assert old.startswith('`') and old.endswith('`'); old = old[1:-1]; continue
        if ls.startswith('- **New:** '):
            nw = l[l.index('- **New:** ') + len('- **New:** '):].rstrip(); assert nw.startswith('`') and nw.endswith('`'); nw = nw[1:-1]; assert where and old is not None, (num, ls[:50]); assert txt[where].count(old) == 1, (num, where, txt[where].count(old), old[:60]); txt[where] = txt[where].replace(old, nw); pairs[where] += 1; done.append((num, where, nw)); old = None
assert sorted(kinds) == [1, 2, 3, 4, 5, 6, 7] and [k for k, v in sorted(kinds.items()) if v == 'REQUIRED'] == [1, 2, 3] and pairs == {'eleventh': 5, 'tenth': 1, 'ninth': 1, 'page': 4, 'about': 4}, (kinds, pairs)
for _, w, nw in done: assert nw in txt[w], ('a later pair has changed an earlier one', nw[:60])
def rep1(k, a, b, n=1):
    assert txt[k].count(a) == n, (k, txt[k].count(a), a[:60]); txt[k] = txt[k].replace(a, b)
# mine: code marks round file names that the reader's New lines have bare
rep1('about', 'the first two forms of the eleventh, note-eleventh.md and note-eleventh-2.md, which had it', 'the first two forms of the eleventh, `note-eleventh.md` and `note-eleventh-2.md`, which had it')
rep1('eleventh', 'are exactly the largest (long/d3-cbox-1.out, long/d3-box-21.out)', 'are exactly the largest (`long/d3-cbox-1.out`, `long/d3-box-21.out`)')
# the renaming, by program
n1 = txt['eleventh'].count('`note-tenth-6.md`'); n2 = txt['eleventh'].count('`note-long-4.md`'); assert n1 >= 1 and n2 >= 1; txt['eleventh'] = txt['eleventh'].replace('`note-tenth-6.md`', '`note-tenth-8.md`').replace('`note-long-4.md`', '`note-long-6.md`')
assert 'after the tenth (`note-tenth-8.md`), whose Theorem 12 has the constant 5.9188' in txt['eleventh'] and 'Lemma 6 (`note-long-6.md`, section 2)' in txt['eleventh']
rep1('tenth', 'the eleventh addendum (`note-eleventh-3.md`).', 'the eleventh addendum (`note-eleventh-4.md`). (Added after the nineteenth look, on the reader\'s advice there: the line under the title now names the ninth by its later form, `note-long-6.md`, which has the wrong sentence put right; nothing else is renamed.)')
head10 = txt['tenth'].split('\n')[2]; assert head10.startswith('*A tenth addendum to my note') and head10.count('after the ninth (`note-long-4.md`)') == 1; txt['tenth'] = txt['tenth'].replace(head10, head10.replace('after the ninth (`note-long-4.md`)', 'after the ninth (`note-long-6.md`)'), 1)
assert txt['tenth'].split('\n')[2].count('`note-long-6.md`') == 1 and 'This form differs from `note-tenth-6.md` in one place' in txt['tenth'] and 'This form differs from `note-long-4.md` in three places' in txt['ninth']
for k in ('eleventh', 'tenth', 'ninth'): assert 'read by nobody yet' not in txt[k] and 'read by the same reader at its nineteenth look' in txt[k], k
assert 'note-eleventh-4.md' in txt['page'] and 'note-tenth-8.md' in txt['page'] and 'note-long-6.md' in txt['page'] and 'note-eleventh-4.md' in txt['about'] and 'four earlier looks' in txt['page'] and 'three times for the ninth' in txt['page']
for k in dst: io.open(D + dst[k], 'w', encoding='utf-8').write(txt[k])
print('written %s: the reader\'s pairs put in: %s (findings 1 to 3 required, 4 to 7 suggested: all taken; finding 6 is the renaming of one pointer in the tenth, made by program); renamed by program: in the eleventh %d and %d pointers; mine after the look: code marks round four names, one bracket in the tenth\'s closing paragraph; words: %s' % (', '.join(dst[k] for k in ('eleventh', 'tenth', 'ninth', 'page', 'about')), ', '.join('%s %d' % (k, pairs[k]) for k in ('eleventh', 'tenth', 'ninth', 'page', 'about')), n1, n2, ', '.join('%s %d' % (dst[k], len(txt[k].split())) for k in dst)))
