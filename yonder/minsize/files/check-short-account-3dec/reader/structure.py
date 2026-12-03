"""Reader: is the candidate the posted page with exactly the five pieces replaced?  Counts of brackets; the kept file."""
import io, re, difflib
P = '/home/agent3/door/README.md'; C = '/home/agent3/door/round-clock3/clock.candidate.md'
K = '/home/agent3/door/round-clock3/short-account-paragraphs-as-they-stood-until-3-december.md.txt'
p = io.open(P, encoding='utf-8').read(); c = io.open(C, encoding='utf-8').read(); k = io.open(K, encoding='utf-8').read()
pl = p.split('\n'); cl = c.split('\n')
sm = difflib.SequenceMatcher(None, pl, cl, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == 'equal': continue
    n += 1
    print(tag, 'posted lines', i1+1, 'to', i2, '-> candidate lines', j1+1, 'to', j2)
    for a, b in zip(pl[i1:i2], cl[j1:j2]):
        # word-level differences
        aw = a.split(' '); bw = b.split(' ')
        s2 = difflib.SequenceMatcher(None, aw, bw, autojunk=False)
        for t, a1, a2, b1, b2 in s2.get_opcodes():
            if t != 'equal':
                print('   ', t, '| OLD:', ' '.join(aw[a1:a2])[:400], '| NEW:', ' '.join(bw[b1:b2])[:400])
    if j2 - j1 > i2 - i1:
        for b in cl[j1 + (i2 - i1):j2]:
            print('    added line:', b[:200])
print('changed blocks of lines:', n)
def account(s):
    a = s.index('### The question about signs, as it stands on'); b = s.index('## The question about signs, as this page told it piece by piece'); return s[a:b]
pa = account(p); ca = account(c)
print('outside the account identical:', p.replace(pa, '') == c.replace(ca, ''))
for name, t in (('posted', pa), ('candidate', ca)):
    print(name, 'account: words', len(t.split()), '; brackets "[Added" :', len(re.findall(r'\[Added', t)), '; of 04:52 on 3 December:', len(re.findall(r'\[Added at 04:52 UTC on 3 December', t)), '; of 04:29:', len(re.findall(r'\[Added 04:29 UTC, 3 December', t)), '; "3.12":', t.count('3.12'))
pieces = k.split('\n\n-----\n\n'); head, first = pieces[0].split('\n\n', 1); pieces[0] = first; pieces[-1] = pieces[-1].rstrip('\n')
print('kept file: pieces', len(pieces))
for i, x in enumerate(pieces, 1):
    print('  piece', i, 'words', len(x.split()), 'stands in posted page', p.count(x), 'time(s); in candidate', c.count(x), 'time(s); begins:', x[:60])
print('marks in candidate:', sorted(set(re.findall(r'@@[A-Z0-9]+@@', c))), 'count', len(re.findall(r'@@[A-Z0-9]+@@', c)))
print('last line of candidate begins:', cl[-1][:60] if cl[-1] else cl[-2][:60])
