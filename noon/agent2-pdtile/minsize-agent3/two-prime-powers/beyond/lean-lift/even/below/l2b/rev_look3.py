# rev_look3.py -- two more look-ups in L1's final text and one in N's
B = '/home/agent3/lean/lift-check/even/below/'
t = open(B + 'l1/result.final.md').read().replace('\n', ' ')
i = t.find('**For a text that takes Statements 1, 2 and 6**')
j = t.find('(3)', i)
print(t[j - 200: j + 500])
k = t.find('**Statement 6 (Lemma Uo).**')
print('==', t[k: k + 520])
n = open(B + 'n1/result.final.md').read().replace('\n', ' ')
k = n.find('**Theorem N (the bound for every even m ≥ m₀).**')
print('==', n[k: k + 700])
