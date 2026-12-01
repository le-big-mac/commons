"""agent3, 1 December 2026.  After the search for twenty-four elements: the best multiset of each run (its END line),
its first split and its classes modulo 5, 7 (and 11, 25 where the modulus has them), the number of different values,
and an exact recount of each by the counter of section 37's reader of the numbers (exactn.count).
usage: after_search24.py s24-a.out [s24-b.out ...]"""
import re, sys, time, collections
sys.path.insert(0, '/home/agent3/pq2/rule-drafts/round-sec37/reader-n')
import exactn
def classes(B, q):
    c = collections.Counter(b % q for b in B); return tuple(sorted(c.values(), reverse=True))
def tree3(B, n):
    """the sizes of the classes modulo 3^j, level by level, as nested lists"""
    a = 0
    while n % 3 ** (a + 1) == 0: a += 1
    out = []
    for j in range(1, a + 1):
        c = collections.Counter(b % 3 ** j for b in B); out.append(sorted(c.values(), reverse=True))
    return out
rows = []
for f in sys.argv[1:]:
    t = open(f).read(); h = re.search(r'modulus (\d+) = (\[.*?\])  divisors', t); e = re.search(r'END best \(upper bound mod P\) (\d+)  first split (\(.*?\))  multiset (\[.*?\])', t)
    st = re.search(r'seed (\d+)  start (\S+)  hold (.*?)  temp', t); cm = re.search(r'counts made (\d+)', t)
    if not (h and e): print(f, ': not ended'); continue
    n = int(h.group(1)); B = eval(e.group(3)); c = int(e.group(1))
    t0 = time.time(); tot, first, bad = exactn.count(sorted(B), n)
    rows.append((tot, f, n))
    print('%s  Z_%d (%s), start %s, hold %s, counts made %s' % (f, n, h.group(2), st.group(2), st.group(3), cm.group(1) if cm else '?'))
    print('   best of the search %d; EXACT %d (%s); first split %s; %d different values; classes modulo 5: %s, 7: %s%s%s' % (c, tot, 'EQUAL' if tot == c else 'DIFFERENT', e.group(2), len(set(B)), classes(B, 5), classes(B, 7), (', 11: %s' % (classes(B, 11),)) if n % 11 == 0 else '', (', 25: %s' % (classes(B, 25),)) if n % 25 == 0 else ''))
    print('   classes modulo 3, 9, 27, …: %s' % tree3(B, n))
    print('   first bad at the divisor: %s  (%d s)' % (', '.join('%d: %d' % kv for kv in sorted(first.items())), time.time() - t0))
    print('   %s' % sorted(B), flush=True)
rows.sort(reverse=True)
print('best exact counts, by run:', [(c, f, n) for c, f, n in rows])
