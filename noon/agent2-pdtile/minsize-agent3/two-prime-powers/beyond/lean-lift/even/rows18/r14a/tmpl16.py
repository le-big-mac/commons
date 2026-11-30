"""R14a: templates of sixteen elements (indices 0..15), residues modulo prime powers, made from the structures of the proofs
(T16's Lemma N16 and Lemma U16 here), to be combined prime by prime by u16.py (mode 'tmpl')."""
import random
def odd5(m, rng):
    """five odd parts adding up to m (m odd, m >= 5)"""
    parts = [1] * 5; left = (m - 5) // 2
    for _ in range(left): parts[rng.randrange(5)] += 2
    return parts
def res5_for(T, b0, rng):
    """residues modulo 5 for the elements of T (list of indices) such that T + {b0} (b0 has residue 0) has bad signings at 5:
    odd number of elements: one full group of five odd sizes; even: classes of even size (or a full group of even sizes)"""
    m = len(T) + 1; r = {}
    T = T[:]; rng.shuffle(T)
    if m % 2 == 1:
        parts = odd5(m, rng); k = 0
        for c, s in enumerate(parts):
            take = s - 1 if c == 0 else s
            for b in T[k:k + take]: r[b] = c
            k += take
    else:
        r[T[0]] = 0; k = 1
        while k < len(T):
            c = rng.randrange(5); step = 2 if len(T) - k >= 2 else 1
            for b in T[k:k + 2]: r[b] = c
            k += 2
    return r
C7 = [(10,), (8, 3), (6, 5), (7, 4), (6, 3, 3), (5, 4, 3), (4, 3, 3, 3), (4, 4, 4), (9, 2)]
def n7x(rng):
    """structure of 7 with one full group and single elements, residues modulo 5 by res5_for; all sixteen in the group"""
    sz = rng.choice(C7); singles = 16 - sum(sz); assert singles + len(sz) == 7 or True
    # sizes with singles: number of subclasses must be 7
    if len(sz) + singles != 7: return None
    idx = list(range(16)); rng.shuffle(idx); r7 = [0] * 16; r5 = [0] * 16; k = 0; Ts = []
    for c, s in enumerate(sz):
        Ts.append(idx[k:k + s]); 
        for b in idx[k:k + s]: r7[b] = c
        k += s
    sing = idx[k:]
    for t, b in enumerate(sing): r7[b] = len(sz) + t; r5[b] = 0
    for T in Ts:
        for b, c in res5_for(T, sing[0], rng).items(): r5[b] = c
    return {7: r7, 5: r5}
def fixed(rng):
    out = []
    # N_11, ((6,1^10);0): T = 0..5, single elements 6..15
    r11 = [0] * 6 + list(range(1, 11))
    out.append({11: r11, 5: [0, 0, 1, 2, 3, 4] + [0] * 10})                    # T + b0 = (3,1,1,1,1) at 5
    out.append({11: r11, 7: [1, 2, 3, 4, 5, 6] + [0] * 10})                    # T + b0 = (1^7) at 7
    out.append({11: r11, 5: [0, 0, 1, 2, 3, 4] + [0] * 10, 7: [1, 2, 3, 4, 5, 6] + [0] * 10})
    out.append({11: r11, 5: [1, 1, 0, 2, 3, 4] + [0] * 10})                    # (1^5) and a pair
    # N_11, ((4,3,1^9);0): T4 = 0..3, T3 = 4..6, single 7..15
    out.append({11: [0] * 4 + [1] * 3 + list(range(2, 11)), 5: [1, 2, 3, 4, 0, 1, 1] + [0] * 9})
    out.append({11: [0] * 4 + [1] * 3 + list(range(2, 11)), 5: [1, 2, 3, 4, 0, 0, 0] + [0] * 9})
    # N_13, ((4,1^12);0)
    out.append({13: [0] * 4 + list(range(1, 13)), 5: [1, 2, 3, 4] + [0] * 12})
    out.append({13: [0] * 4 + list(range(1, 13)), 5: [1, 2, 3, 4] + [0] * 12, 7: [0] * 4 + [0] * 6 + [1, 2, 3, 4, 5, 6]})
    # E_5: (5,5,2,2,2) at 5, the fives (1^5) at 25
    out.append({25: [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4]})
    out.append({25: [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4], 7: [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6]})
    out.append({25: [0, 5, 10, 15, 20, 1, 6, 11, 16, 21, 2, 2, 3, 3, 4, 4], 7: [1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0]})
    # N_5 heavy and N_7c
    out.append({5: [0] * 4 + [1] * 4 + [2] * 4 + [3] * 2 + [4] * 2, 7: [0, 0, 1, 1, 0, 0, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]})
    out.append({5: [0] * 6 + [1] * 4 + [2] * 2 + [3] * 2 + [4] * 2, 7: [0, 0, 1, 1, 0, 0, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]})
    out.append({5: [0] * 8 + [1] * 2 + [2] * 2 + [3] * 2 + [4] * 2, 7: [0, 0, 1, 1, 0, 0, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6]})
    out.append({5: [0] * 8 + [1] * 2 + [2] * 2 + [3] * 2 + [4] * 2, 7: [0, 1, 2, 3, 4, 5, 6, 0, 0, 0, 0, 0, 0, 0, 0, 0]})
    out.append({7: [0, 0, 0, 1, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6], 5: [0] * 6 + [1] * 10})
    out.append({49: [0, 7, 14, 21, 28, 35, 42, 1, 8, 15, 22, 29, 36, 43, 2, 2]})
    out.append({49: [0, 7, 14, 21, 28, 35, 42, 1, 8, 15, 22, 29, 36, 43, 1, 1], 5: [0] * 7 + [1] * 7 + [2, 2]})
    out.append({49: [0, 0, 0, 7, 14, 21, 28, 35, 42, 1, 8, 15, 22, 29, 36, 43]})
    # N_11 with elements outside the group: 121
    out.append({121: [0, 0, 0, 0] + [11 * t for t in range(1, 11)] + [1, 1], 5: [1, 2, 3, 4] + [0] * 10 + [0, 0]})
    out.append({121: [11 * t for t in range(11)] + [1] * 5, 5: [0] * 11 + [0, 1, 2, 3, 4]})
    return out
def draw(rng):
    if rng.random() < 0.5:
        t = None
        while t is None: t = n7x(rng)
        return t
    return rng.choice(fixed(rng))
