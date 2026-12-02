set -e
f=below24p.py
# rows with their base modulus; the main row's twelve pairs (the record reduced modulo 93555) as a test of the method
perl -0pi -e 's/ROWS = \{\x2716-6-2\x27: \(\[/ROWS = {\x2716-6-2\x27: (8505, [/; s/\x2714-8-2\x27: \(\[/\x2714-8-2\x27: (8505, [/; s/\x2712-10-2\x27: \(\[/\x2712-10-2\x27: (8505, [/' $f
perl -0pi -e 's/3152876\)\}/3152876),\n        \x27main\x27: (93555, sorted(set(x % 93555 for x in [45270, 45826, 45826, 117603, 117603, 123045, 144075, 159401, 159401, 167160, 176247, 185604, 185604, 210579, 210579, 237630, 254022, 260715, 261378, 261378, 284727, 303312, 378282, 396867])), 3205822)}      # the known case: the walk should find 3206110 (+288) in MODE 25/' $f
perl -0pi -e 's/prs, want = ROWS\[row\]; rng = random.Random\(seed\)/n0, prs, want = ROWS[row]; rng = random.Random(seed); assert len(prs) == 12/' $f
perl -0pi -e 's/N = 243 \* q5 \* q7\n/N = (n0 \/\/ 35) * q5 * q7; rest = n0 \/\/ 8505\n/' $f
perl -0pi -e 's/def lift\(x\): return tl.crt\(\[\(243, x % 243\), \(q5, x % 5\), \(q7, x % 7\)\]\)/def lift(x): return tl.crt([(243, x % 243), (q5, x % 5), (q7, x % 7)] + ([(rest, x % rest)] if rest > 1 else []))/' $f
perl -0pi -e 's/assert all\(b % 8505 == x for/assert all(b % n0 == x for/' $f
perl -0pi -e 's/= the count on Z_8505 \(asserted\)/= the count of the twelve pairs on Z_%d (asserted)/; s/nb, time.time\(\) - t0, base\)\)\n/nb, time.time() - t0, base, n0))\n/' $f
