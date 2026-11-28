from r_mitm import K_other_all
D = [91, 35, 42, 63, 84, 15, 30, 45, 60, 75, 90]
print("Z_105", sorted(D), "residues mod 3:", sorted(x % 3 for x in D), ": K_other by all signings =", K_other_all(105, D), "; U2 predicts f_3 + f_5 + f_7 = 21/32 (the set {3,5,7} is lost); family 337/512")
