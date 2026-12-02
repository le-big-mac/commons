# Referee: is the sentence of T15's rule, from "for each pair of classes" to its end, word for word in the four other texts?
base = '/home/agent3/lean/lift-check/even/'
files = {'T15': ('fifteen/t15/result.final.md', 98), 'T17': ('seventeen/t17/result.final.md', 148), 'T19': ('round19/t19/result.final.md', 259),
         'O21': ('round21/o21/result.final.md', 175), 'O23': ('round23/o23/result.final.md', 211)}
def tail(name):
    f, ln = files[name]
    l = open(base + f, encoding='utf-8').read().split('\n')[ln - 1]
    k = l.find('for each pair of classes')
    return l[k:].strip()
t15 = tail('T15')
first = 'for each pair of classes (ε|C_s, −ε|C_t) is in N of an even number of elements, so σ(C_s) = σ(C_t) or it is in N′(C_s ∪ C_t).'
for name in files:
    t = tail(name)
    print(name, 'line', files[name][1], ': the first sentence equal:', t.startswith(first), '; the whole from "for each pair" equal to T15\'s:', t == t15)
    if t != t15:
        print('    ', t[len(first):])
