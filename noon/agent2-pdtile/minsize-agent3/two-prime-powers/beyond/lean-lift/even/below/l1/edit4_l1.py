# edit4_l1.py : w60_l1.py takes the bound T of the listing as an argument (60 if none); the tail terms follow T.
s = open("w60_l1.py").read()
n = len(s)
s = s.replace("import time\n", "import sys, time\n", 1)
s = s.replace("T = 60\n", "T = int(sys.argv[1]) if len(sys.argv) > 1 else 60\nassert T % 3 == 0\n", 1)
s = s.replace('''a61 = Fr(1, 2 ** 19) / CB_DN * 120 * sqrt_up(PI_UP * 121)
ratio = (1 / CB_DN) * Fr(61, 60) * sqrt_up(Fr(123, 121))''', '''a61 = Fr(1, 2 ** (T // 3 - 1)) / CB_DN * 2 * T * sqrt_up(PI_UP * (2 * T + 1))     # a_(T+1), T a multiple of 3
ratio = (1 / CB_DN) * Fr(T + 1, T) * sqrt_up(Fr(2 * T + 3, 2 * T + 1))''')
s = s.replace('''print("(2) main terms k <= 60: <= %.7f; a_61 < %.6e, ratio < %.6f, T60 < %.6f; C60(201) <= %.6f; <= 0.85: %s" % (''',
              '''print("(2) main terms k <= T: <= %.7f; a_(T+1) < %.6e, ratio < %.6f, tail terms < %.6f; C_T(201) <= %.6f; <= 0.85: %s" % (''')
s = s.replace('''print("    W_60 = %.15f; W < W_60 + 7.7*2^(-20) = %.9f; < 0.190110 by the listing alone: %s" % (float(W60), float(W60 + Fr(77, 10) / 2 ** 20), W60 + Fr(77, 10) / 2 ** 20 < Fr(190110, 10 ** 6)))''',
              '''print("    W_T = %.15f; W < W_T + 7.7*2^(-T/3) = %.9f; < 0.190110 by the listing alone: %s" % (float(W60), float(W60 + Fr(77, 10) / 2 ** (T // 3)), W60 + Fr(77, 10) / 2 ** (T // 3) < Fr(190110, 10 ** 6)))''')
assert len(s) != n and "T // 3 - 1" in s and "C_T(201)" in s and "W_T =" in s
open("w60_l1.py", "w").write(s)
