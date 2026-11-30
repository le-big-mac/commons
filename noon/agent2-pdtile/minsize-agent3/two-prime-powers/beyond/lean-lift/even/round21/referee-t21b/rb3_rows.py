# third look: every row of Lemma S21's table in the text as it now stands is "II outside N + III" plus 62838
import re
new = open('/home/agent3/lean/lift-check/even/round21/t21/result.after-last-replacements.md', encoding='utf-8').read()
line = [l for l in new.split('\n') if l.startswith('(21): 0 + 0, 62838;')]
assert len(line) == 1
rows = re.findall(r'\(([0-9,]+)\): (\d+) \+ (\d+), (\d+)', line[0])
bad = [r for r in rows if int(r[1]) + int(r[2]) + 62838 != int(r[3])]
top = max(rows, key=lambda r: int(r[3]))
print("rows read from the table: %d; rows whose total is not II + III + 62838: %d; the largest: (%s) with %s + %s, total %s" % (len(rows), len(bad), top[0], top[1], top[2], top[3]))
print("so on a modulus prime to 7 the largest row is %d, prime to 5 it is %d" % (int(top[3]) - 13006, int(top[3]) - 48620))
