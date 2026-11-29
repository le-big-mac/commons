# sums over the author's outputs (read only), against the sentences of its part 3
import json, sys, os
d = sys.argv[1]
runs = ["run-eq-11.out", "run-h7-23.out", "run-main-12.out", "run-other-21.out", "run-sq-41.out", "run-tree-22.out", "run-unif-34.out", "run-y-13.out"]
tot = {}
for f in runs:
    r = json.load(open(os.path.join(d, f)))
    for k in ("multisets", "split_13_1_1", "with_4654", "with_i_to_vi", "Y_nonempty", "Y7_20_heavy7", "Y7_20_not_heavy7", "Y5_32", "Y5_30", "Y11_2", "N7_254", "failures", "heavy5_heavy7", "heavy5_heavy7_apart", "N11_20", "N13_6"):
        tot[k] = tot.get(k, 0) + r.get(k, 0)
print("author's eight main runs, sums:", tot)
for f in ("runb-main-63.out", "runb-nbr-61.out", "runb-y-62.out", "run-c14-31.out", "run-c14tree-32.out"):
    r = json.load(open(os.path.join(d, f)))
    print(f, {k: r.get(k) for k in ("multisets", "split_13_1_1", "heavy5_with_Y11", "heavy7_u_in_S7", "with_i_to_vi", "with_4654", "max_count", "failures", "N5p_32", "N5p_30", "N7p_20_with_8_1", "N7p_20_with_5_4", "N11p_2", "max_Nprime") if k in r})
