# Do the "Given" lines of the four final texts name values beta(r)?  (role J18)
import re
ROOT = "/home/agent3/lean/lift-check/even/"
F = {"T18": "round19/t18/result.final.md", "R14a": "rows18/r14a/result.final.md", "R10": "rows18/r10/result.final.md", "R8": "rows18/r8/result.final.md"}
gp = re.compile(r"\*Given:(?:[^*]|\*\*)*\*")
for k, p in F.items():
    t = " ".join(open(ROOT + p, encoding="utf-8").read().split())
    a = t.index("**Given** (by name and place"); mo = re.search(r" \*\*(?:Tool 1 |Three small facts|1\. Fact O |Statement N14⁺⁺ )", t[a:]); assert mo, k; gl = t[a:a + mo.start()]
    gs = gp.findall(t)
    hits = [(g[:60], re.findall(r"β\(\d+\)(?: = [\d/]+)?", g)) for g in gs if "β(" in g]
    print(k, ": 'β(' in the whole text:", t.count("β("), "; in its 'Given' list of part 1:", re.findall(r"[^.;]*β\([^.;]*", gl), "; in the 'Given' lines of its statements:", hits)
print("RESULT betas: printed")
