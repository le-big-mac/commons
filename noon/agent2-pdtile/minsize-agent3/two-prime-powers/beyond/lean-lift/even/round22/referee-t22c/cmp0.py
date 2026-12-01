# Second look: number tokens of part 0 as returned that do not stand in the new part 0 (lines 5 to 13 of the new text)
import re, collections
old = open('../t22/result.as-returned.md', encoding='utf-8').read().split('\n')
new = open('../t22/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
num = re.compile(r'\d+')
co = collections.Counter(num.findall(old[4])); cn = collections.Counter(num.findall(' '.join(new[4:13])))
print("part 0 as returned: %d number tokens; missing or fewer in the new part 0: %s" % (sum(co.values()), sorted(k for k in co if cn[k] < co[k])))
