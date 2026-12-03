from math import comb, isqrt
m = 26; Z = comb(26, 13)
print("room at 26 outside sum 0:", isqrt((1 << 52) // 26) - Z, " row (23,3) with trivial os(23): III", 2 * 947100, "+ N'", int(0.0046355 * 2 ** 26) + 1, "=", 2 * 947100 + int(0.0046355 * 2 ** 26) + 1)
