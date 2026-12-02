s = open('tabh24.py').read()
def rep(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (a, s.count(a)); s = s.replace(a, b)
rep("""            c = 'C'; assert ng >= 5                   # crude: Tool 1's number + 14572
            bound = P + OTHERS
""", """            assert ng >= 5
            if (full, lam, g) in C5:                  # Lemma C5 of this text: the two structures with 2016, five groups
                c = 'C5'; MIX = C5[(full, lam, g)]; assert ng == 5; bound = P + MIX + A24
            else:
                c = 'C'; bound = P + OTHERS           # crude: Tool 1's number + 14572
""")
rep("O24 = ((15, 1, 1, 1, 1), (1, 1, 1, 1, 1))\n", "O24 = ((15, 1, 1, 1, 1), (1, 1, 1, 1, 1))\nC5 = {(((9, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (2, 2, 2), 3): 1202, (((1, 1, 1, 1, 1), (1, 1, 1, 1, 1)), (10, 2, 2), 3): 2 * comb(10, 4)}\n")
rep("T=(T if c == 'E+' else 0))", "T=(T if c == 'E+' else 0), MIX=(MIX if c == 'C5' else 0))")
rep("for c in ('E24', 'O24', 'E+', 'M', 'V', 'C'):", "for c in ('E24', 'O24', 'E+', 'M', 'V', 'C5', 'C'):")
rep("maxPC = max(p for b, p, nm in best['C']); assert maxPC == 2016 and top['C'] == 2016 + 14572 == 16588\n",
    "maxPC = max(p for b, p, nm in best['C']); assert maxPC == 1680 and top['C'] == 1680 + 14572 == 16252\nassert sorted(b for b, p, nm in best['C5']) == [2016 + 420 + 2056, 2016 + 1202 + 2056] == [4492, 5274] and all(p == 2016 for b, p, nm in best['C5'])\n")
rep("say('with T15\\'s 1204 for 1202 (OTHERS = 14574): case C at most', maxPC + 14574)\n",
    "say('with T15\\'s 1204 for 1202 (OTHERS = 14574): case C at most', maxPC + 14574, '; case C5 at most', 2016 + 1204 + 2056)\n")
rep("assert max(top.values()) == 17440 and sorted(top.values())[-2] == 16588\nsay('not heavy, the lowest level of 5 with a signing outside F_0: at most 17440, and more than 16588 only for ((6,4,4,4,4); 2)')\n",
    "assert max(top.values()) == 17440 and sorted(top.values())[-2] == 16252\nabove = sorted(set((b, nm.split(' ;')[0]) for b, p, nm in best['E24'] if b > 16252), reverse=True)\nassert above == [(17440, '(6,4^4)'), (16456, '(6^2,4^2,2)'), (16392, '(8,4^3,2)')], above\nassert all(sum(lam) == 2 for (full, lam, g), cc in case.items() if cc == 'E24' and INFO[(full, lam, g)]['bound'] > 16252)\nsay('not heavy, the lowest level of 5 with a signing outside F_0: at most 17440; more than 16252 only for ((6,4,4,4,4); 2), ((6,6,4,4,2); 2), ((8,4,4,4,2); 2): %s' % above)\n")
rep("assert kinds['M'] == 331 and kinds['C'] + kinds['V'] == 98 and kinds['O24'] == 1 and kinds['E+'] == 157 and kinds['E24'] == 61 and kinds['heavy'] == 13 and len(kinds) == 7\nKV = kinds['V']; KC = kinds['C']; assert KV == 7 and KC == 91\n",
    "assert kinds['M'] == 331 and kinds['C'] + kinds['C5'] + kinds['V'] == 98 and kinds['O24'] == 1 and kinds['E+'] == 157 and kinds['E24'] == 61 and kinds['heavy'] == 13 and len(kinds) == 8\nKV = kinds['V']; KC = kinds['C']; assert KV == 7 and KC == 89 and kinds['C5'] == 2\n")
rep("pc = sorted(set(p for b, p, nm in best['C']), reverse=True); assert pc[:2] == [2016, 1680]\nassert sorted(nm for b, p, nm in best['C'] if p == 2016) == ",
    "pc = sorted(set(p for b, p, nm in best['C']), reverse=True); assert pc[:2] == [1680, 1600], pc[:3]\nassert sorted(nm for b, p, nm in best['C5'] if p == 2016) == ")
rep("assert max(top['E+'], top['M'], top['O24'], top['V']) - A24 + 8 == 12870 + 16 + 8 < 15392 and 2016 + 1202 + 330 + 26 + 8 == 3582 < 15392",
    "assert max(top['E+'], top['M'], top['O24'], top['V'], top['C5']) - A24 + 8 == 12870 + 16 + 8 < 15392 and 1680 + 1202 + 330 + 26 + 8 == 3246 < 15392")
open('tabh24.py', 'w').write(s)
print('edit 10 made')
