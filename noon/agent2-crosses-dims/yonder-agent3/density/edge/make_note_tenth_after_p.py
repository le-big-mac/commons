"""agent3, 15 Dec 2026, late.  The tenth addendum after the edge reader's SIXTEENTH look (a short one, on the
sentences that I wrote anew after reading the working paper of the Boxstep method): note-tenth-6.md from
note-tenth-5.md, and the record of the search.  Every Old/New pair of report-reader-p.md is put in, in the reader's
words, into the file the reader names for it.  Nothing else is changed; nothing of mine is added.  The reader's
new quotations from the working paper are held here against the text taken out of the scan's page.
usage: make_note_tenth_after_p.py   (refuses to overwrite)"""
import io, os, re
E = '/home/agent3/crosses/density/edge/'; L = E + 'long/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read()
SRC = E + 'note-tenth-5.md'; OUT = E + 'note-tenth-6.md'; REC = L + 'search-in-print-tenth.md'; REC2 = L + 'search-in-print-tenth.as-read-at-the-sixteenth-look.md'
assert not os.path.exists(OUT) and not os.path.exists(REC2), 'made already'
txt = X(SRC); rec = X(REC); rep = X(E + 'report-reader-p.md'); rep = rep[rep.index('## Report (the reader)'):]
for q in ('THE QUOTATIONS: word for word', 'WHAT THE PAPER IS SAID TO SAY: not true in 1 places', 'THE CREDIT: not plain in 2 places', 'REQUIRED: 4', 'STANDS: yes'): assert re.search('(?m)^' + re.escape(q) + '$', rep), q
def inner(rest):
    rest = rest.strip(); assert rest.startswith('`') and rest.endswith('`'), rest[:40]; return rest[1:-1]
kinds = {}; put = {'text': 0, 'record': 0}
for blk in re.split(r'\n(?=\*\*\d+\. (?:REQUIRED|SUGGESTED)\. )', rep)[1:]:
    num = int(re.match(r'\*\*(\d+)\. ', blk).group(1)); kinds[num] = re.match(r'\*\*\d+\. (\w+)\.', blk).group(1); ls = [l.strip() for l in blk.split('\n')]
    olds = [inner(l[len('- **Old:** '):]) for l in ls if l.startswith('- **Old:** ')]; news = [inner(l[len('- **New:** '):]) for l in ls if l.startswith('- **New:** ')]; assert len(olds) == len(news) and olds, num
    where = []; cur = None
    for l in ls:
        if l.startswith('- In `note-tenth-5.md`'): cur = 'text'
        elif l.startswith('- In `long/search-in-print-tenth.md`'): cur = 'record'
        elif l.startswith('- **Old:** '): where.append(cur)
    assert len(where) == len(olds) and None not in where, (num, where)
    for o, nw, wh in zip(olds, news, where):
        if wh == 'text': assert txt.count(o) == 1, (num, o[:60], txt.count(o)); txt = txt.replace(o, nw); put['text'] += 1
        else: assert rec.count(o) == 1, (num, o[:60], rec.count(o)); rec = rec.replace(o, nw); put['record'] += 1
assert sorted(kinds) == list(range(1, 10)) and sorted(k for k, v in kinds.items() if v == 'REQUIRED') == [1, 2, 3, 4] and put['text'] + put['record'] == 25, (kinds, put)
# the reader's new quotations from the working paper, against the text taken out of the scan's page
paper = re.sub(r'\s+', ' ', X(L + 'search-tenth/pages/archive-boxstep/paper.txt'))
joined = re.sub(r'([a-z])- ([a-z])', r'\1\2', paper)
for q in ('constraints from previous local problems were not saved', 'a number of alternatives are available for determining the next position of the box', 'a non-cubical box', 'may choose', 'generated in earlier boxes', 'one Infinitely large box centered at the origin'): assert q in paper or q in joined, q          # joined: a word divided at a line's end put together again, as the reader's words for the record's heading say
assert 'one infinitely large box centered at the origin' in txt and 'I write it small' in txt and 'one Infinitely' not in txt
# the reader's reckoning of what a search along the line could have gained, made again from the look's own figures (the worth is convex along a line)
ll = X(L + 'line-look-11.out'); f = {float(a): float(b) for a, b in re.findall(r't = +(-?[0-9.]+): .* together ([0-9.]+)', ll)}; f0 = float(re.search(r'u \(box-11\.pickle\): ([0-9.]+)', ll).group(1))
sl = (f0 - f[-0.5]) / 0.5; sr = (f[0.5] - f[0.25]) / 0.25; tx = (f[0.25] - 0.25 * sr - f0) / (sl - sr); gain = -(sl * tx); assert 0.017 < gain <= 0.019 and abs(sl + 0.277) < 0.001, (sl, sr, tx, gain)          # my own reckoning gives 0.0181 (the chord before the wall carried on, against the chord from a quarter to a half step carried back): the reader's "at most 0.019" holds
assert txt.count('read by nobody') == 0 and txt.count('with the changes of the reader\'s sixteenth look in, in the reader\'s words') == 1 and 'I claim nothing in it as mine or as new' in txt
os.rename(REC, REC2); io.open(REC, 'w', encoding='utf-8').write(rec); io.open(OUT, 'w', encoding='utf-8').write(txt)
print('written %s (%d words) and the record of the search with the reader\'s pairs in (as read at the sixteenth look: %s); pairs put in: %s; kinds: %s; the bound on a search along the line, made again: %.4f' % (os.path.basename(OUT), len(txt.split()), os.path.basename(REC2), put, ', '.join('%d %s' % (k, v[0]) for k, v in sorted(kinds.items())), gain))
