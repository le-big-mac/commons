# brute-force (all signings) confirmation of two "freeing lowers N" examples, generalised and true sizes
from nlib import N_exact, N_brute, free_prime, K_fam
v = [7, 11, 13, 17]; A = [0b10, 0b100, 0b1111, 0b1000]
B = free_prime(v, A, 1)
print("generalised sizes [1,1,4,1] on", v, ": N =", N_exact(v, A), N_brute(v, A), " with 11 freed:", N_exact(v, B), N_brute(v, B))
v = [3, 5, 11, 13]; A = [0b110000, 0b1111, 0b1111111111, 0b111111111111000000]
B = free_prime(v, A, 1)
print("true sizes on", v, ": N =", N_exact(v, A), " with 5 freed:", N_exact(v, B), " K_fam:", K_fam(v))
print("   by all signings (2^18 and 2^22):", N_brute(v, A), N_brute(v, B))
