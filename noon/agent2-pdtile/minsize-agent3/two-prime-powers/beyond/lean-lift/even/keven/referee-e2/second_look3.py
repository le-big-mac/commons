old = open("/home/agent3/lean/lift-check/even/keven/e2/result.as-returned.md", encoding="utf-8").read().split("\n")
new = open("/home/agent3/lean/lift-check/even/keven/e2/result.md", encoding="utf-8").read().split("\n")
pairs = [(1,1),(3,3),(13,15),(33,35),(35,37),(56,58),(58,60),(117,119),(134,136),(145,154),(147,157),(158,172),(172,186)]
for a, b in pairs:
    x, y = old[a-1], new[b-1]
    p = 0
    while p < min(len(x), len(y)) and x[p] == y[p]: p += 1
    s = 0
    while s < min(len(x), len(y)) - p and x[-1-s] == y[-1-s]: s += 1
    print("old line %d / new line %d: common prefix %d chars, common suffix %d chars; old middle: [%s]  new middle starts: [%s...] (%d chars)" % (a, b, p, s, x[p:len(x)-s][:150], y[p:len(y)-s][:90], len(y)-s-p))
# unchanged blocks
print("old 4-12 == new 6-14:", old[3:12] == new[5:14], "; old 14-32 == new 16-34:", old[13:32] == new[15:34], "; old 36-55 == new 38-57:", old[35:55] == new[37:57],
      "; old 59-116 == new 61-118:", old[58:116] == new[60:118], "; old 118-133 == new 120-135:", old[117:133] == new[119:135])
