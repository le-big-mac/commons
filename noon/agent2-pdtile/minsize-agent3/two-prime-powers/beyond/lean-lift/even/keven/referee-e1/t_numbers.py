# Second look: every number in the item "By the referee's report" of section 3 and in the head paragraph, against the saved report.
import re
rep = open('report-referee-e1.md').read()
new = open('e1/result.md').read().split('\n')
i0 = next(i for i, ln in enumerate(new) if ln.startswith("- **By the referee's report**"))
i1 = next(i for i, ln in enumerate(new) if ln.startswith("- **Not tested by enumeration by MY programs**"))
block = '\n'.join(new[i0:i1]) + '\n' + next(ln for ln in new if ln.startswith("**Status after the referee's report"))
nums = re.findall(r'\d[\d,]*(?:[./]\d+)*', block)
nums = [n.rstrip(',.') for n in nums]
missing = sorted(set(n for n in nums if n not in rep), key=lambda s: (len(s), s))
print("numbers in the two passages:", len(nums), " different:", len(set(nums)), " not in the saved report:", missing)
