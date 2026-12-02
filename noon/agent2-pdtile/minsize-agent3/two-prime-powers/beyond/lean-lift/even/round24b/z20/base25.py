"""Z20: the planner's class of twenty with 31848 (the start of round24/plan/climb25.py, variant a), on Z_2025,
and the record's class (residues modulo 5 only), counted by zcnt (my counter) from the definition of Z(C)."""
import sys, time
import zcnt
REC = [17205, 31809, 36183, 41358, 42759, 45270, 55557, 60195, 66912, 79602]
r25a = {(31809, 0): 0, (31809, 1): 5, (36183, 0): 10, (36183, 1): 15, (60195, 0): 2, (60195, 1): 7, (41358, 0): 12, (41358, 1): 17,
        (45270, 0): 20, (45270, 1): 22, (66912, 0): 20, (66912, 1): 22, (55557, 0): 3, (55557, 1): 3, (42759, 0): 3, (42759, 1): 3,
        (17205, 0): 4, (17205, 1): 4, (79602, 0): 4, (79602, 1): 4}
keys = sorted(r25a)
r81 = [((p // 3) % 81) for p, k in keys]
r25 = [r25a[k] for k in keys]
S = zcnt.Signings(20)
t0 = time.time()
C = [zcnt.crt([a, b], [81, 25]) for a, b in zip(r81, r25)]
print('C on Z_2025:', sorted(C))
print('classes modulo 3:', sorted([sorted(x for x in C if x % 3 == r) for r in range(3)], key=len))
res = zcnt.analyse(C, 2025, S)
print('the construction:', res, 'seconds %.1f' % (time.time() - t0))
C0 = [zcnt.crt([a, b % 5], [81, 5]) for a, b in zip(r81, r25)]
res0 = zcnt.analyse(C0, 405, S)
print('the record\'s class on Z_405:', sorted(C0), res0)
