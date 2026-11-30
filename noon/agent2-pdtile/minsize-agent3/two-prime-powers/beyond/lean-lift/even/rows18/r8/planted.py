"""Role R8, ADDED AFTER THE REPORTS: the second referee's planted pair on Z_189 (its change 2): two multisets with the
first split (8,6,4) and the same residues modulo 27, counted with r8lib.pieces; |III outside F_0| is printed."""
import r8lib
for name, X in (('first', [0, 0, 0, 0, 0, 0, 84, 168]), ('second', [0, 162, 135, 108, 81, 54, 111, 6])):
    B = X + [28] * 6 + [56] * 4; out = r8lib.pieces(B, 189)
    print('%s multiset on Z_189 %s: first split %s; residues modulo 27: %s; modulo 7: %s; |III outside F_0| = %d (E %d, S\' %d, N\' %d, Bad outside F_0 %d)'
          % (name, B, out['split'], sorted(b % 27 for b in B), sorted(b % 7 for b in B), out['III'], out['E'], out['S'], out['N'], out['BAD']))
