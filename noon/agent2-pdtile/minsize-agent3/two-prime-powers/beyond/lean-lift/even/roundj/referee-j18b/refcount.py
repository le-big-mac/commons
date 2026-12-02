# Referee's own exact counter of bad signings, written from the definition; not from the author's code.
#
# Definition: a signing eps of a multiset B of Z_n (n odd) is bad at d (d | n) if
#   P(zeta) = sum_b eps_b zeta^b = 0 at the primitive d-th roots zeta; bad if bad at some d | n.
#
# Exact criterion used here (integers only, no cyclotomic polynomial, no division):
#   let Q_d(x) = prod_{p prime, p | d} (1 - x^(d/p)).  In Z[x]/(x^d - 1):
#   P * Q_d = 0   <=>   P(w) Q_d(w) = 0 for every d-th root of unity w  (x^d - 1 is squarefree)
#   and Q_d(w) = 0 exactly when the order of w is a proper divisor of d (then it divides some d/p),
#   so  P * Q_d = 0 in Z[x]/(x^d - 1)  <=>  P vanishes at all primitive d-th roots.
# So each element b gives the integer vector w_b = x^(b mod d) * Q_d in Z^d (entries 0, +1, -1 summed),
# and eps is bad at d iff sum_b eps_b w_b = 0 in Z^d.
# All 2^m signings: two halves; the half sums are compared as exact integer vectors (bytes of int16).
import sys, json, re
import numpy as np


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def prime_divisors(d):
    out = []
    p = 2
    while d > 1:
        if d % p == 0:
            out.append(p)
            while d % p == 0:
                d //= p
        p += 1
    return out


def qvec(d):
    # coefficients of Q_d modulo x^d - 1, as a python list of ints of length d
    v = [0] * d
    v[0] = 1
    for p in prime_divisors(d):
        s = d // p
        w = v[:]
        for i in range(d):
            if v[i]:
                w[(i + s) % d] -= v[i]
        v = w
    return v


def half_sums(vecs):
    # vecs: k x d int array; returns 2^k x d array of sum_b eps_b vecs[b], eps_b = +1 if bit b of the index is 0
    k, d = vecs.shape
    out = np.zeros((1, d), dtype=np.int16)
    for b in range(k):
        out = np.concatenate([out + vecs[b], out - vecs[b]], axis=0)   # index bit (k-1-b)... order fixed below
    return out


def signs_of_half(k):
    # the signs in the same order as half_sums builds them
    out = np.zeros((1, 0), dtype=np.int8)
    for b in range(k):
        plus = np.concatenate([out, np.ones((out.shape[0], 1), dtype=np.int8)], axis=1)
        minus = np.concatenate([out, -np.ones((out.shape[0], 1), dtype=np.int8)], axis=1)
        out = np.concatenate([plus, minus], axis=0)
    return out


def first_split(B, n):
    # the sizes of the classes modulo 3^j for the least j (3^j | n) at which B meets more than one class;
    # (m) if there is no such j
    j = 1
    while n % (3 ** j) == 0:
        sizes = {}
        for b in B:
            sizes[b % (3 ** j)] = sizes.get(b % (3 ** j), 0) + 1
        if len(sizes) > 1:
            return tuple(sorted(sizes.values(), reverse=True)), j
        j += 1
    return (len(B),), None


def count(B, n):
    m = len(B)
    assert n % 2 == 1
    assert all(isinstance(b, int) and 0 <= b < n for b in B)
    k1 = m // 2
    k2 = m - k1
    B1, B2 = B[:k1], B[k1:]
    s1 = signs_of_half(k1)
    s2 = signs_of_half(k2)
    bad = np.zeros((1 << k1, 1 << k2), dtype=bool)
    per = {}
    for d in divisors(n):
        q = qvec(d)
        assert sum(q) == (1 if d == 1 else 0)
        qa = np.array(q, dtype=np.int16)
        W = np.stack([np.roll(qa, b % d) for b in B]).astype(np.int16)   # x^(b mod d) * Q_d
        assert int(np.abs(W).max()) * m < 2 ** 15
        A = half_sums(W[:k1])
        C = half_sums(W[k1:])
        # check of the order of the half sums against the signs
        assert np.array_equal(A, (s1.astype(np.int32) @ W[:k1].astype(np.int32)).astype(np.int16))
        assert np.array_equal(C, (s2.astype(np.int32) @ W[k1:].astype(np.int32)).astype(np.int16))
        table = {}
        for i in range(A.shape[0]):
            table.setdefault(A[i].tobytes(), []).append(i)
        here = np.zeros_like(bad)
        negC = (-C).astype(np.int16)
        for j in range(C.shape[0]):
            hit = table.get(negC[j].tobytes())
            if hit:
                here[hit, j] = True
        per[d] = int(here.sum())
        bad |= here
    sums = s1.sum(axis=1).astype(np.int32)[:, None] + s2.sum(axis=1).astype(np.int32)[None, :]
    zero = (sums == 0)
    return {"bad": int(bad.sum()), "sum0": int(zero.sum()), "outside": int((bad & ~zero).sum()),
            "sum0_not_bad": int((zero & ~bad).sum()), "per": per, "signings": int(bad.size)}


def cut_box(path):
    # the multiset of the box of role J18, cut from the common brief
    text = open(path, encoding="utf-8").read()
    one = " ".join(text.split())
    hits = re.findall(r"\*\*Eighteen elements \(roles T18, R14a, R10, R8\)\.\*\* Every multiset of eighteen elements on every odd modulus has at most (\d+) bad signings of (\d+), and \[([0-9, ]+)\] on Z_(\d+) has (\d+)", one)
    assert len(hits) == 1, len(hits)
    bound, total, lst, n, has = hits[0]
    B = [int(t) for t in lst.split(",")]
    return B, int(n), int(bound), int(total), int(has)


if __name__ == "__main__":
    if sys.argv[1] == "box":
        B, n, bound, total, has = cut_box(sys.argv[2])
        print("cut from the brief: m =", len(B), " n =", n, " the box's bound:", bound, " of", total, " 'has':", has)
        print("B =", B)
        r = count(B, n)
        fs, j = first_split(B, n)
        print("signings counted:", r["signings"], " = 2^m:", r["signings"] == 2 ** len(B))
        print("first split from the definition:", fs, " at level j =", j)
        print("bad signings:", r["bad"], " of sum 0:", r["sum0"], " outside sum 0:", r["outside"], " of sum 0 and not bad (must be 0):", r["sum0_not_bad"])
        print("divisors of n:", len(divisors(n)), divisors(n))
        print("bad at d, every divisor:", r["per"])
        assert r["signings"] == total == 2 ** len(B)
        assert r["bad"] == has == bound, (r["bad"], has, bound)
        assert r["sum0"] == 48620 and r["outside"] == 8984 and r["sum0_not_bad"] == 0
        assert fs == (6, 6, 6)
        assert r["bad"] * 65536 == 14401 * r["signings"]
        print("RESULT refcount box: 57604 bad, 48620 of sum 0, 8984 outside, first split (6,6,6): ASSERTED")
        json.dump({"B": B, "n": n, "res": r, "fs": fs, "level": j}, open("refcount-box.json", "w"))
    else:
        data = json.load(open(sys.argv[2]))
        out = []
        for item in data:
            r = count(item["B"], item["n"])
            fs, j = first_split(item["B"], item["n"])
            print(item["name"], "| n =", item["n"], "| m =", len(item["B"]), "| first split", fs, "level", j,
                  "| bad", r["bad"], "sum0", r["sum0"], "outside", r["outside"])
            print("   per divisor:", {d: c for d, c in r["per"].items() if c})
            out.append({"name": item["name"], "B": item["B"], "n": item["n"], "res": r, "fs": fs, "level": j})
        json.dump(out, open(sys.argv[3], "w"))
        print("RESULT refcount list:", len(out), "multisets counted")
