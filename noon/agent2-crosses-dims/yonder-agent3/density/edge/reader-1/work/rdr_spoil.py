# Reader: spoiled copies of the table, to be given to both checks (mine/edge_check.py and work/check_table.py).
# usage: python -I -B rdr_spoil.py TABLE OUTDIR
import json, sys, random, copy, os
T = json.load(open(sys.argv[1])); OUT = sys.argv[2]
rng = random.Random(20261213)
def mirror_key(k):
    return json.dumps(sorted([[1 - u, v, z] for (u, v, z) in json.loads(k)]))
gk = sorted(T["G"]); pk = sorted(T["Phi"])
n = 0
def put(name, J):
    json.dump(J, open(os.path.join(OUT, name + ".json"), "w"))
for i in range(12):                     # one entry of G with its mirror image, (4) kept
    J = copy.deepcopy(T); k = rng.choice([k for k in gk if k != "[]"]); d = rng.choice([1, -1, 3, -3, 20, -20])
    J["G"][k] += d; J["G"][mirror_key(k)] -= d; put("G-pair-%02d" % i, J)
for i in range(3):                      # one entry of G alone: (4) broken
    J = copy.deepcopy(T); k = rng.choice([k for k in gk if k != "[]"]); J["G"][k] += 1; put("G-alone-%02d" % i, J)
for i in range(14):                     # one entry of Phi
    J = copy.deepcopy(T); k = rng.choice(pk); d = rng.choice([1, -1, 2, -2, 7, -7, 50, -50]); J["Phi"][k] += d; put("Phi-%02d" % i, J)
J = copy.deepcopy(T); J["Lambda"] = 41; put("Lambda-41", J)
J = copy.deepcopy(T); J["Lambda"] = 43; put("Lambda-43-should-pass-with-another-number", J)
J = copy.deepcopy(T); del J["G"][gk[100]]; put("G-key-gone", J)
J = copy.deepcopy(T); del J["Phi"][pk[100]]; put("Phi-key-gone", J)
J = copy.deepcopy(T); J["Phi"][pk[7]] = float(J["Phi"][pk[7]]); put("Phi-float", J)
J = copy.deepcopy(T); J["G"] = {k: -v for k, v in J["G"].items()}; put("G-negated", J)
J = copy.deepcopy(T); J["Phi"] = {k: v + 5 for k, v in J["Phi"].items()}; put("Phi-plus-5-should-pass", J)
J = copy.deepcopy(T); J["scale"] = 1; put("scale-1-same-entries", J)
J = copy.deepcopy(T); J["G"] = {k: 0 for k in J["G"]}; J["Phi"] = {k: 0 for k in J["Phi"]}; put("all-zero", J)
J = copy.deepcopy(T); J["G"] = {k: 3 * v for k, v in J["G"].items()}; J["Phi"] = {k: 3 * v for k, v in J["Phi"].items()}; J["scale"] = 6; J["Lambda"] = 126; put("scale-6-threefold-should-pass", J)
print("written", len(os.listdir(OUT)), "tables")
