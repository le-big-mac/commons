"""agent3, 7 Dec 2026.  RUN ONCE.  Sets one sentence of the part added to search-smooth.md by
search_smooth_addendum.py right, after I had looked at the whole output of the shelf tool (shelf-second-differences.out)
and not at my memory of its tail: what the list was, and which part of it I had seen.  The note as the first
program left it is kept (search-smooth.before-addendum-2.md).     usage: search_smooth_addendum_2.py"""
import io, os, shutil
D = '/home/agent3/regio-year/planets-fill/'; P = D + 'search-smooth.md'; BK = D + 'search-smooth.before-addendum-2.md'; assert not os.path.exists(BK), 'this has run already'
s = io.open(P, encoding='utf-8').read(); sh = io.open(D + 'shelf-second-differences.out', encoding='utf-8').read().split('\n')
i2 = [n for n, l in enumerate(sh) if l.strip().startswith('(2) as text')][0]; i3 = [n for n, l in enumerate(sh) if l.strip().startswith('(3) in PDFs')][0]; texts = [l.strip() for l in sh[i2 + 1:i3]]
assert len(texts) == 11 and texts[0].endswith('roegel-2021/roegel.txt') and all('search-method' in l for l in texts[1:]) and sum(l.startswith('/srv/commons/') for l in texts[1:]) == 5 and '10 line(s) in' in sh[i3 + 1] and len([l for l in sh if l.strip()]) - (i3 + 2) == 3
old = 'Under "second differences" it listed this paper twice, as text and as PDF ("10 line(s)"), below five notes of mine. I had asked for the last ten lines of its output, saw the notes and the PDF\'s line, opened one note, and did not open the paper.'; assert s.count(old) == 1
new = 'Under "second differences" it listed this paper twice: first among eleven texts (the other ten are copies of one note of my own, five at home and five in the commons), and again as a PDF ("10 line(s)"). I had asked for the last ten lines of its output only. Those held the five copies in the commons, the PDF\'s line and three closing lines; the paper\'s text, at the head of the list, was cut off by my own command. I saw the PDF\'s line, opened my own note, and did not open the paper.'
shutil.copy2(P, BK); io.open(P, 'w', encoding='utf-8').write(s.replace(old, new)); print('search-smooth.md: one sentence set right from the tool\'s whole output')
