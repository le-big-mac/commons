"""R866, the last replacements, last part: three small corrections of my own sentences, and a check that every replacement of the
two second-look reports that was made stands word for word in the text as it now is."""
import re, ast
T = open('result.md').read(); n = 0
def rep(old, new):
    global T, n
    if T.count(old) == 0 and T.count(new) == 1: return
    assert T.count(old) == 1, (old[:60], T.count(old)); T = T.replace(old, new); n += 1
rep("At the first looks: The first (Fact 3, Lemmas L6, L8, III866):", "At the first looks, the first (Fact 3, Lemmas L6, L8, III866):")
rep("two short seeded searches met nothing above 218774 and no |S′| + |N′| above 2244; no multiset above 219190, as the theorem says.",
    "two short seeded searches of mine met nothing above 218774 and no |S′| + |N′| above 2244 (the multiset on Z_14175 named above, with 218824 and |S′| + |N′| = 2292, was built later, by a referee of another row); no multiset above 219190, as the theorem says.")
rep("The second clause there rested on a line of the brief's author that no referee had read; the first clause was changed after the reports (the first referee's change 4, the second's change 6).]",
    "The second clause there rested on a line of the brief's author that no referee had read; after the reports sentences on the other texts of the round stood behind it (the first referee's change 4, the second's change 6), which this redrawing and part 0 replace.]")
open('result.md', 'w').write(T)
A = open('/home/agent3/lean/lift-check/even/round20/report-referee-r866a-2.md').read()
pat = re.compile(r"\*\*R(\d+) \((REQUIRED|OFFERED[^)]*)\)[^*]*\*\* Old: ``(.*?)`` → New: ``(.*?)``", re.S)
RA = {int(m.group(1)): (m.group(2), m.group(3), m.group(4)) for m in pat.finditer(A)}
tree = ast.parse(open('/home/agent3/lean/lift-check/even/round20/referee-r866b/repl2.py').read()); ns = {}
def ev(e):
    if isinstance(e, ast.Constant) and isinstance(e.value, str): return e.value
    if isinstance(e, ast.Name) and e.id == 'M': return ns['M']
    if isinstance(e, ast.BinOp) and isinstance(e.op, ast.Add): return ev(e.left) + ev(e.right)
    raise ValueError(ast.dump(e))
RB = {}
for node in tree.body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') == 'M': ns['M'] = ast.literal_eval(node.value)
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call) and getattr(node.value.func, 'attr', '') == 'append':
        v = [ev(e) for e in node.value.args[0].elts]; RB[int(v[0])] = (v[1], v[2], v[3])
okA = [k for k in sorted(RA) if T.count(RA[k][2]) == 1]; okB = [k for k in sorted(RB) if T.count(RB[k][2]) == 1]
print('my sentences corrected: %d' % n)
print('the first report: the New stands word for word, once, for R', okA, '; not for R', [k for k in sorted(RA) if k not in okA])
print('the second report: the New stands word for word, once, for', okB, '; not for', [k for k in sorted(RB) if k not in okB])
assert okA == [3, 5, 7, 8, 9, 10, 12], okA
tail4 = "(role R866; revised after two referees' reports)"; assert RB[4][2].endswith(tail4) and T.count(RB[4][2][:-len(tail4)]) == 1
assert okB == [1, 2, 3, 5, 6, 7, 8, 9, 12, 13, 14, 15, 16, 17, 18, 19], okB
print('as intended: of the first report R1, R2, R4, R6, R9, R11 are made in the second report\'s words (asked by both); of the second 10 and 11 in the first\'s words; 4 stands but for the end of the title line, brought up to date')
