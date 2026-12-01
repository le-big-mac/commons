"""builds test_k20c.py from test_k20.py: one clause added after the reports (Fact K20+, the first referee's E6): a
signing of sum 0 is bad at no divisor > 1 prime to 15 with its top levels live other than a power of 7 (so the chain
holds for sum 0 too).  Changes nothing else."""
src = open('test_k20.py', encoding='utf-8').read()
old = "    mx('E(A)', e); mx('N\\'(A)', npr)\n"
assert src.count(old) == 1, src.count(old)
new = old + """    # Fact K20+ (added after the reports): the signings of sum 0
    f0 = dat['F0']
    for d_, idx_ in dat['sets'].items():
        if d_ > 1 and d_ % 5 and lib22.top_live(A, n, d_):
            hit = int(f0[idx_].sum())
            if d_ == 7 ** lib22.vp(d_, 7):
                if hit:
                    STAT['[number] multisets with a signing of sum 0 bad at a power of 7 with its level live'] += 1
            else:
                check(hit == 0, 'A: K20+ no signing of sum 0 is bad at a divisor prime to 15 with its top levels live that is not a power of 7', (info, d_, hit))
                STAT['[number] divisors prime to 15 with top levels live, not powers of 7, looked at for sum 0'] += 1
"""
src = src.replace(old, new)
open('test_k20c.py', 'w', encoding='utf-8').write(src)
print('test_k20c.py written')
