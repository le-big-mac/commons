# heavy rows (x, y, z), x -> infinity with y >= z even and fixed: the Rules with "+D" give, in units of C(m, m/2),
#   excess(row) -> e0(y,z) + g(y,z)*u + nu*load(y,z),   e0 = c_(y+z) - 2 c_y c_z + beta_y beta_z,  g = beta_y beta_z,
# where u is the excess allowed for the class x.  Fixed point u* = (e0 + nu*load)/(1 - g).  Room: sqrt(pi/2) - 1.
# beta_r exact for r <= 24 (T24's "Given").  Floating point; a planning aid, not a proof.
from math import comb, pi, sqrt
b = dict(zip(range(1, 25), [0, 2, 2, 6, 8, 22, 28, 78, 96, 292, 344, 1078, 1260, 4046, 4654, 15218, 17394, 57604, 65526, 219190, 248462, 836930, 947100, 3206110]))
NPx = dict(zip(range(2, 25, 2), [0, 0, 0, 0, 2, 8, 34, 136, 544, 2178, 8206, 30928]))
c = lambda r: comb(r, r // 2) / 2 ** r
beta = lambda r: b[r] / 2 ** r
rows = []
for nu in (0.0116, 0.025, 0.04):
    out = []
    for y in range(2, 23, 2):
        for z in range(2, y + 1, 2):
            if y + z > 24: continue
            e0 = c(y + z) - 2 * c(y) * c(z) + beta(y) * beta(z); g = beta(y) * beta(z)
            npyz = NPx[y + z] / 2 ** (y + z)          # in units of c_m when multiplied by M(x)/2^x = c_x ~ c_m
            tY = nu * NPx[y + z] / 2 ** (z + 1); tZ = nu * NPx[y + z] / 2 ** (y + 1)
            uX = nu * min(c(y), c(z)); uY = min(nu * c(z), npyz, tY); uZ = min(nu * c(y), npyz, tZ)
            D = min(nu, tY, tZ)
            load = nu + uX + uY + uZ + D
            out.append(((e0 + load) / (1 - g), y, z, e0, g, load))
    out.sort(reverse=True)
    print(f"nu = {nu}: room {sqrt(pi/2)-1:.4f}; the largest fixed points u* over even y >= z with y + z <= 24:")
    for u, y, z, e0, g, load in out[:6]:
        print(f"   (y,z) = ({y},{z}): u* = {u:.4f}   e0 = {e0:.4f}, g = {g:.4f}, the terms with nu together {load:.4f}")
    u22 = [t for t in out if (t[1], t[2]) == (2, 2)][0]
    print(f"   (y,z) = (2,2): u* = {u22[0]:.4f}")
