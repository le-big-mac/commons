"""Third step: two sentences outside the last section that still leaned on the old facts (found by grep after
step two), each recorded in section 9."""
p = '/home/agent3/lean/lift-check/even/kwall/w1/result.md'
s = open(p).read()
cut = s.index("\n## 9. Changes after the referee's report")
body, last = s[:cut], s[cut:]
def rep(old, new):
    global body
    assert body.count(old) == 1, (body.count(old), old[:60])
    body = body.replace(old, new)
o1 = "6. ξ*(m) for m ≥ 26 is read as a decimal from another text's output; β(8) = 39/128 is used without its proof."
n1 = "6. ξ*(m) is taken from another text's output (`quarter/one/rec3-240.out`): since the referee's report, for the table of Theorem 6, the exact fractions of its lines \"t_m <=\" up to m = 30 (as returned: the decimals of its lines \"xi =\" for m ≥ 25, with 10⁻⁸ added); beyond thirty, where only the check of statement 7 uses them, still those decimals. β(8) = 39/128 is used without its proof (read since the report only as far as case (a) of L_5)."
rep(o1, n1)
o2 = "- NOT tested: Theorem 6 from twenty-two elements on;"
n2 = "- NOT tested by my programs (for what the referee's tests add, see the item above): Theorem 6 from twenty-two elements on;"
rep(o2, n2)
a3 = "\n**4. The paragraph on the brief's error.**\n"
assert last.count(a3) == 1
last = last.replace(a3, "\n3.5 *Place:* §6, item 6 (a sentence that leaned on the old fact; found by grep after the changes above). *Old:*\n\n> " + o1 + "\n\n*New:*\n\n> " + n1 + "\n" + a3)
last = last.rstrip('\n') + "\n\n+.3 *Place:* §3, the item \"NOT tested\" (it describes my tests only, and now stands after the referee's). *Old:*\n\n> " + o2 + "\n\n*New:*\n\n> " + n2 + "\n"
open(p, 'w').write(body + last)
print('done')
