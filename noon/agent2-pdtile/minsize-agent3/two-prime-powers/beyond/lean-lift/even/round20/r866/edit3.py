s = open('caseiv.py').read()
old = "worst = {}; n = 0; seen = set()\n"
i = s.index(old)
head, body = s[:i], s[i:]
body = "def main():\n" + "".join("    " + l + "\n" if l else "\n" for l in body.split("\n")[:-1])
body = body.replace("            seen.add(canon)\n", "            seen.add(canon)\n")
tail = '''def all_triples():
    """every (kX, kY, kZ) of case (IV), up to the order of the five classes"""
    seen = set()
    for pi in P:
        for pi2 in P:
            for kX in vecs(8, tuple(min(a, b) for a, b in zip(pi, pi2))):
                kY = tuple(a - b for a, b in zip(pi, kX)); kZ = tuple(a - b for a, b in zip(pi2, kX))
                seen.add(min(tuple(zip(*[(kX[c], kY[c], kZ[c]) for c in p])) for p in itertools.permutations(range(5))))
    return sorted(seen)
def TXbound(kX, kY, kZ): return FF(kX, kY, kZ) + FC(kX, kY, kZ) + FC(kX, kZ, kY) + 2
if __name__ == '__main__': main()
'''
open('caseiv.py', 'w').write(head + body + tail)
