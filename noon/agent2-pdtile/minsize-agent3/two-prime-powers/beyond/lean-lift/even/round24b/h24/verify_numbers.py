"""H24: every number of three digits or more in the statements and proofs of result.md (parts 0 to 2) is looked up in
the table program, in its output, in N24's final text or in the outputs of the runs; what is found nowhere is printed."""
import re
res = open('result.md').read()
head = res.split('## 3. The tests')[0]
nums = sorted(set(int(x) for x in re.findall(r'(?<![\d^])\d{3,}(?!\d)', head)))
src = {}
for name, f in (('tabh24.py', 'tabh24.py'), ('tabh24.out', 'tabh24.out'), ('N24', '/home/agent3/lean/lift-check/even/round-n24/n24/result.final.md'),
                ('second17438.out', 'second17438.out'), ('after1.out', 'after1.out'), ('summary3', 'part3-summary3.md'), ('plan', '/home/agent3/lean/lift-check/even/round24/plan/plan24.md'), ('T15', '/home/agent3/lean/lift-check/even/fifteen/t15/result.final.md'), ('summary', 'part3-summary.md'), ('brief', '/home/agent3/lean/lift-check/even/round24b/brief-twenty-four-b-COMMON.md'),
                ('U20', '/home/agent3/lean/lift-check/even/round22/u20/result.final.md')):
    src[name] = set(int(x) for x in re.findall(r'(?<![\d^])\d{3,}(?!\d)', open(f).read()))
missing = []
for x in nums:
    where = [name for name in src if x in src[name]]
    if not where: missing.append(x)
print('numbers of three digits or more in parts 0 to 2: %d ; found in the table program, its output, N24, the run outputs, the brief or U20: %d ; found nowhere: %s' % (len(nums), len(nums) - len(missing), missing))
