# showdef.py -- prints the sentences of sa's part 1 that define N' (read only).
import re
t = open('/home/agent3/lean/lift-check/even/below/sa/result.final.md', encoding='utf-8').read()
a = t.index('## 1. Setting and words'); z = t.index('## 2. The statements')
part = t[a:z]
for m in re.finditer(r"N′\(B\)", part):
    print(part[max(0, m.start() - 250): m.start() + 350].replace('\n', ' '))
    print('-----')
    break
print(len(re.findall(r"N′\(B\)", part)))
