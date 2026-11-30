# Referee: is |N_11| = 8 attained?  ((6,1^10); 0) at 11; the ten single elements in one class of 5 and one class of 7;
# the six: classes (3,1,1,1) of 5 beside the class of the ten, and one in each other class of 7
import rlib, rcheck
for name, t5 in (('the six in classes (3,1,1,1) of 5 outside the class of the ten', [1, 1, 1, 2, 3, 4]), ('two of the six in the class of the ten', [0, 0, 1, 2, 3, 4])):
    r11 = list(range(1, 11)) + [0] * 6
    r5 = [0] * 10 + t5
    r7 = [0] * 10 + [1, 2, 3, 4, 5, 6]
    B = [rlib.crt((a, b, c), (5, 7, 11)) for a, b, c in zip(r5, r7, r11)]
    f, fo, fr, info = rcheck.analyse(B, 385)
    bad, F0 = info['bad'], info['F0']
    byd = {d: 2 * int((mk & ~F0).sum()) for d, mk in bad.items() if (mk & ~F0).any()}
    print('%s: Z_385 %s: %s; outside F_0 by divisor %s; failures %s %s %s' % (name, sorted(B), {k: info[k] for k in ('Np', 'N5', 'N7c', 'N7x', 'N11', 'o7', 'o11', 's5', 's7', 's11')}, byd, f, fo, fr))
