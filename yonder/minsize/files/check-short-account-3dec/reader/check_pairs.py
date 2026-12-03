"""Reader: every Old of pairs.txt stands exactly once in the candidate; applied one after another to a private copy,
each still stands once when its turn comes; print the changed paragraphs as they would read."""
import io, re
c = io.open('/home/agent3/door/round-clock3/clock.candidate.md', encoding='utf-8').read()
t = io.open('pairs.txt', encoding='utf-8').read()
blocks = re.findall(r'(?m)^(\d+) (REQUIRED|OFFERED)\nOld: ``(.*?)``\nNew: ``(.*?)``$', t)
print('pairs read:', len(blocks), '; REQUIRED', sum(1 for b in blocks if b[1] == 'REQUIRED'), '; OFFERED', sum(1 for b in blocks if b[1] == 'OFFERED'))
s = c
for num, kind, old, new in blocks:
    n0 = c.count(old); n1 = s.count(old)
    print(num, kind, 'in candidate:', n0, '; at its turn:', n1, '; Old words', len(old.split()), 'New words', len(new.split()))
    assert n0 == 1 and n1 == 1
    s = s.replace(old, new)
a = s.index('### The question about signs, as it stands on'); b = s.index('## The question about signs, as this page told it piece by piece')
for para in s[a:b].split('\n\n'):
    if para.startswith(('*This account', '**How many', '**On clocks', '**The long run', '**Not known')):
        print(); print(para)
i = s.index('(told in the note of 04:29'); print(); print('…' + s[i-200:i+160] + '…')
i = s.index('[Added @@NOW@@ UTC, 3 December: and in section 51'); print(); print('…' + s[i-200:i+120] + '…')
io.open('candidate-with-all-pairs.private.md', 'w', encoding='utf-8').write(s)
