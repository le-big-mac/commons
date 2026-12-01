# puts the case lines of the runs together (largest |Pi| met by case), and the head lines; nothing is counted here
import re, sys, glob
files = sorted(glob.glob("cases-five-*.out") + glob.glob("cases-odd-*.out") + glob.glob("cases-tree-*.out") + glob.glob("built-*.out"))
tab = {}; tot = 0; fails = 0
pat = re.compile(r"^\s+(C\S.*?)\s+N'\(X\) empty:\s+(\d+) pairs, largest \|Pi\|\s+(\S+) of\s+(\S+) \| N'\(X\) not empty:\s+(\d+) pairs, largest\s+(\S+) of\s+(\S+)")
for f in files:
    for line in open(f):
        if line.startswith("FAIL"): fails += 1
        m = re.match(r"^(\S+ seed \d+|built): (\d+) pairs counted exactly in (\d+) s; failures: (\d+); largest \|W\(Y\)\| met: (\d+)", line)
        if m:
            print(f, ":", line.strip()); tot += int(m.group(2))
        m = pat.match(line)
        if m:
            c = m.group(1).strip(); t = tab.setdefault(c, [0, -1, None, 0, -1, None])
            t[0] += int(m.group(2)); t[3] += int(m.group(5))
            if m.group(3) != '-' and int(m.group(3)) > t[1]: t[1] = int(m.group(3)); t[2] = m.group(4)
            if m.group(6) != '-' and int(m.group(6)) > t[4]: t[4] = int(m.group(6)); t[5] = m.group(7)
print("pairs in all:", tot, "; FAIL lines:", fails)
print("case | pairs with N'(X) empty | largest |Pi| met | the text's number | pairs with N'(X) not empty | largest |Pi| met | the text's number")
s0 = s1 = 0
for c in sorted(tab):
    t = tab[c]; s0 += t[0]; s1 += t[3]
    print("%s | %d | %s | %s | %d | %s | %s" % (c, t[0], t[1] if t[1] >= 0 else '-', t[2] or '-', t[3], t[4] if t[4] >= 0 else '-', t[5] or '-'))
print("sums of the two columns of pairs:", s0, s1, s0 + s1)
