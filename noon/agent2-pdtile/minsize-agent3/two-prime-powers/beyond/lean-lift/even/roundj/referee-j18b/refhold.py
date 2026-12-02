# Holds the author's counter (roundj/j18/count18.py, loaded by path, not changed) against the referee's
# counter (refcount.py) on further multisets that are not among the author's fourteen; and a third way,
# the literal definition in floating point (every n-th root of unity, every signing), with the gap told.
import sys, json, importlib.util
import random as rnd
import numpy as np
import refcount

AUTH = "/home/agent3/lean/lift-check/even/roundj/j18/count18.py"
spec = importlib.util.spec_from_file_location("author_count18", AUTH)
auth = importlib.util.module_from_spec(spec)
spec.loader.exec_module(auth)


def float_count(B, n, chunk=2048):
    m = len(B)
    k = np.arange(n)
    Z = np.exp(2j * np.pi * (np.array(B)[:, None] * k[None, :] % n) / n)       # m x n
    idx = np.arange(1 << m, dtype=np.int64)
    nbad = 0
    nbad_out = 0
    largest_zero = 0.0
    smallest_nonzero = 1e9
    for s in range(0, 1 << m, chunk):
        ii = idx[s:s + chunk]
        eps = (1 - 2 * ((ii[:, None] >> np.arange(m)[None, :]) & 1)).astype(np.float64)
        S = np.abs(eps @ Z)                                                      # chunk x n
        isz = S < 1e-7
        if isz.any():
            largest_zero = max(largest_zero, float(S[isz].max()))
        if (~isz).any():
            smallest_nonzero = min(smallest_nonzero, float(S[~isz].min()))
        b = isz.any(axis=1)
        nbad += int(b.sum())
        nbad_out += int((b & (eps.sum(axis=1) != 0)).sum())
    return nbad, nbad_out, largest_zero, smallest_nonzero


def further():
    out = []
    box = json.load(open("refcount-box.json"))["B"]
    n = 2835
    # F1: the box's multiset with two pairs broken (one element moved by 567 = n/5, one by 405 = n/7)
    B = box[:]
    B[1] = (B[1] + 567) % n
    B[17] = (B[17] + 405) % n
    out.append({"name": "F1 the box's multiset, two pairs broken", "B": sorted(B), "n": n})
    # F2: eighteen elements of Z_4725 = 27*25*7, seeded, few values in each coordinate
    r = rnd.Random(20261202)
    n2 = 4725
    B = []
    for _ in range(18):
        a = r.choice([0, 5, 10, 15, 20, 1])      # modulo 25
        b = r.choice([0, 1, 3])                  # modulo 7
        c = r.choice([0, 9, 18, 3, 1])           # modulo 27
        x = [t for t in range(n2) if t % 25 == a and t % 7 == b and t % 27 == c]
        assert len(x) == 1
        B.append(x[0])
    out.append({"name": "F2 seeded, Z_4725 = 27*25*7", "B": sorted(B), "n": n2})
    # F3: seventeen elements (m odd: no signing of sum 0) of Z_945
    n3 = 945
    B = []
    for _ in range(17):
        a = r.choice([0, 1, 2, 3, 4])            # modulo 5
        b = r.choice([0, 2])                     # modulo 7
        c = r.choice([0, 9, 18, 1])              # modulo 27
        x = [t for t in range(n3) if t % 5 == a and t % 7 == b and t % 27 == c]
        B.append(x[0])
    out.append({"name": "F3 seeded, seventeen elements, Z_945", "B": sorted(B), "n": n3})
    # F4: eighteen elements of Z_1155 = 3*5*7*11
    n4 = 1155
    B = []
    for _ in range(18):
        a = r.choice([0, 1, 2, 3, 4])
        b = r.choice([0, 1, 2, 3, 4, 5, 6])
        c = r.choice([0, 1])                     # modulo 11
        e = r.choice([0, 1, 2])                  # modulo 3
        x = [t for t in range(n4) if t % 5 == a and t % 7 == b and t % 11 == c and t % 3 == e]
        B.append(x[0])
    out.append({"name": "F4 seeded, Z_1155 = 3*5*7*11", "B": sorted(B), "n": n4})
    # F5: eighteen elements of Z_175 = 25*7 (prime to 3: the first split is (18))
    n5 = 175
    B = []
    for _ in range(18):
        a = r.choice([0, 5, 10, 15, 20, 2])
        b = r.choice([0, 1, 2, 3, 4, 5, 6])
        x = [t for t in range(n5) if t % 25 == a and t % 7 == b]
        B.append(x[0])
    out.append({"name": "F5 seeded, Z_175 = 25*7, prime to 3", "B": sorted(B), "n": n5})
    return out


if __name__ == "__main__":
    which = sys.argv[1]
    if which == "exact":
        items = further()
        auth14 = [tuple(sorted(it["B"])) for it in json.load(open("/home/agent3/lean/lift-check/even/roundj/j18/multisets.json"))] \
            if False else None
        ndiff = 0
        for it in items:
            B, n = it["B"], it["n"]
            mine = refcount.count(B, n)
            tot, s0, outside, per = auth.count(B, n)
            fs_mine = refcount.first_split(B, n)
            fs_auth = auth.first_split(B, n)
            same = (mine["bad"] == tot and mine["sum0"] == s0 and mine["outside"] == outside
                    and {d: c for d, c in mine["per"].items()} == {d: c for d, c in per.items()} and fs_mine == fs_auth)
            ndiff += (not same)
            print(it["name"], "| B =", B, "| n =", n)
            print("   referee: bad", mine["bad"], "sum 0", mine["sum0"], "outside", mine["outside"], "first split", fs_mine)
            print("   author : bad", tot, "sum 0", s0, "outside", outside, "first split", fs_auth)
            print("   per divisor (referee):", {d: c for d, c in mine["per"].items() if c})
            print("   per divisor (author) :", {d: c for d, c in per.items() if c})
            print("   THE SAME in every number and for every divisor:", same)
            it["mine"] = mine
        json.dump(items, open("refhold-further.json", "w"))
        assert ndiff == 0
        print("RESULT refhold exact:", len(items), "further multisets; the author's counter and the referee's differ on", ndiff)
    elif which == "float":
        items = json.load(open("refhold-further.json"))
        box = json.load(open("refcount-box.json"))
        todo = [{"name": "the box's multiset", "B": box["B"], "n": box["n"], "mine": box["res"]}] + items
        for it in todo:
            nb, nbo, lz, sn = float_count(it["B"], it["n"])
            ok = (nb == it["mine"]["bad"] and nbo == it["mine"]["outside"])
            print(it["name"], "| floating point, every n-th root, every signing: bad", nb, "outside sum 0", nbo,
                  "| largest |sum| taken as 0: %.3g" % lz, "| smallest |sum| not taken as 0: %.3g" % sn,
                  "| equal to the exact count:", ok)
            assert ok
        print("RESULT refhold float:", len(todo), "multisets; floating count equal to the exact count in each")
