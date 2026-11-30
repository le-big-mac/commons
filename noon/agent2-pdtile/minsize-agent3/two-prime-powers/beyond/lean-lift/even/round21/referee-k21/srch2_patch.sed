s|^# A search by exact counts among systems.*|# srch.py with two further modes (the referee's remark on Proposition 5 by the kind of overlap): k35: S_3 meets S_5 (limit 247478); k37: S_3 disjoint from S_5 and meets S_7 (limit 247542).  A search by exact counts among systems|
s|    if mode == "nd":|    if mode in ("nd", "k35", "k37"):|
s|        kind = rnd.choice(\["57", "57", "37", "35", "rand"\])|        kind = {"k35": "35", "k37": "37"}.get(mode) or rnd.choice(["57", "57", "37", "35", "rand"])|
s|            A\[7\] = rnd.sample(range(21), 6)$|            A[7] = rnd.sample([b for b in range(21) if b not in A[3] and b not in A[5]], 6) if mode == "k35" else rnd.sample(range(21), 6)|
s|        if disjoint(A):|        if disjoint(A) and mode == "nd":|
s|            core = list(dict.fromkeys(A\[3\] + A\[5\] + (A\[7\] if q == 11 and mode == "nd" else \[\])))|            core = list(dict.fromkeys(A[3] + (A[7] if (q == 13 and mode == "k35") else A[5]) + (A[7] if q == 11 else [])))|
s|    return (not disjoint(A)) if mode == "nd" else disjoint(A)|    m35 = bool(set(A[3]) \& set(A[5])); m37 = bool(set(A[3]) \& set(A[7]))\n    return m35 if mode == "k35" else ((not m35) and m37)|
s|^limit = 247556 if mode == "nd" else 248462|limit = 247478 if mode == "k35" else 247542|
