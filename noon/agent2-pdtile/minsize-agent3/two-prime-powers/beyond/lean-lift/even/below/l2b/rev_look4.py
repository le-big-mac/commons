# rev_look4.py -- does L1's final text say of its last changes that nobody has read them; T200's sentence on Remark O7
B = '/home/agent3/lean/lift-check/even/below/'
t = open(B + 'l1/result.final.md').read().replace('\n', ' ')
i = t.find('Two referees have read the text as returned')
print(t[i: i + 900])
print('==', 'Remark O7 is needed nowhere' in open(B + 't200/result.final.md').read().replace('\n', ' '))
