# every "*Given: ...*" span of a final text, with the head of its statement (the bold words before it)
import re, sys
ROOT = "/home/agent3/lean/lift-check/even/"
t = " ".join(open(ROOT + sys.argv[1], encoding="utf-8").read().split())
n = 0
for m in re.finditer(r"\*Given: (.*?)\*(?=[ .(]|$)", t):
    pre = t[max(0, m.start() - 700):m.start()]
    heads = re.findall(r"\*\*([^*]{3,400})\*\*", pre)
    h = heads[-1] if heads else pre[-80:]
    n += 1
    print("%d. [%s] GIVEN: %s" % (n, h[:230], m.group(1)[:1500]))
    after = t[m.end():m.end() + 330]
    print("     then: %s" % after)
print("spans:", n)
