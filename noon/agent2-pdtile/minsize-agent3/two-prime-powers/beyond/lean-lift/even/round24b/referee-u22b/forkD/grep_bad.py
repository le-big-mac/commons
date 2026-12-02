import re
L = open("/home/agent3/lean/lift-check/even/round24b/u22/result.as-at-second-look.md").read().split("\n")
safe = re.compile(r"^bad at (a |some |the |no |any )?(least )?(such )?(higher )?power|^bad at 5\^|^bad at 7\^|^bad at 1[137]\^|^bad at 13\^|^bad at 17\^|^bad at (some |a )?(e|e′|divisor|divisors)( > 1)? prime to|^bad at (a |some )?divisor prime to|^bad at \d|^bad at p\^|^bad at q\^|^bad at t\b|^bad at g|^bad at e ∈|^bad at exactly|^bad at both")
import sys
for n in list(range(int(sys.argv[1]), int(sys.argv[2]))):
    line = L[n - 1]
    for m in re.finditer(r"bad at", line):
        frag = line[m.start(): m.start() + 70]
        if not safe.match(frag):
            print(n, "|", line[max(0, m.start() - 50): m.start() + 90].replace("\n", " "))
