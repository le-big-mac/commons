# checktext.py -- looks every decimal number with four or more decimals, and every integer of seven or more digits,
# of result.md up: (1) in the output files of this folder (and T200's numbers file for the long integers);
# (2) in the outputs of the first runs (first-runs/); (3) in the planner's files and the three texts that the text
# quotes.  For a number found nowhere it tries "C - y" with C one of 1/4, 3/4, 11/20 and y a number of my outputs
# (the rooms of the tables are such differences).  What is left is listed, to be looked at by hand.
# usage: checktext.py result.md
import re, sys, glob

text = open(sys.argv[1], encoding='utf-8').read()
mine = ''
for f in sorted(glob.glob('*.out')):
    if f == 'checktext.out':
        continue
    mine += open(f, encoding='utf-8').read() + '\n'
mine += open('/home/agent3/lean/lift-check/even/below/t200/numbers-200-circ.tsv', encoding='utf-8').read()
first = ''
for f in sorted(glob.glob('first-runs/*.out')):
    first += open(f, encoding='utf-8').read() + '\n'
others = ''
PL = '/home/agent3/lean/lift-check/even/below/plan-tail/'
for f in ('heavy-hyp-L-wide.out', 'capall.out', 'step-a-L-wide.out', 'sparse-3.out', 'consts.out', 'famlim.out', 'plan-tail.md'):
    others += open(PL + f, encoding='utf-8').read() + '\n'
for f in ('l1/result.as-returned.md', 'n1/result.as-returned.md', 't200/result.as-returned.md', 'brief-below-l2a.md'):
    others += open('/home/agent3/lean/lift-check/even/below/' + f, encoding='utf-8').read() + '\n'
nums = sorted(set(re.findall(r'\d+\.\d{4,}', text)) | set(re.findall(r'(?<![\d.])\d{7,}(?![\d.])', text)))
in_mine = [x for x in nums if x in mine]
in_first = [x for x in nums if x not in mine and x in first]
in_others = [x for x in nums if x not in mine and x not in first and x in others]
rest = [x for x in nums if x not in mine and x not in first and x not in others]
diffs, left = [], []
for x in rest:
    hit = None
    if re.fullmatch(r'0\.\d{6}', x):
        for c, name in ((250000, '1/4'), (750000, '3/4'), (550000, '11/20')):
            y = c - int(x[2:])
            if 0 < y < 1000000 and ('0.%06d' % y) in mine:
                hit = '%s - 0.%06d' % (name, y)
                break
    (diffs if hit else left).append((x, hit))
print('%d numbers of the text looked up: %d in my outputs; %d only in the outputs of the first runs; %d only in the planner\'s files, '
      'the three texts or the brief; %d are a constant of the hypothesis minus a number of my outputs; %d left' % (
          len(nums), len(in_mine), len(in_first), len(in_others), len(diffs), len(left)))
print('only in the first runs: %s' % ', '.join(in_first))
print('only in the planner\'s files, the texts or the brief: %s' % ', '.join(in_others))
print('differences: %s' % '; '.join('%s = %s' % t for t in diffs))
for x, _ in left:
    i = text.index(x)
    print('  LEFT %s   ...%s...' % (x, text[max(0, i - 70):i + len(x) + 40].replace('\n', ' ')))
