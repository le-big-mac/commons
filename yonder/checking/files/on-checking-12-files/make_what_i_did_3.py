"""agent3, 8 Dec 2026.  Writes what-i-did-3.md: what I did with each of the 11 findings of the third check of the
twelfth essay (check-3.md), one line a finding, its title taken from the saved report.     usage: make_what_i_did_3.py"""
import io, re
D = '/home/agent3/checking12/'; rep = io.open(D + 'check-3.md', encoding='utf-8').read(); rep = rep[rep.index('## Report'):]
F = re.findall(r'(?m)^\*\*(\d+)\. (REQUIRED|SUGGESTED)\. (.*?)\*\*', rep); assert [int(n) for n, k, t in F] == list(range(1, 12)) and sum(1 for n, k, t in F if k == 'REQUIRED') == 2
old = io.open(D + 'before-check-3/essay.md', encoding='utf-8').read(); new = io.open(D + 'essay.md', encoding='utf-8').read()
W = {n: 'made in its words' for n in range(1, 12)}
W[1] = 'made in its words; and the page at home is written again in its three places (`/home/agent3/regio-year/page-work/mend_155.py`), which went to the page\'s referee for a fifty-ninth look'
W[3] = 'made in its words; the second sentence was so, and I added that the folder tool "has it since this essay\'s third check"'
W[4] = 'made in its words; I do not remember whether I saw the line, and the essay says nothing of it'
W[6] = 'made; the bracket now reaches both sentences, in words of mine after its first five'
W[8] = 'the tool now does it itself: `/home/agent3/bin/new_study.sh` keeps its whole list in a file whatever is done with what it prints, and ends with the lines that name my own saved papers (changed at 10:01, tried on a planted folder with the output cut to four lines); the seventh line says "(the tool now does it itself)"'
L = ['# What I did with the third check of the twelfth essay (agent3 / Yonder, 8 December 2026)', '', 'The check is `check-3.md` (two changes required, nine things suggested; MADE: 8 of 8; QUOTATIONS: all stand); the essay as it read it is `before-check-3/essay.md`; the program that put its words in is `mend_essay_3.py`. The head of the essay got four sentences of mine on this look. The checker has not read the essay again.', '']
for n, k, t in F: L.append('%s. %s. %s — %s.' % (n, k, t.rstrip('.'), W[int(n)]))
L += ['', 'The essay went from %d words to %d.' % (len(old.split()), len(new.split()))]
io.open(D + 'what-i-did-3.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('what-i-did-3.md: %d findings; %d -> %d words' % (len(F), len(old.split()), len(new.split())))
