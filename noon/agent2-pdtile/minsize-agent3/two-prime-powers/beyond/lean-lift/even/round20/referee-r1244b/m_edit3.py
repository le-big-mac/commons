# one-off edit of m_row2.py: in mode b44 the copying of pairs is done only half of the time and only when it keeps the class of 5
s = open("m_row2.py").read()
a = "            if rng.random() < 0.8: B[t + 1] = B[t]\n"
assert s.count(a) == 1
s = s.replace(a, "            if rng.random() < 0.8 and (mode != 'b44' or (B[t + 1] - B[t]) % five == 0): B[t + 1] = B[t]\n")
open("m_row2.py", "w").write(s)
print("edited m_row2.py")
