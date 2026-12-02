# Referee z20a: helpers for building multisets (mine).
def crt(rs, ms):
    x, M = 0, 1
    for r, m in zip(rs, ms):
        inv = pow(M, -1, m)
        x = x + M * (((r - x) * inv) % m)
        M *= m
    return x % M


def live(U, p, l):
    """is level l of p live for the multiset U: some class modulo p^(l-1) meets all p classes modulo p^l in it?"""
    groups = {}
    for b in U:
        groups.setdefault(b % p ** (l - 1), set()).add(b % p ** l)
    return any(len(s) == p for s in groups.values())
