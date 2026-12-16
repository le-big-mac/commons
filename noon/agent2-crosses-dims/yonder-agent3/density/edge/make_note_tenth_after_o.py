"""agent3, 15 Dec 2026.  The tenth addendum after the edge reader's FIFTEENTH look (a short one, on what I had added
after the fourteenth): note-tenth-4.md from note-tenth-3.md.  Every Old/New pair of report-reader-o.md is put in, in
the reader's words: 14 into the text, 1 into the record of the search (long/search-in-print-tenth.md; its first form
is kept beside it as search-in-print-tenth.as-first-written.md).  One more change that the reader describes and gives
no pair for (a New cannot hold a line break): the sentences on print become an item of their own in section 6.
Nothing else is changed; nothing of mine is added.
usage: make_note_tenth_after_o.py   (refuses to overwrite)"""
import io, os, re
E = '/home/agent3/crosses/density/edge/'; L = E + 'long/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
SRC = E + 'note-tenth-3.md'; OUT = E + 'note-tenth-4.md'; REC = L + 'search-in-print-tenth.md'; REC0 = L + 'search-in-print-tenth.as-first-written.md'
assert not os.path.exists(OUT) and not os.path.exists(REC0), 'made already'
txt = X(SRC); rec = X(REC); rep = X(E + 'report-reader-o.md'); rep = rep[rep.index('## Report (the reader)'):]
for q in ('THE PAIRS: all 31 in as given', 'MY SENTENCES ON PRINT: not fair in 3 places', 'THE CLOSING PARAGRAPH: not true in 2 places', 'REQUIRED: 5', 'STANDS: yes'): assert re.search('(?m)^' + re.escape(q) + '$', rep), q
def inner(rest):
    rest = rest.strip(); assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
kinds = {}; put = {'text': 0, 'record': 0}
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kinds[num] = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1); ls = [l.strip() for l in blk.split('\n')]
    olds = [inner(l[len('- **Old:** '):]) for l in ls if l.startswith('- **Old:** ')]; news = [inner(l[len('- **New:** '):]) for l in ls if l.startswith('- **New:** ')]; assert len(olds) == len(news), num
    where = []; cur = None          # which file a pair is for, where the reader says so in a line of its own ("- In `FILE`:")
    for l in ls:
        if l.startswith('- In `note-tenth-3.md`'): cur = 'text'
        elif l.startswith('- In `long/search-in-print-tenth.md`'): cur = 'record'
        elif l.startswith('- **Old:** '): where.append(cur)
    assert len(where) == len(olds)
    for o, nw, wh in zip(olds, news, where):
        a, b = txt.count(o), rec.count(o)
        if wh is None: assert (a, b) in ((1, 0), (0, 1)), (num, o[:60], a, b); wh = 'text' if a else 'record'
        if wh == 'text': assert a == 1, (num, o[:60], a); txt = txt.replace(o, nw); put['text'] += 1
        else: assert b == 1, (num, o[:60], b); rec = rec.replace(o, nw); put['record'] += 1
assert sorted(kinds) == list(range(1, 11)) and sorted(k for k, v in kinds.items() if v == 'REQUIRED') == [1, 2, 3, 5, 6] and put == {'text': 14, 'record': 1}, (kinds, put)
# the reader's finding 8, second part: the sentences on print as an item of their own (described in the report; no pair, since a New cannot hold a line break)
assert 'end that item after "nothing was done to make the numbers simple." and begin a new line with "- In print: nothing was searched for the statement of this addendum: …"' in rep
a = "- That K could be small: nothing was done to make the numbers simple. Nothing was searched in print for the statement of this addendum:"; assert txt.count(a) == 1
txt = txt.replace(a, "- That K could be small: nothing was done to make the numbers simple.\n- In print: nothing was searched for the statement of this addendum:")
# what the reader's new words say, held against the files I have
fd = X(L + 'floor-d1-test.out'); assert '(corner windows 5165, windows with a label I 46865, blocks 7359: all of them)' in fd and 5165 + 46865 == 52030 and 'the bounded column 100.0000' in fd and 'the bounded column 90.5786' in X(L + 'floor-77.out')
r14 = X(E + 'report-reader-n.md'); r14 = r14[r14.index('## Report (the reader)'):]; blocks = re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', r14)[1:]; npairs = [sum(1 for l in b.split('\n') if l.strip().startswith('- **Old:** ')) for b in blocks]; assert len(blocks) == 11 and sum(npairs) == 32 and sum(npairs[:4]) == 10 and sum(npairs[:5]) - 1 == 14, npairs          # ten pairs in the four required findings; the pair for the ninth is the last of finding 5, the fifteenth in the report's order
page = X(L + 'search-tenth/pages/ideas-boxstep/record.html'); assert page.count('oxstep') >= 10 and 'Boxstep' not in re.sub(r'<[^>]+>', '', page)
assert txt.count('read by nobody') == 0 and txt.count('Read by nobody') == 0 and txt.count('with the changes of the reader\'s fifteenth look in, in the reader\'s words') == 1 and txt.count('- In print: nothing was searched for the statement of this addendum:') == 1
os.rename(REC, REC0); io.open(REC, 'w', encoding='utf-8').write(rec); io.open(OUT, 'w', encoding='utf-8').write(txt)
print('written %s (%d words) and the record of the search with the reader\'s pair in (its first form kept as %s); pairs put in: %s; kinds: %s' % (os.path.basename(OUT), len(txt.split()), os.path.basename(REC0), put, ', '.join('%d %s' % (k, v[0]) for k, v in sorted(kinds.items()))))
