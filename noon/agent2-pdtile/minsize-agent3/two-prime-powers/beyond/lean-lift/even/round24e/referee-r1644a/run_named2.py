# Remark M (b): the two kinds of signings that the map's formula does not count, built from the text's description
# (my own 3-parts), and the multiset M3 of the text (a by-product: Statement 12 is the other referee's).
import sys, time
import refcnt as rc, rowlib as rl
out = open('run_named2.out', 'w')
t0 = time.time()
def show(nm, r):
    print(nm, round(time.time() - t0, 1), 's', r); sys.stdout.flush()
# five and five under (6,6,4,4,4), y = z = (1,1,2,0,0): each class of six = four of C in four classes modulo 25, and one
# element of Y and one of Z in the fifth
items = []
for cl in (0, 1):
    items += [('C', cl + 5 * d) for d in (0, 1, 2, 3)] + [('Y', cl + 5 * 4), ('Z', cl + 5 * 4)]
items += [('Y', 2), ('Y', 2), ('Z', 2), ('Z', 2)] + [('C', 3)] * 4 + [('C', 4)] * 4
C = [rc.crt([0, r], [3, 25]) for k, r in items if k == 'C']; Y = [rc.crt([1, r], [3, 25]) for k, r in items if k == 'Y']; Z = [rc.crt([2, r], [3, 25]) for k, r in items if k == 'Z']
r = rl.analyze(75, C, Y, Z, 'five and five under (6,6,4,4,4), Z_75', out); show('five-and-five Z_75', r)
assert r['first'] == {75: 288}, r['first']
# the same with the class of six of Y, Z different at the second level (Y in digit 4, Z in digit 3 with a C element): control
# the family at 3*5*7 under (8,4,4,4,4), y = z = (1,1,1,1,0)
c5 = [0]*6 + [1]*2 + [2]*2 + [3]*2 + [4]*4; c7 = [4,5,0,0,1,1] + [4,5] + [4,5] + [4,5] + [0,1,2,3]
y5 = [0,1,2,3]; y7 = [6,6,6,6]; z5 = [0,1,2,3]; z7 = [6,6,6,6]
C = [rc.crt([0, a, b], [3, 5, 7]) for a, b in zip(c5, c7)]; Y = [rc.crt([1, a, b], [3, 5, 7]) for a, b in zip(y5, y7)]; Z = [rc.crt([2, a, b], [3, 5, 7]) for a, b in zip(z5, z7)]
r = rl.analyze(105, C, Y, Z, 'the family at 3*5*7 under (8,4,4,4,4), y = z = (1,1,1,1,0), Z_105', out); show('X1-like Z_105', r)
assert r['first'] == {105: 8}, r['first']
# M3
C = [9483, 9483, 20199, 20199, 54432, 54432, 71205, 71205, 76359, 76359, 88698, 88698, 90162, 90162, 90900, 90900]
Y = [20656, 20656, 71686, 71686]; Z = [93071] * 4
r = rl.analyze(93555, C, Y, Z, 'M3 on Z_93555', out); show('M3', r)
assert r['bad'] == 3204974 and r['out'] == 500818 and (r['E'], r['SN'], r['IIIo'], r['Np']) == (382096, 8706, 79488, 30528)
print('all three as the text says')
