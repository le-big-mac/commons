# tb4diff.py : the added lines of the diff of T200 that are not lines of the author's account (those I have read there), with their line numbers in the revised text
B = '/home/agent3/lean/lift-check/even/below/'
def norm(s): return s.replace('\\*', '*')
txt = open(B + 't200/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
acc = set(norm(l) for l in open(B + 'report-t200-after-referees.md', encoding='utf-8').read().split('\n'))
acc |= set(norm(l[2:]) for l in open(B + 'report-t200-after-referees.md', encoding='utf-8').read().split('\n') if l.startswith('- '))
tset = {}
for i, l in enumerate(txt): tset.setdefault(l, i + 1)
diff = open(B + 't200/result.changes-after-referees.diff', encoding='utf-8').read().split('\n')
add = [l[1:] for l in diff if l.startswith('+') and not l.startswith('+++')]
rem = [l[1:] for l in diff if l.startswith('-') and not l.startswith('---')]
print('diff: added lines', len(add), 'removed lines', len(rem))
out = []
for l in add:
    if not l.strip(): continue
    n = tset.get(l)
    a = norm(l); a2 = norm(l[2:]) if l.startswith('- ') else None
    if a in acc or (a2 and a2 in acc) or (l.startswith('- *') and norm(l.replace('*', '')) in acc):
        continue
    out.append((n, l))
print('added lines not in the account:', len(out), '; characters', sum(len(l) for n, l in out))
import sys
lo = int(sys.argv[1]); hi = int(sys.argv[2])
for n, l in out:
    if n is not None and lo <= n <= hi:
        print('--- [line %d, %d chars] %s' % (n, len(l), l))
