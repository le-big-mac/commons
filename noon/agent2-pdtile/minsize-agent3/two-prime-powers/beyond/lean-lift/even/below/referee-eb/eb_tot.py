import re
tot = 0
for l in open('eb_small.out'):
    m = re.match(r'n = +(\d+) m = +(\d+): multisets with 0: +(\d+);', l)
    if m:
        tot += int(m.group(3))
print('multisets counted in all:', tot)
