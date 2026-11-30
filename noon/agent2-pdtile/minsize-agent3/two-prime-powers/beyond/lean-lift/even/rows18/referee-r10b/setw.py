a = open("../../round19/t18/result.as-returned.md", encoding="utf-8").read().split("\n")
b = open("../../round19/t18/result.final.md", encoding="utf-8").read().split("\n")
la = [l for l in a if l.startswith("**Setting and words.**")][0]
lb = [l for l in b if l.startswith("**Setting and words.**")][0]
print("T18's 'Setting and words': as returned and final are", "the same" if la == lb else "different")
if la != lb:
    import difflib
    sa, sb = la.split(". "), lb.split(". ")
    for s in sb:
        if s not in sa: print("  only in final:", s[:300])
    for s in sa:
        if s not in sb: print("  only as returned:", s[:300])
