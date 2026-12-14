# Reader, second look: one spoiled copy of a table (width 4 or 5), by name; written to OUT.
# usage: python -I -B rdr2_spoil5.py TABLE OUT KIND SEED
import json, sys, random, copy
T = json.load(open(sys.argv[1])); OUT = sys.argv[2]; KIND = sys.argv[3]; rng = random.Random(int(sys.argv[4]))
J = T
gk = sorted(k for k in T["G"] if k != "[]"); pk = sorted(T["Phi"])
def mirror_key(k): return json.dumps(sorted([[1 - u, v, z] for (u, v, z) in json.loads(k)]))
if KIND == "G-pair":            # one entry of G with its mirror image
    k = rng.choice(gk); d = rng.choice([1, -1, 7, -7, 500, -500]); J["G"][k] += d; J["G"][mirror_key(k)] -= d
elif KIND == "G-alone":
    k = rng.choice(gk); J["G"][k] += 1
elif KIND == "Phi":
    k = rng.choice(pk); J["Phi"][k] += rng.choice([1, -1, 9, -9, 3000, -3000])
elif KIND == "Phi-up":          # one entry raised by one: the filling that ends there may still pass, the one that starts there may not
    k = rng.choice(pk); J["Phi"][k] += 1
elif KIND == "Lambda-less":
    J["Lambda"] -= 1
elif KIND == "Lambda-more":
    J["Lambda"] += 1
elif KIND == "G-key-gone":
    del J["G"][gk[77]]
elif KIND == "Phi-key-gone":
    del J["Phi"][pk[len(pk) // 2]]
elif KIND == "slices-changed-over":      # Phi(a, b) put at the key of (b, a): the order of the slices
    J["Phi"] = {json.dumps(sorted([[x, 1 - t, z] for (x, t, z) in json.loads(k)])): v for k, v in T["Phi"].items()}
elif KIND == "faces-changed-over":       # Phi of the state with x and z changed over
    J["Phi"] = {json.dumps(sorted([[z, t, x] for (x, t, z) in json.loads(k)])): v for k, v in T["Phi"].items()}
elif KIND == "G-read-backwards":         # G(d) put at the key of d with v -> 2 - v
    J["G"] = {json.dumps(sorted([[u, 2 - v, z] for (u, v, z) in json.loads(k)])): v_ for k, v_ in T["G"].items()}
elif KIND == "G-negated":
    J["G"] = {k: -v for k, v in T["G"].items()}
elif KIND == "Phi-plus-5":               # must pass
    J["Phi"] = {k: v + 5 for k, v in T["Phi"].items()}
elif KIND == "Phi-negated":
    J["Phi"] = {k: -v for k, v in T["Phi"].items()}
elif KIND == "float":
    J["Phi"][pk[5]] = float(J["Phi"][pk[5]])
elif KIND == "Phi-pos-down":       # an entry above 0 lowered by one: the filling that raised it there must now fail
    k = rng.choice([k for k in pk if T["Phi"][k] > 0]); J["Phi"][k] -= 1
elif KIND == "unspoiled":
    pass
else:
    raise SystemExit("no such kind")
json.dump(J, open(OUT, "w"))
