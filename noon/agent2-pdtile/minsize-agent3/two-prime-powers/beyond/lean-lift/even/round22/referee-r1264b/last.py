"""Referee: pieces of single multisets given on the command line as  n b1,b2,...  (each element as listed)."""
import sys
import row22
args = sys.argv[1:]
for k in range(0, len(args), 2):
    n = int(args[k]); B = [int(x) for x in args[k + 1].split(',')]
    r = row22.analyse(B, n, want_hist=True)
    print('   modulo 5:', sorted([sum(1 for b in B if b % 5 == c) for c in range(5)], reverse=True), 'modulo 7:', sorted([sum(1 for b in B if b % 7 == c) for c in range(7)], reverse=True))
