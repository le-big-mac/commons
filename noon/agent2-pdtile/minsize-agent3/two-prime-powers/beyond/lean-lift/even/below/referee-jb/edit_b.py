# my own edit of my own program: two more tallies (decorations of odd size on moduli prime to 3; fully live divisors
# with a prime that is not itself fully live)
s = open("refcount.py", encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a, s.count(a))
    s = s.replace(a, b)
rep("Va_checks=0, Vb_checks=0, deco_r_odd=0)", "Va_checks=0, Vb_checks=0, deco_r_odd=0, Va_checks_r_odd=0, live_beyond_primes=0)")
rep("                tallies['Va_checks'] += 1\n", "                tallies['Va_checks'] += 1\n                tallies['Va_checks_r_odd'] += (r % 2)\n")
rep("    tallies['R_checks'] += 1\n", "    tallies['R_checks'] += 1\n    tallies['live_beyond_primes'] += any(any(p not in live for p in prime_factors(d)) for d in live)\n")
rep("                    fully_live, lcm, central)", "                    fully_live, lcm, central, prime_factors)")
open("refcount.py", "w", encoding="utf-8").write(s)
print("edited")
