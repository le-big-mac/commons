t = open('/home/agent3/lean/lift-check/even/round19/t19/result.as-at-second-look.md').read()
for k, o in enumerate(open('olds.txt').read().split('\n')):
    if o:
        i = t.find(o)
        print(k + 1, 'occurrences:', t.count(o), ' line:', t[:i].count('\n') + 1 if i >= 0 else None, '|', o[:60])
import hashlib
print('sha256 of the text at the second look:', hashlib.sha256(t.encode()).hexdigest()[:16])
