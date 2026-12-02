"""Z20 (last replacements): referee z20a's two multisets on Z_99225 = Z_(3^4 * 5^2 * 7^2) (its lift49.out), counted with my
counter: each misses classes modulo 7 (the first lies in one class modulo 7, the second in two) and has |Z(C)| = 31850,
with two signings of the least witness divisor 147 = 3 * 49.  The values were written here from the report before the run."""
import zcnt
S = zcnt.Signings(20)
def cl(C, q): return sorted([sum(1 for x in C if x % q == r) for r in range(q) if any(y % q == r for y in C)], reverse=True)
for name, C in (('shape (A) at l = 2: Fact 8 (a) with its residues modulo 7 one level up', [672, 6153, 6153, 7679, 7679, 28042, 30205, 30352, 38710, 38857, 42329, 42329, 61670, 68145, 75565, 86478, 86478, 90412, 92575, 93422]),
                ('shape (B) at l = 2', [2297, 9955, 13070, 13867, 15603, 20328, 32782, 35875, 42329, 50204, 51297, 52885, 55987, 56778, 66802, 68145, 72303, 83665, 84854, 92729])):
    r = zcnt.analyse(C, 99225, S)
    live1 = len(set(x % 7 for x in C)) == 7
    print('%s: %s on Z_99225; classes modulo 3: %s; modulo 5: %s; modulo 7: %s (of 7; level 1 of 7 live: %s); modulo 49: %s; |Z(C)| = %d; by the least witness divisor: %s; |N\'(C)| = %d'
          % (name, sorted(C), cl(C, 3), cl(C, 5), cl(C, 7), live1, cl(C, 49), r['Z'], r['firstwit'], r['Np']), flush=True)
    assert r['Z'] == 31850 and r['firstwit'].get(147) == 2 and not live1 and len(set(x % 5 for x in C)) == 4
