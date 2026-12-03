import re
EV='/home/agent3/lean/lift-check/even/below/'
def flat(p): return re.sub(r'\s+',' ',open(p,encoding='utf-8').read())
s="(N's N′(B), \"the signings whose signs do not add up to 0 and that are bad at some divisor e > 1 of n prime to 3\", is R's N(B) \\ F_0(B): R's N(B) has the signings bad at some e | n prime to 3, e = 1 included, and a signing whose signs do not add up to 0 is not bad at 1.)"
for f in ['l2b/result.as-at-second-look.md','l2b/result.final.md','e/result.final.md']: print(f,'(G3) N′ sentence whole:',flat(EV+f).count(s))
d=open(EV+'third-look/changes-e.sentences.diff',encoding='utf-8').read().split('\n')
print('lines with +:',sum(1 for l in d if l.startswith('+') and not l.startswith('+++')),'; with -:',sum(1 for l in d if l.startswith('-') and not l.startswith('---')))
E=flat(EV+'e/result.final.md')
print('remarks: "(5) *Added after the second looks"',E.count('(5) *Added after the second looks'),'; "its four remarks"',E.count('its four remarks'))
print('"U stands under E1 in both senses"',E.count('U stands under E1 in both senses'),'; "none enters E1 or E2 in both"',E.count('none enters E1 or E2 in both'))
