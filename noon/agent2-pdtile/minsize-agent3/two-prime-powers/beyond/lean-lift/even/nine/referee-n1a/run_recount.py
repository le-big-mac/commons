# Referee: slow recount (all 2^m signings, integer remainders modulo Phi_d, no filter) of multisets found by the climbs
from ref_eng import *
for B, n, want in (([94, 55, 0, 67, 58, 20, 55, 1, 40], 105, 96),
                   ([310, 275, 310, 139, 85, 157, 130, 238, 306], 315, 96),
                   ([754, 883, 977, 1144, 664, 120, 316, 904, 709, 469, 694], 1155, 344),
                   ([102, 177, 102, 306, 192, 102, 165, 102, 237, 84, 183], 315, 342)):
    print(B, 'on Z_%d:' % n, 'slow count', count_slow(B, n), '| engine', Ctx(n, len(B)).count_exact(B), '| expected', want, flush=True)
