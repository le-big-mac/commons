from fractions import Fraction as F
sig0 = F(14671, 10**6); Kbar = F(1248953, 10**6); b7 = F(905, 4096)
R1p = F(86204, 10**6); L5p = F(172351, 10**6)                 # as printed in section 1
R1u = F(86203703, 10**9) + F(1, 10**9); L5u = F(172350089, 10**9) + F(1, 10**9)   # my sums (list + allowance), rounded up at 1e-9
for name, f in [("OO, 3 or 5 with >= 7", lambda R1, L5: sig0 + R1 + b7*Kbar/4), ("OO, both >= 7", lambda R1, L5: sig0 + R1 + b7*b7*Kbar),
                ("OO (5,5)", lambda R1, L5: sig0 + R1 + 13*Kbar/256), ("OO (3,5)", lambda R1, L5: sig0 + R1 + 3*Kbar/64), ("OO (3,3)", lambda R1, L5: sig0 + R1 + (Kbar - F(1,2))/16),
                ("mixed >= 7", lambda R1, L5: sig0 + R1 + b7*(L5 + F(1,2) + sig0)/2), ("mixed 5", lambda R1, L5: sig0 + R1 + ((L5 + F(1,2) + sig0)/16 + 3*(F(1,2)+sig0)/16)/2),
                ("mixed 3", lambda R1, L5: sig0 + R1 + (F(1,2)+sig0)/8), ("beta >= 7", lambda R1, L5: sig0 + b7*(L5 + F(1,2) + sig0)), ("beta 5", lambda R1, L5: sig0 + (L5 + F(1,2) + sig0)/16 + 3*(F(1,2)+sig0)/16),
                ("Lemma 7: L5 + k1/4", lambda R1, L5: L5 + (L5 + F(1,2) + sig0)/4 - 1), ("Lemma 7: L5 + Kbar/8", lambda R1, L5: L5 + Kbar/8 - 1)]:
    print("%-24s from printed constants %.8f   from unrounded sums %.8f" % (name, float(1 + f(R1p, L5p)), float(1 + f(R1u, L5u))))
print("(1 + record)/2 =", (1 + F(9876481, 8388608))/2, float((1 + F(9876481, 8388608))/2))
print("mixed >= 7 with b(7) = 15/64 of the table: %.6f ; with b7 = 7/32: %.6f" % (float(1 + sig0 + R1p + F(15,64)*(L5p + F(1,2) + sig0)/2), float(1 + sig0 + R1p + F(7,32)*(L5p + F(1,2) + sig0)/2)))
print("unrefined t + W for m = 9, 11, 13: %.6f %.6f %.6f" % (float(F(35,256)+F(13,128)), float(F(63,512)+F(55,512)), float(F(231,2048)+F(119,1024))))
print("mixed >= 7 with the even class of four or more (3/8 in place of 1/2): %.6f" % float(1 + sig0 + R1p + F(3,8)*b7*(L5p + F(1,2) + sig0)))
print("Lemma 7 with 0.163462 (shape (N) of the K_odd base text) in place of Lambda5: %.6f; mixed >= 7 then: %.6f" % (float(F(163462,10**6) + F(1,2) + sig0), float(1 + sig0 + R1p + b7*(F(163462,10**6) + F(1,2) + sig0)/2)))
