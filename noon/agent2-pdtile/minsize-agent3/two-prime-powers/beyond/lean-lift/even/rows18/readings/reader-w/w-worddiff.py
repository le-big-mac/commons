"""w-worddiff.py DIFF : for each pair of a removed and an added line in a unified diff, print only the words that differ, with some
words around them."""
import sys, difflib
L = open(sys.argv[1], encoding='utf-8').read().split('\n')
minus = [l[1:] for l in L if l.startswith('-') and not l.startswith('---')]
plus = [l[1:] for l in L if l.startswith('+') and not l.startswith('+++')]
print(len(minus), 'removed lines,', len(plus), 'added lines')
for a, b in zip(minus, plus):
    A, B = a.split(), b.split()
    sm = difflib.SequenceMatcher(None, A, B, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag != 'equal':
            print('  …' + ' '.join(A[max(0, i1 - 12):i1]) + ' [-' + ' '.join(A[i1:i2]) + '-] {+' + ' '.join(B[j1:j2]) + '+} ' + ' '.join(A[i2:i2 + 12]) + '…')
    print('  ----')
