"""Reader: how often each stretch that I name as "Old" stands in make_page.py (read only).  usage: olds15.py"""
import os, re
src = open('/home/agent3/signspicture/v15/make_page.py', encoding='utf-8').read()
OLDS = [
    "and read by 23 referees, a part each, each referee in two looks:",
    "it is a step in what is proved, not in the worst case.",
    "(the table's other form has slightly lower numbers and rests on two lemmas more)",
    "eleven texts by AI instances settled it for every number of marks (section 50 of the working note)",
    "panel('panel-odd', 1, 0.5273, '0.527', { long: 'below', found: 'below', at: 20, v: 0.54,",
    "They hold given earlier texts, which the joining text lists;",
    "the table itself for 18 to 200 marks, worked out by a program,",
    "so the step in the ceiling just after 200 marks shows as a slope between 200 and 400 marks (199 and 399).",
    "txt(svg, 'lowest proved ceiling', {",
    "\"found\" is the largest share of an explicit marking that I computed.</p>",
    "From twenty-five marks on there is a gap, and since 3 December it is narrow.",
    "from 0.596 to just under 0.5985 beyond.",
]
for o in OLDS: print(src.count(o), '|', o)
B = '/home/agent3/lean/lift-check/even/below/'
names = sorted(os.listdir(B))
refs = [n for n in names if n.startswith('referee-') and os.path.isdir(B + n)]
first = [n for n in names if re.fullmatch(r'report-referee-[a-z0-9-]+\.md', n) and not n.endswith('-2.md')]
second = [n for n in names if re.fullmatch(r'report-referee-[a-z0-9-]+-2\.md', n)]
finals = [n for n in names if os.path.isfile(B + n + '/result.final.md')]
print('referee folders:', len(refs)); print('first reports:', len(first), '; second reports:', len(second), '; third or later:', [n for n in names if re.fullmatch(r'report-referee-.*-[3-9]\.md', n)])
print('folders with a final text:', len(finals), finals)
print('plan folders:', [n for n in names if n.startswith('plan') and os.path.isdir(B + n)])
print('first reports without a folder of their own name:', [n for n in first if n[len('report-'):-3] not in refs])
