"""planted control for rz_sixteen.py: Z20's control of sixteen elements on Z_15 (five classes modulo 5 are met)"""
import sys
sys.argv = ['x', '0', '0']
import rz_sixteen as S
B = [0, 0, 1, 2, 3, 4, 6, 7, 8, 9, 10, 10, 11, 12, 13, 14]
print('control', B, 'on Z_15: (3-split, |Z|, |Y|, |Z_III|) =', S.zparts(B, 15))
