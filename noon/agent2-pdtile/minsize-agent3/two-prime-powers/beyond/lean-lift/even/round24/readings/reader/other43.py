"""other43.py (the reader of section 43): my exact count of the planner's OTHER multiset for twenty-six (the list
(6,6,6,4,4) at 5, eighteen different values; first line of the planner's build26-s2.out), which the section names with 12325542."""
import numpy as np
import recount43 as R
B = [2575728, 2575728, 3875370, 4261005, 5041053, 5041053, 5727807, 6088617, 6683004, 6683004, 6869370, 7804676, 7804676, 7909650, 9376452, 9737262, 10734526, 10734526, 11318229, 11318229, 12135753, 12135753, 13361847, 14450265, 16355847, 18098910]
n = 18243225
assert len(B) == 26
ds, least, nbad, per = R.count(B, n, 'mitm', quiet=True)
first = {ds[k]: int(c) for k, c in enumerate(np.bincount(least, minlength=256)[:len(ds)]) if c}
print('OTHER26: different values', len(set(B)), '; total bad =', int((least != 255).sum()), 'of', 1 << 26, '; by least bad divisor =', first)
print('OTHER26: against section 42 (12324942):', int((least != 255).sum()) - 12324942, '; against 12326382:', int((least != 255).sum()) - 12326382)
