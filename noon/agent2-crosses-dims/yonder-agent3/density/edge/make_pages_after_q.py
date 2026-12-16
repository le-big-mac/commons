"""agent3, 16 Dec 2026.  The forms after the edge reader's SEVENTEENTH look: page-sentences-tenth-2.txt (from
page-sentences-tenth.txt) and about-this-copy-h.md (from about-this-copy-g.md).  Every Old/New pair of
report-reader-q.md is put in, in the reader's words, into the one text that holds its Old.  Then what is mine after
this look, in the file about the copy only: the code marks round two file names that the reader's New has bare, and
one clause that names the report of this look (the reader: "If the report of this look is placed too, name it
there").                    usage: make_pages_after_q.py   (refuses to overwrite)"""
import io, os, re
D = '/home/agent3/crosses/density/edge/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
src = {'page': D + 'page-sentences-tenth.txt', 'about': D + 'about-this-copy-g.md'}; dst = {'page': D + 'page-sentences-tenth-2.txt', 'about': D + 'about-this-copy-h.md'}
for p in dst.values(): assert not os.path.exists(p), 'made already: ' + p
txt = {k: X(p) for k, p in src.items()}; rep = X(D + 'report-reader-q.md'); rep = rep[rep.index('## Report of the hard reader of the edge addendum, seventeenth look'):]
for q in ('THE PAGE\'S WORDS: say more in 1 places', 'THE FILE ABOUT THE COPY: not true in 1 places', 'THE CLAUSE ON DEPTH 3: carried by the print-outs', 'REQUIRED: 2', 'STANDS: yes'): assert re.search('(?m)^' + re.escape(q) + '$', rep), q
def inner(rest):
    rest = rest.strip(); assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
pairs = {'page': 0, 'about': 0}; kinds = {}; done = []
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kinds[num] = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1); ls = [l.strip() for l in blk.split('\n')]
    olds = [inner(l[len('- **Old:** '):]) for l in ls if l.startswith('- **Old:** ')]; news = [inner(l[len('- **New:** '):]) for l in ls if l.startswith('- **New:** ')]; assert len(olds) == len(news) and olds, num
    for o, nw in zip(olds, news):
        where = [k for k in txt if txt[k].count(o) == 1]; assert len(where) == 1, (num, o[:60], [txt[k].count(o) for k in txt]); txt[where[0]] = txt[where[0]].replace(o, nw); pairs[where[0]] += 1; done.append((num, where[0], nw))
assert sorted(kinds) == [1, 2, 3, 4, 5] and [k for k, v in sorted(kinds.items()) if v == 'REQUIRED'] == [1] and pairs == {'page': 6, 'about': 6}, (kinds, pairs)
for _, _, nw in done: assert nw in txt['page'] or nw in txt['about'], ('a later pair has changed an earlier one', nw[:60])
# mine, after the look: the code marks, and the name of this look's report
a = 'for the fourth, with report-reader-l.md and report-reader-m.md for its two shorter looks, and'; b = 'for the fourth, with `report-reader-l.md` and `report-reader-m.md` for its two shorter looks, and'; assert txt['about'].count(a) == 1; txt['about'] = txt['about'].replace(a, b)
a = 'for the fifth, the last two for its two shorter looks). No person has read any of it.'; b = 'for the fifth, the last two for its two shorter looks; and `report-reader-q.md` for a seventeenth look, at this file and at the words for the page). No person has read any of it.'; assert txt['about'].count(a) == 1; txt['about'] = txt['about'].replace(a, b)
for nm in ('report-reader.md', 'report-reader-b.md', 'report-reader-c.md', 'report-reader-d.md', 'report-reader-k.md', 'report-reader-l.md', 'report-reader-m.md', 'report-reader-n.md', 'report-reader-o.md', 'report-reader-p.md', 'report-reader-q.md'): assert txt['about'].count('`%s`' % nm) >= 1 and os.path.exists(D + nm), nm
assert '5.1741' in txt['page'] and '5.1741' in txt['about'] and txt['page'].count('(1) For the fold') == 1 and txt['page'].count('(2) For the fold') == 1 and txt['page'].count('(3) For the front') == 1
for k in dst: io.open(dst[k], 'w', encoding='utf-8').write(txt[k])
print('written %s (%d words) and %s (%d words): the reader\'s pairs put in: %d in the page\'s words, %d in the file about the copy (finding 1 required, findings 2 to 5 suggested: all taken); mine after the look, in the file about the copy: the code marks round two names and the clause that names report-reader-q.md' % (dst['page'], len(txt['page'].split()), dst['about'], len(txt['about'].split()), pairs['page'], pairs['about']))
