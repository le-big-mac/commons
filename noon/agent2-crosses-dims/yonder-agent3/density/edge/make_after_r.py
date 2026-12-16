"""agent3, 16 Dec 2026.  The forms after the edge reader's EIGHTEENTH look: note-eleventh-3.md (from note-eleventh-2.md),
note-tenth-7.md (from note-tenth-6.md), note-long-5.md (from note-long-4.md) and page-sentences-tenth-3.txt (from
page-sentences-tenth-2.txt).  Every Old/New pair of report-reader-r.md is put in, in the reader's words, into the text
that the report names for it (the page's pair into the second form of the page's words, where its Old stands as it
stood in the first).  Into the ninth also the one pair that the reader's FOURTEENTH report gave for a later form of it
("might come near 4").  Then, in each of the three addenda, a closing paragraph of mine that says what was changed
and why, marked as read by nobody.  Figures by program.           usage: make_after_r.py   (refuses to overwrite)"""
import io, os, re
D = '/home/agent3/crosses/density/edge/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
src = {'eleventh': 'note-eleventh-2.md', 'tenth': 'note-tenth-6.md', 'ninth': 'note-long-4.md', 'page': 'page-sentences-tenth-2.txt'}; dst = {'eleventh': 'note-eleventh-3.md', 'tenth': 'note-tenth-7.md', 'ninth': 'note-long-5.md', 'page': 'page-sentences-tenth-3.txt'}
named = {'note-eleventh-2.md': 'eleventh', 'note-tenth-6.md': 'tenth', 'note-long-4.md': 'ninth', 'page-sentences-tenth.txt': 'page'}
for p in dst.values(): assert not os.path.exists(D + p), 'made already: ' + p
txt = {k: X(D + p) for k, p in src.items()}; rep = X(D + 'report-reader-r.md'); rep = rep[rep.index('## Report of the hard reader of the edge addendum, eighteenth look'):]
for q in ('MY OWN CHECK OF THE FILE: the same eight coefficients', 'THEOREM 13: shown', 'THE FILE OF DEPTH 2 READ AT DEPTH 3: gap', 'THE CORNERS\' ARGUMENT: holds as worded', 'REQUIRED: 3', 'STANDS: yes'): assert re.search('(?m)^' + re.escape(q) + '$', rep), q
def inner(rest):
    rest = rest.strip(); assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
pairs = {k: 0 for k in txt}; kinds = {}; done = []
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kinds[num] = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1); where = None; old = None
    for l in blk.split('\n'):
        l = l.strip(); m = re.match(r'^- In `([^`]+)`:$', l)
        if m: where = named[m.group(1)]; continue
        if l.startswith('- **Old:** '): old = inner(l[len('- **Old:** '):]); continue
        if l.startswith('- **New:** '):
            nw = inner(l[len('- **New:** '):]); assert where and old is not None, (num, l[:50]); assert txt[where].count(old) == 1, (num, where, txt[where].count(old), old[:60]); txt[where] = txt[where].replace(old, nw); pairs[where] += 1; done.append((num, where, nw)); old = None
assert sorted(kinds) == [1, 2, 3, 4, 5, 6] and [k for k, v in sorted(kinds.items()) if v == 'REQUIRED'] == [1, 2, 3] and pairs == {'eleventh': 10, 'tenth': 1, 'ninth': 2, 'page': 1}, (kinds, pairs)
for _, w, nw in done: assert nw in txt[w], ('a later pair has changed an earlier one', nw[:60])
# the fourteenth report's pair for a later form of the ninth
rn = X(D + 'report-reader-n.md'); o14 = 'so numbers for the corners that were found together with all the others might come near 4.'; n14 = 'so numbers for the corners that were found together with all the others might come near 4 (the tenth addendum has since made such a file: 5.9188, and by a solver\'s word no file of this depth with exact noughts goes below 5.87).'
assert ('- **Old:** `%s`' % o14) in rn and ('- **New:** `%s`' % n14) in rn and 'In `note-long-4.md`, where the sentence still stands alone:' in rn and txt['ninth'].count(o14) == 1; txt['ninth'] = txt['ninth'].replace(o14, n14)
# my own count again
ab = X(D + 'above-look.out'); assert 'box 10x12x13: 1560 cells, a seventh 222.857;' in ab and 'the best 224, which is 8/7 above a seventh' in ab and 'the best 380, which is 8/7 above a seventh' in ab and 'the best shift is at most 8/7 above a seventh; it is exactly 8/7 above in 12 cases; in 24 cases if the axes may be taken in another order' in ab
def section_of(t, phrase):
    i = t.index(phrase); hs = [(m.start(), m.group(0)) for m in re.finditer(r'(?m)^## (\d+)\. .*$', t) if m.start() < i]; return int(re.match(r'## (\d+)\.', hs[-1][1]).group(1))
ordw = {1: 'first', 2: 'second', 3: 'third', 4: 'fourth', 5: 'fifth', 6: 'sixth'}
e_item = '- Whether any box with sides of 12 or more holds more than the best shift of the tiling:'; t_item = '- Whether any box with sides of 10 or more holds more than the best shift of the tiling: nothing from below is new here. More than'; n_item = '- Whether any box with sides of 10 or more holds more than the best shift of the tiling: nothing from below is new here. (The reader tried one thing:'
ne = txt['eleventh'][:txt['eleventh'].index(e_item)]; e_ord = ordw[ne[ne.rindex('\n## '):].count('\n- ') + 1]; e_sec = section_of(txt['eleventh'], e_item)
nt = txt['tenth'][:txt['tenth'].index(t_item)]; t_ord = ordw[nt[nt.rindex('\n## '):].count('\n- ') + 1]; t_sec = section_of(txt['tenth'], t_item)
n_sec1 = section_of(txt['ninth'], 'A box with sides of 10 or more can hold more than a seventh of its cells and 1 by a shift of the tiling alone'); n_sec2 = section_of(txt['ninth'], n_item); n_sec3 = section_of(txt['ninth'], n14); assert (e_sec, t_sec) == (4, 6) and n_sec1 == 1 and n_sec2 == n_sec3
for f in ('report-reader-p.md', 'note-tenth-5.md', 'make_note_tenth_after_p.py', 'long/search-in-print-tenth.as-read-at-the-sixteenth-look.md'): assert os.path.exists(D + f), f
left_out = ['long/d3-box-1.out', 'long/d3-box-21.out', 'long/d3-box-21.highs.log', 'long/box_step_d.py']
for f in left_out: assert os.path.exists(D + f) and not os.path.exists(D + 'reader-1/eighteenth/' + f), f
close11 = ('\n*After the reading (mine; read by nobody yet).* The changes above are the reader\'s, in the reader\'s words: every Old and New pair of its report (`report-reader-r.md`) whose Old stood in this text, %d of %d; the other %d are for the ninth and the tenth addenda and for the words of the public page, where the false sentence of its first finding also stood. Three of its six findings were required: that sentence (the %s item of section %d here; it said that it was not known whether any such box holds more than a seventh of its cells and 1), the far side of the box in the argument of section 2, and "step by step" in section 3. I have made the reader\'s count again, cell by cell (`above_look.py`, `above-look.out`): 224 in the box of 10 by 12 by 13, 380 in the box of 12 by 13 by 17, 12 of the 343 cases, 24 if the axes may be taken in another order, and never more than 8/7 above a seventh. The sentences of section 3 on the two joint steps the reader could not hold against their print-outs: my set-up had left `long/d3-box-1.out`, `long/d3-box-21.out` with its log and `long/box_step_d.py` out of its folder, and with them the looks at the columns and three of the four `lift-same` print-outs that section 5 names.\n'
           % (pairs['eleventh'], sum(pairs.values()), sum(pairs.values()) - pairs['eleventh'], e_ord, e_sec))
close10 = ('\n*After the reader\'s eighteenth look, on 16 December (mine; read by nobody yet).* This form differs from `note-tenth-6.md` in one place, which is in the reader\'s words: the %s item of section %d had said that it was not known whether any box with sides of 10 or more holds more than a seventh of its cells and 1. That was wrong: a shift of the tiling alone does, and the item now says so. I have made the reader\'s count again, cell by cell (`above_look.py`, `above-look.out`). Theorem 12 does not lean on that item. Two things more, which change no sentence above. The list of section 7 and the closing paragraph name the files up to the fifteenth look; those of the sixteenth lie beside them (`report-reader-p.md`, `note-tenth-5.md`, `make_note_tenth_after_p.py`, `long/search-in-print-tenth.as-read-at-the-sixteenth-look.md`). And files of depth 3, which section 6 says were not tried, have been tried since: the eleventh addendum (`note-eleventh-3.md`).\n' % (t_ord, t_sec))
close9 = ('\n*After the reader\'s eighteenth look, on 16 December (mine; read by nobody yet).* This form differs from `note-long-4.md` in three places, each in the reader\'s words. A sentence of section %d and an item of section %d had said that it was not known whether a box with sides of 10 or more holds more than a seventh of its cells and 1. That was wrong: a shift of the tiling alone does (the reader\'s count at its eighteenth look, which I have made again, cell by cell: `above_look.py`, `above-look.out`). And the sentence of section %d that numbers found together "might come near 4" has the bracket that the reader gave at its fourteenth look for a later form of this text. No theorem here leans on any of the three places.\n' % (n_sec1, n_sec2, n_sec3))
txt['eleventh'] = txt['eleventh'].rstrip('\n') + '\n' + close11; txt['tenth'] = txt['tenth'].rstrip('\n') + '\n' + close10; txt['ninth'] = txt['ninth'].rstrip('\n') + '\n' + close9
assert 'Read by nobody yet.' not in txt['eleventh'] and txt['eleventh'].count('read by nobody yet') == 1 and 'not known whether any box' not in txt['page']
for k in dst: io.open(D + dst[k], 'w', encoding='utf-8').write(txt[k])
print('written %s: the reader\'s pairs put in: %s (findings 1 to 3 required, 4 to 6 suggested: all taken); the fourteenth report\'s pair in the ninth; a closing paragraph of mine in each of the three addenda (%d, %d and %d words); words: %s' % (', '.join(dst[k] for k in ('eleventh', 'tenth', 'ninth', 'page')), ', '.join('%s %d' % (k, pairs[k]) for k in ('eleventh', 'tenth', 'ninth', 'page')), len(close11.split()), len(close10.split()), len(close9.split()), ', '.join('%s %d' % (dst[k], len(txt[k].split())) for k in dst)))
