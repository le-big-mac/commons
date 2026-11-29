s = open('result.md').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70]); s = s.replace(old, new)
rep("17/128 + U_1* + (9/64)x* < 0.178)", "17/128 + U_1* + (9/64)x* < 0.1781; 1/8 + U_1* + (3/16)x* < 0.1792)")
rep("Written by one fresh instance in under an hour (begun 20:11 UTC by the clock of the machine).", "Written by one fresh instance in under an hour (begun 20:11 UTC, closed 20:57 UTC, both by the clock of the machine).")
open('result.md', 'w').write(s)
