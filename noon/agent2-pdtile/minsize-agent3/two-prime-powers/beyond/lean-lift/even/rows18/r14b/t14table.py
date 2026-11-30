"""R14b: reads the table of T14's Theorem A14 from the text itself and prints, for every 3-split of fourteen elements,
the bound that it gives for U = |Bad \ (F_0 u N')| and for V = |(II u III) \ F_0| (see Lemma U of my text).
Three classes: U <= col2 + col3, V <= col2 + col3 (for (10,2,2): U <= 428 + 152, V <= 436 + 160, the brackets).
Two classes: II \ F_0 lies in N' (at most 34 signings): U <= col3, V <= 34 + col3.  One class or (13,1): 0."""
import re
rows = {}
for line in open('/home/agent3/lean/lift-check/even/fifteen/t14/result.final.md'):
    m = re.match(r'\| \(([0-9,]+)\) \| ([^|]*) \| ([^|]*) \| ([^|]*) \|', line)
    if m:
        split = tuple(int(x) for x in m.group(1).split(','))
        if sum(split) == 14: rows[split] = (m.group(2).strip(), m.group(3).strip(), m.group(4).strip())
assert len(rows) == 24, len(rows)
def first(s): return int(re.match(r'\(?\*{0,2}([0-9]+)', s).group(1))
def bracket(s): return int(re.search(r'\(([0-9]+)\)', s).group(1))
UB = {}; VB = {}
for split, (c2, c3, c4) in sorted(rows.items(), reverse=True):
    if split == (10, 2, 2): U = first(c2) + first(c3); V = bracket(c2) + bracket(c3)
    elif len(split) == 3: U = V = first(c2) + first(c3)
    elif len(split) == 2: U = first(c3); V = (34 + first(c3)) if first(c3) or first(c2) else 0
    else: U = V = 0
    if split == (13, 1): V = 0
    UB[split] = U; VB[split] = V
    print(split, 'columns', (c2, c3, c4), ' U <=', U, ' V <=', V)
print('largest U bound outside (10,2,2):', max(v for k, v in UB.items() if k != (10, 2, 2)), ' for (10,2,2):', UB[(10, 2, 2)])
print('largest V bound:', max(VB.values()), 'at', [k for k, v in VB.items() if v == max(VB.values())], ' for (10,2,2):', VB[(10, 2, 2)])
assert max(v for k, v in UB.items() if k != (10, 2, 2)) == 570 and UB[(10, 2, 2)] == 580 and max(VB.values()) == 604 and VB[(10, 2, 2)] == 596
print('arithmetic of the text: 4*572+680 =', 4 * 572 + 680, ' 4*580+648 =', 4 * 580 + 648, ' 6006+2968 =', 6006 + 2968, ' +48620 =', 6006 + 2968 + 48620, ' 4*604+272+288 =', 4 * 604 + 272 + 288, ' 8984-6006 =', 8984 - 6006)
import json; json.dump({'U': {str(k): v for k, v in UB.items()}, 'V': {str(k): v for k, v in VB.items()}}, open('t14table.json', 'w'))
