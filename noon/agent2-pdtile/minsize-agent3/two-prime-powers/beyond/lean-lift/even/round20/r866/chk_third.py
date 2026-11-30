import re, ast
T = open('result.md').read()
A3 = open('/home/agent3/lean/lift-check/even/round20/report-referee-r866a-3.md').read()
pat = re.compile(r"\*\*([A-C]) \((REQUIRED|OFFERED).*?\*\*\s*Old: ``(.*?)``\s*New: ``(.*?)``", re.S)
RA = {m.group(1): (m.group(3), m.group(4)) for m in pat.finditer(A3[A3.index('## Replacements'):])}
tree = ast.parse(open('/home/agent3/lean/lift-check/even/round20/referee-r866b/repl3.py').read()); RB = {}
for node in tree.body:
    if isinstance(node, ast.Expr) and isinstance(node.value, ast.Call) and getattr(node.value.func, 'attr', '') == 'append':
        v = [ast.literal_eval(e) for e in node.value.args[0].elts]; RB[v[0]] = (v[2], v[3])
print("the first's: New stands once for", [k for k in 'ABC' if T.count(RA[k][1]) == 1], "; the second's: New stands once for", [k for k in 'ABCDE' if T.count(RB[k][1]) == 1], "; Old of the second's C still stands:", T.count(RB['C'][0]) == 1)
assert all(T.count(RA[k][1]) == 1 for k in 'ABC') and all(T.count(RB[k][1]) == 1 for k in 'ABDE') and T.count(RB['C'][0]) == 1
i = T.index("*Given: Lemma S866 (a), (b) first clause, (c);"); j = T.index("*", i + 1); print('\nGIVEN OF REMARK S1:\n' + T[i:j + 1])
k = T.index("(Remark S1 was taken at the last replacements"); l = T.index("\n", k); print('\nNOTE AFTER REMARK S1:\n' + T[k:l])
