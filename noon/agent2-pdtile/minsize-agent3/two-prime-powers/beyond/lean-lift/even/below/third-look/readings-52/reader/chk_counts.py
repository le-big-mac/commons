"""Reader of section 52: counts of my own.  (1) '+' lines and their words in each sentence diff; (2) minutes from the
time files; (3) every stretch between double quotation marks of the section draft looked up in the nine reports
(white space flattened; bold marks and HTML entities kept apart as a second try); (4) sums of the ninth report's
table by size."""
import io, re, os
T = '/home/agent3/lean/lift-check/even/below/third-look/'
S = '/home/agent3/pq2/rule-drafts/round-sec52/'
def rd(p): return io.open(p, encoding='utf-8').read()
def flat(s): return re.sub(r'\s+', ' ', s).strip()
roles = ['r', 'sa', 't200', 'n1', 'l1', 'l2a', 'l2b', 'e']
print('== 1. diff files: lines with + (not +++), words in them; lines with - (not ---)')
tw = 0; ts = 0
for d in roles:
    L = rd(T + 'changes-%s.sentences.diff' % d).split('\n')
    add = [l for l in L if l.startswith('+') and not l.startswith('+++')]
    rem = [l for l in L if l.startswith('-') and not l.startswith('---')]
    w = sum(len(l.split()) for l in add)
    # words without the leading '+' sign glued to the first word: the same count, since '+' is glued; count also with '+' stripped
    w2 = sum(len(l[1:].split()) for l in add)
    empty = sum(1 for l in add if not l[1:].strip())
    tw += w; ts += len(add)
    print('%-5s plus-lines %4d  words %5d  (with the + cut off: %5d; empty plus-lines %d)  minus-lines %4d' % (d, len(add), w, w2, empty, len(rem)))
print('sum of words', tw, ' sum of plus-lines', ts)
print('== 2. minutes')
def mins(x, y): return (int(y[:2]) * 60 + int(y[3:5])) - (int(x[:2]) * 60 + int(x[3:5]))
t0 = rd(T + 'launch-time-third-look.txt').strip()
for d in roles + ['r4']:
    y = rd(T + 'return-time-%s.txt' % d).strip()
    print('%-5s launch %s back %s minutes %d' % (d, t0, y, mins(t0, y)))
print('== 3. quotations of the section draft')
rep = {d: flat(rd(T + 'report-third-look-%s.md' % d)) for d in roles}
rep['r4'] = flat(rd(T + 'report-full-look-r4.md'))
body = {}
for d in rep:
    t = rep[d]; i = t.find('## Report (the referee)'); assert i > 0; body[d] = t[i:]
def norm2(s): return s.replace('**', '').replace('&#124;', '|')
sec = rd(S + 'section-52.draft.md')
paras = sec.split('\n\n')
for k, para in enumerate(paras):
    # outer quotations: greedy pairing is unsafe with nested marks; try every pair of quote positions that gives a stretch of 20+ characters found in a report
    pos = [m.start() for m in re.finditer('"', para)]
    found = []
    i = 0
    while i < len(pos):
        best = None
        for j in range(len(pos) - 1, i, -1):
            s = para[pos[i] + 1:pos[j]]
            if len(s) < 12: continue
            hits = [d for d in body if flat(s) in body[d]]
            hits2 = [d for d in body if flat(s) in norm2(body[d])]
            if hits or hits2:
                best = (j, s, hits, hits2); break
        if best:
            j, s, hits, hits2 = best
            cnt = {d: norm2(body[d]).count(flat(s)) for d in hits2}
            found.append((s, hits, hits2, cnt)); i = j + 1
        else:
            i += 1
    for s, hits, hits2, cnt in found:
        print('para %d: [%s%s] exact in %s; with bold marks out in %s; places %s' % (k, s[:70], '...' if len(s) > 70 else '', hits, hits2, cnt))
print('== 4. the ninth report: multisets by size')
t = rd(T + 'report-full-look-r4.md')
m = re.search(r'\| elements \|(.+?)\|\n\|[-|]+\|\n\| multisets \|(.+?)\|\n', t)
sizes = [int(x) for x in m.group(1).split('|')]; nums = [int(x) for x in m.group(2).split('|')]
print(list(zip(sizes, nums)), 'sum', sum(nums))
print('of 2 or 4 elements:', sum(n for s, n in zip(sizes, nums) if s <= 4), ' share %.3f' % (sum(n for s, n in zip(sizes, nums) if s <= 4) / sum(nums)))
print('of at most 10 elements:', sum(n for s, n in zip(sizes, nums) if s <= 10), ' share %.3f' % (sum(n for s, n in zip(sizes, nums) if s <= 10) / sum(nums)))
print('of 18, 20, 22 elements:', [n for s, n in zip(sizes, nums) if s >= 18], sum(n for s, n in zip(sizes, nums) if s >= 18))
kinds = re.findall(r'\n\| (\(m\)|\(m − 1, 1\)|two even|two odd|three even|\(a, c, 1\)|\(m − 2, 1, 1\)|one even and two odd, each of three or more) \| (\d+) \|', t)
print('kinds of first split:', kinds, 'sum', sum(int(n) for _, n in kinds))
print('== 5. words of my texts')
for f in ['section-52.draft.md', 'pieces52.md', 'index-line52.txt', 'owner-note52.txt']:
    print(f, len(rd(S + f).split()))
