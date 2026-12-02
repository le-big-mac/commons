miss = []
def rep(fn, old, new, cnt=1):
    s = open(fn).read()
    if s.count(old) != cnt: miss.append((fn, old[:60], s.count(old))); return
    open(fn, 'w').write(s.replace(old, new))
rep('part6.md', "which no run probes and which the program asserts only as |Exc| ≤ 4.", "which no run probes and which the program asserted only as |Exc| ≤ 4 when the text was returned (it asserts 2 since the fifth version; referee u22b found the item to hold).")
rep('part6.md', "The number 560 is crude and is not probed.", "The number 560 is crude and is not probed. (After the reports: Statement 7 has 8 in its place.)")
rep('part7.md', "under nine of the ten heavy lists M(η) is described for every signing ((III), (IV), (V));", "under the ten heavy lists M(η) is described for every signing ((III), (IV), (V), and, after the reports, Statement 7 for the tenth);")
print('MISSES:', miss)
import re
p2 = open('part2.md').read()
print('fillings marked in the proof of Statement 7:', len(re.findall(r'[Mm]y filling', p2)))
