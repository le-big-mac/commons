"""Plan for twenty-four elements: the record with a SECOND LEVEL OF 5 in its two classes of six.
The record's elements keep their residues modulo 243, 7 and 11.  Modulo 25: each class of six modulo 5 becomes one
full group (2,1,1,1,1) at the second level of 5, its four single elements being four elements of the class K8 (the
class of eight of C modulo 9), its two other elements one of each class of six of C modulo 9; the classes of four
modulo 5 stay in one class modulo 25.  My expectation BEFORE the run (plan24.md, part 3): 3205822 + 4*72 = 3206110.
usage: build25.py [control|a|b]"""
import sys
import full24
REC = [17205, 31809, 36183, 41358, 42759, 45270, 45826, 55557, 60195, 65846, 66912, 79602]
n0 = 93555; n1 = 243 * 25 * 7 * 11
which = sys.argv[1] if len(sys.argv) > 1 else 'a'
if which == 'control':
    B = sorted(REC + REC)
    full24.analyse(n0, B, 'control (the record as twenty-four single elements, on Z_93555): ')
    sys.exit()
# element -> residue modulo 25
if which == 'a':      # D3 inside K6, D4 inside K6'
    r25 = {(31809, 0): 0, (31809, 1): 5, (36183, 0): 10, (36183, 1): 15,        # four single elements of D1, in K8
           (60195, 0): 2, (60195, 1): 7, (41358, 0): 12, (41358, 1): 17,        # four single elements of D2, in K8
           (45270, 0): 20, (45270, 1): 22,                                       # K6: one element in D1, one in D2
           (66912, 0): 20, (66912, 1): 22,                                       # K6': one element in D1, one in D2
           (55557, 0): 3, (55557, 1): 3, (42759, 0): 3, (42759, 1): 3,           # D3: four elements of K6
           (17205, 0): 4, (17205, 1): 4, (79602, 0): 4, (79602, 1): 4,           # D4: four elements of K6'
           (45826, 0): 1, (45826, 1): 1, (65846, 0): 1, (65846, 1): 1}           # the two small pairs: the fifth class
elif which == 'b':    # D3 and D4 each two of K6 and two of K6'
    r25 = {(31809, 0): 0, (31809, 1): 5, (36183, 0): 10, (36183, 1): 15,
           (60195, 0): 2, (60195, 1): 7, (41358, 0): 12, (41358, 1): 17,
           (45270, 0): 20, (45270, 1): 22, (66912, 0): 20, (66912, 1): 22,
           (55557, 0): 3, (55557, 1): 3, (17205, 0): 3, (17205, 1): 3,
           (42759, 0): 4, (42759, 1): 4, (79602, 0): 4, (79602, 1): 4,
           (45826, 0): 1, (45826, 1): 1, (65846, 0): 1, (65846, 1): 1}
B = []
for (p, k), r in sorted(r25.items()):
    B.append(full24.crt([p % 243, r, p % 7, p % 11], [243, 25, 7, 11]))
assert len(B) == 24
print('variant %s: elements %s' % (which, B))
full24.analyse(n1, B, 'second level of 5, variant %s: ' % which)
