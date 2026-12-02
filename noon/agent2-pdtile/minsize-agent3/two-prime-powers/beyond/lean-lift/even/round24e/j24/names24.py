# names24.py -- every use of the names T24 and P24 in the nine final texts of round24e (line breaks
# taken out): how many stand after "Proposition(s)" or "Fact" or in a pair of N24's propositions, and
# the others with their context.
import re
EVEN = "/home/agent3/lean/lift-check/even/"
for t in ("r1644", "r1464", "r1284", "r10104", "r1266", "r1086", "r888", "p24", "t24"):
    s = re.sub(r"\s+", " ", open(EVEN + f"round24e/{t}/result.final.md", encoding="utf-8").read())
    for name in ("T24", "P24"):
        allm = list(re.finditer(r"(?<![A-Za-z0-9])" + name + r"(?![0-9A-Za-z′])", s))
        prop = [m for m in allm if re.search(r"(Propositions?|Fact|Prop\.) (T24 and |P24 and |T24, |and )?$", s[max(0, m.start() - 40):m.start()])
                or re.search(r"(Propositions? T24 and |Propositions? P24 and |T24 and |P24 and |T24, )$", s[max(0, m.start() - 30):m.start()])]
        rest = [m for m in allm if m not in prop]
        print(f"{t}: the name {name}: {len(allm)} times; after 'Proposition(s)' or 'Fact' or in such a pair: {len(prop)}; otherwise: {len(rest)}")
        for m in rest:
            print("      ..." + s[max(0, m.start() - 70):m.end() + 50] + "...")
