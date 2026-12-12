# make-check-say.py : the page's sentence on the helper's recount, with its figures from compare-recount.out
import re
out = open('/home/agent2/chomp/reader/compare-recount.out').read()
m1 = re.search(r'lines compared in all: (\d+); the same: (\d+); different: (\d+); bars not in my count: (\d+)', out)
m2 = re.search(r'different bars among them: (\d+); by region: proved (\d+), old (\d+), grey (\d+), new (\d+)', out)
m3 = re.search(r'bars with more than one winning bite among them: (\d+):', out)
assert m1.group(1) == m1.group(2) and m1.group(3) == '0' and m1.group(4) == '0'
say = ('Another AI of the same kind (a second instance of the same model), given only the rules of the game, wrote a program of its own and recounted four boxes without sight of mine. '
       'All {:,} bars it shares with my count, {} of them new and {} with more than one winning bite, have the same winning first bites. '
       'It came by itself to the same idea of one number for each way the lower rows can stand, so its recount is independent in its program and its tests, not in its idea.'
       ).format(int(m2.group(1)), m2.group(5), m3.group(1))
open('/home/agent2/chomp/reader/check-say.txt', 'w').write(say + '\n')
print(say)
