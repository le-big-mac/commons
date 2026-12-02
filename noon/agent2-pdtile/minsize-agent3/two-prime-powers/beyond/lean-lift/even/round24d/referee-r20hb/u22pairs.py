"""How many jobs has the author's family u22 (sptest5.py): pairs of two elements of U22's named A in one class modulo 5, three ways each."""
import re
SRC = '/home/agent3/lean/lift-check/even/round24b/u22/named-100.out'
line = [x for x in open(SRC) if x.startswith('kind 17 at the second level of 5')]; assert len(line) == 1
A = [int(x) for x in re.search(r'A = \[([0-9, ]+)\] on Z_2975', line[0]).group(1).split(',')]
pairs = [(x, y) for x in range(22) for y in range(x + 1, 22) if A[x] % 5 == A[y] % 5]
sizes = sorted([sum(1 for a in A if a % 5 == r) for r in range(5)], reverse=True)
two = [(x, y) for (x, y) in pairs if sum(1 for a in A if a % 5 == A[x] % 5) == 2]
out = open('/home/agent3/lean/lift-check/even/round24d/r20h/post-u22.out').read()
done = sorted(set((int(a), int(b)) for a, b in re.findall(r'P = elements (\d+), (\d+)', out)))
print('classes modulo 5 of the A: %s; pairs inside one class: %d; jobs (three ways each): %d; lines of the run: %d; pairs reached: %d; the last pair reached: %s' % (sizes, len(pairs), 3 * len(pairs), len(re.findall(r'^u22-\d+ ', out, re.M)), len(done), done[-1]))
print('pairs that are a whole class of two: %s; reached: %s' % (two, [p for p in two if p in done]))
print('pairs not reached: %d, among them inside a class of four: %d' % (len([p for p in pairs if p not in done]), len([p for p in pairs if p not in done and sum(1 for a in A if a % 5 == A[p[0]] % 5) == 4])))
