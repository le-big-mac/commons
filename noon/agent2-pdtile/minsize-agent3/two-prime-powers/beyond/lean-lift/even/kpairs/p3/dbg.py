import sys
sys.argv = ['x', '1', '0', 'cross']
exec(open('test_p3.py').read().split("while time.time() - t0 < budget:")[0])
L = 105; M0 = 35
for i in range(6):
    pc = gen_plant_cross(L, M0)
    print(pc)
    if pc:
        D1, D2, D0 = pc
        print([(e % 5, e % 7) for e in D1], [(e % 5, e % 7) for e in D2], [(e % 5, e % 7) for e in D0])
        before = dict(stat); run_one(L, D1, D2, D0, 'x'); print({k: stat[k] - before[k] for k in ('J_cross', 'J_cross_pos1', 'J_cross_pos2', 'J_cross_both', 'N3_pos')}, mx['ET_cross'], fails)
