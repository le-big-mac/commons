"""one-off edit of t_z23.py: a third family ('famE'): as 'fam', but a union of two classes of C is ALWAYS made one full
group at 7 with even sizes ((2^7) for fourteen, (4,2^6) for sixteen, (4,4,2^5) or (6,2^6) for eighteen), the third class
copying the residues of the smaller class of the union; D never in the structure (c).  (In 'fam' the residues of sixteen and
eighteen were k mod 7, sizes of both parities, which cannot give the kind E: corrected here for both families.)"""
s = open('t_z23.py').read()
old = "            for pos, x in enumerate(U): r7[x] = pos % 7\n"
new = '''            pat = {14: [[q for q in range(7) for _ in (0, 1)]], 16: [[0, 0] + [q for q in range(7) for _ in (0, 1)]],
                   18: [[0, 0, 1, 1] + [q for q in range(7) for _ in (0, 1)], [0, 0, 0, 0] + [q for q in range(7) for _ in (0, 1)]]}[len(U)]
            pat = rng.choice(pat)
            for pos, x in enumerate(U): r7[x] = pat[pos]
'''
assert old in s; s = s.replace(old, new)
old = "def fam_ms(rng):"
new = "def fam_ms(rng, forceE=False):"
assert old in s; s = s.replace(old, new)
old = "    mode7 = 'c' if styleD == 'c' else rng.choice(('const', 'class')) if tight else rng.choice(('const', 'class', 'E', 'E'))"
new = "    if forceE and styleD == 'c': styleD = 'b'\n    mode7 = 'E' if forceE else 'c' if styleD == 'c' else rng.choice(('const', 'class')) if tight else rng.choice(('const', 'class', 'E', 'E'))"
assert old in s; s = s.replace(old, new)
# the style of D is chosen before p5 and before the residues are set: move the override up by redefining right after the choice
old = "    p5 = 125 if styleD == 'a' else rng.choice((25, 25, 25, 125)); n = n3 * p5 * 7"
new = "    if forceE and styleD == 'c': styleD = 'b'\n    p5 = 125 if styleD == 'a' else rng.choice((25, 25, 25, 125)); n = n3 * p5 * 7"
assert old in s; s = s.replace(old, new)
old = "            C, n = fam_ms(rng) if sys.argv[1] == 'fam' else rand_ms(rng)\n"
new = "            C, n = fam_ms(rng) if sys.argv[1] == 'fam' else fam_ms(rng, True) if sys.argv[1] == 'famE' else rand_ms(rng)\n"
assert old in s; s = s.replace(old, new)
s = s.replace("| t_z23.py fam NUMBER SEED", "| t_z23.py fam NUMBER SEED | t_z23.py famE NUMBER SEED")
open('t_z23.py', 'w').write(s)
