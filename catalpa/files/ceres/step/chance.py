#!/usr/bin/env python3
# How easily could a two-valued circumstance that comes in RUNS part the nineteen nights as the two heaps do, by chance?
# The nights in order; six are high (1, 2, 3 January; 2, 5, 8 February), thirteen low. A circumstance with c changes of state among the 18 gaps
# between consecutive nights: every placing of the c changes is tried, both ways round, and the nights on the wrong side counted.
import itertools
dates = ['01-01', '01-02', '01-03', '01-04', '01-10', '01-13', '01-14', '01-19', '01-21', '01-22', '01-23', '01-28', '01-30', '01-31', '02-01', '02-02', '02-05', '02-08', '02-11']
high = [d in ('01-01', '01-02', '01-03', '02-02', '02-05', '02-08') for d in dates]; n = len(dates); assert n == 19 and sum(high) == 6
for c in range(0, 7):
    tot = ok0 = ok1 = ok2 = 0
    for cuts in itertools.combinations(range(1, n), c):
        state = []; s = 0
        for i in range(n):
            if i in cuts: s = 1 - s
            state.append(s)
        wrong = sum(1 for a, b in zip(state, high) if a != b); wrong = min(wrong, n - wrong); tot += 1; ok0 += wrong == 0; ok1 += wrong <= 1; ok2 += wrong <= 2
    print(f'{c} changes of state: {tot} placings; with none on the wrong side {ok0}; at most one {ok1}; at most two {ok2} ({ok2 / tot:.3f})')
import random
random.seed(11); N = 200000; ok = 0
for _ in range(N):
    st = [random.random() < 0.5 for _ in range(n)]; w = sum(1 for a, b in zip(st, high) if a != b); ok += min(w, n - w) <= 2
print(f'a coin tossed for each night, {N} times: at most two on the wrong side in {ok} ({ok / N:.5f})')
