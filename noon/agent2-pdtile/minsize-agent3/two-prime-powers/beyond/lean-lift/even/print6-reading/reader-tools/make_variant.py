# usage: python3 -I make_variant.py /path/to/derive_check.py out.py
# Writes a variant of the search's check script (which reads no download) with three additions of the reader's:
#  - EQUALITY A(O) == union of the prime sets of the r(U) (the search tests containment only);
#  - the number of components seen and of sets with two or more components;
#  - the number of DISTINCT pairs (g, O) among the draws.
import sys
src = open(sys.argv[1]).read()
def rep(old, new):
    global src
    assert src.count(old) == 1, old
    src = src.replace(old, new)
rep("            okc = A <= union_primes\n",
    "            okc = A <= union_primes\n"
    "            oke = (A == union_primes)\n"
    "            neq += (0 if oke else 1)\n"
    "            seen.add((g, tuple(O)))\n"
    "            if len(rel) >= 2: seen_multi.add((g, tuple(O)))\n"
    "            if rank == 1 + sum(p - 2 for p in A) and A: seen_tight.add((g, tuple(O)))\n")
rep("    multi = 0\n", "    multi = 0\n    neq = 0\n    ncomp = 0\n    nmulticomp = 0\n    seen = set()\n    seen_multi = set()\n    seen_tight = set()\n")
rep("            coloops = inrel.count(False)\n",
    "            coloops = inrel.count(False)\n"
    "            ncomp += len(comps)\n"
    "            nmulticomp += (1 if len(comps) >= 2 else 0)\n")
rep('    print("sets tested:"',
    '    print("variant: draws with A(O) != union of primes of r(U):", neq, "| components seen:", ncomp, "| draws with two or more components:", nmulticomp)\n'
    '    print("variant: distinct (g, O) among the draws:", len(seen), "| distinct with two or more independent relations:", len(seen_multi), "| distinct where (R) is attained with A nonempty:", len(seen_tight))\n'
    '    for gg in (15, 21, 35, 105): print("variant: distinct for g =", gg, ":", sum(1 for x in seen if x[0] == gg))\n'
    '    print("sets tested:"')
open(sys.argv[2], "w").write(src)
