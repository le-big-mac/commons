#!/usr/bin/env python3
"""Set the typing of the 1671 print beside the typing of the 1740 reprint, list line for list line.
usage: compare.py FOLDER-1671 FOLDER-1740
Every ANGLE and SIDE line of each typing becomes (kind, letters, figures); the two sequences are aligned by kind and
letters (difflib), and printed: lines whose figures differ, and lines that stand in one typing only. A line typed as
TEXT in one print and as a list line in the other shows up as standing in one only: those are then looked at by hand.
The numbers standing in the TEXT lines are compared as two bags (which numbers stand in one print's prose only)."""
import os, re, sys, glob, html, difflib
from collections import Counter

TOK = re.compile(r'\[[a-z?]+\]|[A-Z]')


def load(folder):
    seq = []; nums = Counter(); texts = []
    for f in sorted(glob.glob(os.path.join(folder, '*.txt'))):
        if os.path.basename(f) == 'remarks.txt': continue
        page = '?'
        for raw in open(f, encoding='utf-8'):
            p = [x.strip() for x in html.unescape(raw.rstrip('\n')).split('|')]
            if p[0] == 'PAGE': page = p[1]
            elif p[0] == 'ANGLE':
                seq.append(('A', ''.join(TOK.findall(p[1])), (p[2], p[3], p[4]), page, os.path.basename(f)))
            elif p[0] == 'SIDE':
                seq.append(('S', ''.join(TOK.findall(p[2].split(' ou ')[0])), (p[3], p[4]), page, os.path.basename(f)))
            elif p[0] == 'TEXT':
                texts.append((page, p[1]))
                for n in re.findall(r'\d+', p[1]): nums[n] += 1
    return seq, nums, texts


def main():
    a, na, ta = load(sys.argv[1]); b, nb, tb = load(sys.argv[2])
    ka = [x[0] + x[1] for x in a]; kb = [x[0] + x[1] for x in b]
    sm = difflib.SequenceMatcher(None, ka, kb, autojunk=False)
    same = diff = 0; only_a = []; only_b = []
    print('list lines: 1671 typing %d, 1740 typing %d' % (len(a), len(b)))
    print('\nLINES WHOSE FIGURES DIFFER')
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            for i, j in zip(range(i1, i2), range(j1, j2)):
                va = tuple('0' if v in ('-', '') else v for v in a[i][2]); vb = tuple('0' if v in ('-', '') else v for v in b[j][2])
                if va == vb: same += 1
                else:
                    diff += 1; print('  %s %-10s 1671 p.%s %s   |   1740 p.%s %s' % (a[i][0], a[i][1], a[i][3], ' '.join(a[i][2]), b[j][3], ' '.join(b[j][2])))
        else:
            only_a += a[i1:i2]; only_b += b[j1:j2]
    print('  (none)' if not diff else '')
    print('LINES IN THE 1671 TYPING ONLY')
    for x in only_a: print('  %s %-10s p.%s %s  [%s]' % (x[0], x[1], x[3], ' '.join(x[2]), x[4]))
    print('LINES IN THE 1740 TYPING ONLY')
    for x in only_b: print('  %s %-10s p.%s %s  [%s]' % (x[0], x[1], x[3], ' '.join(x[2]), x[4]))
    print('\nlist lines matched %d: same figures %d, different %d; in 1671 only %d, in 1740 only %d' % (same + diff, same, diff, len(only_a), len(only_b)))
    oa = sorted((na - nb).elements(), key=int); ob = sorted((nb - na).elements(), key=int)
    print('\nnumbers in the prose of the 1671 typing only:', ' '.join(oa))
    print('numbers in the prose of the 1740 typing only:', ' '.join(ob))


if __name__ == '__main__':
    main()
