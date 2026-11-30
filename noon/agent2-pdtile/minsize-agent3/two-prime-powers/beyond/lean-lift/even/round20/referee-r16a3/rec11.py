# rec11.py -- the multisets at 34434 that my search met on Z_31185 (taken from its output): the pieces and the conditions of
# Remark R20'' with the referee's three claims (asserted in row20.pieces, fourth form); the first few different ones.
import re, sys, time
import row20
fails = []; seen = []
for line in open('srchcold2-31185-53.out'):
    m = re.match(r'at 34434: test count \d+, EXACT (\d+) outside sum 0 \(\d+ in all\) on Z_(\d+): (\[[\d, ]+\]) ; elements with a twin: (\d+)', line)
    if m and int(m.group(4)) < 20:
        B = [int(x) for x in m.group(3).strip('[]').split(',')]
        if B not in seen: seen.append(B)
print("multisets at 34434 with fewer than twenty elements in pairs, in the output:", len(seen))
t0 = time.time()
for B in seen[:2]:
    o = row20.pieces(B, 31185, fails, "Z_31185")
    print("Z_31185 %s: Bad outside F_0 %d = T %d + S %d + W %d + N' %d; X_W %d, s_C %d, 3-split of C %s; 5: %s; P %s P' %s modulo 5: %s %s, modulo 7: %s %s, modulo 11: %s %s; different elements: %d; %.0f s"
          % (B, o['BAD'], o['T'], o['S'], o['W'], o['NP'], o['XW'], o['sC'], o['splitC'], o['s5'], o['B'][16:18], o['B'][18:20],
             [b % 5 for b in o['B'][16:18]], [b % 5 for b in o['B'][18:20]], [b % 7 for b in o['B'][16:18]], [b % 7 for b in o['B'][18:20]],
             [b % 11 for b in o['B'][16:18]], [b % 11 for b in o['B'][18:20]], len(set(B)), time.time() - t0), flush=True)
print("failures:", len(fails))
