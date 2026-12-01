"""R1084: the planner's best multiset of the row (10,8,4): its pairs by 3-adic position and residues modulo 35."""
import sys
P = [1237, 2533, 4641, 5294, 5580, 6259, 6421, 6948, 7257, 8210, 8235]
for p in sorted(P, key=lambda p: (p % 3, p % 9, p % 27, p % 81, p % 243)):
    print(p, 'mod 3,9,27,81,243:', p % 3, p % 9, p % 27, p % 81, p % 243, ' mod 5:', p % 5, ' mod 7:', p % 7, ' mod 35:', p % 35)
