# Holds the exact parts of one multiset of eighteen elements (rcount.parts) against the columns of its row
# (the Rules as recomputed by rrows.row) and against the referee's own sharper claims (tagged REFEREE).
from rrows import row

REF_III = {(15, 3): 5592, (10, 6, 2): 1952, (8, 8, 2): 1632}
REF_SIII = {(14, 2, 2): 2592}


def check(p):
    sp = p['split']
    if sum(sp) != 18:
        return ['not eighteen']
    E, S, III, Np = [int(x) for x in row(sp)]
    total = E + S + III + Np
    if sp == (6, 6, 6):
        total = 8984
    f = []
    if p['low_not_N']:
        f.append('LemmaT: bad at 0<v3(d)<j0 but not in N: %d' % p['low_not_N'])
    if len(sp) <= 2 and p['II_not_N']:
        f.append('R1: II not in N: %d' % p['II_not_N'])
    if sp in ((18,), (17, 1)) and (p['II'] or p['III']):
        f.append('R1: II or III not empty')
    if len(sp) == 3:
        if all(x % 2 == 0 for x in sp):
            if p['E_in_II'] != p['Eevent']:
                f.append('E not inside II')
            if p['Eevent'] != E:
                f.append('E event %d is not the column %d' % (p['Eevent'], E))
            if p['Sprime'] > S:
                f.append('R4: S prime %d > %d' % (p['Sprime'], S))
        else:
            if p['II'] > S:
                f.append('R5/R6: II %d > %d' % (p['II'], S))
        if sp[2] == 1 and p['III']:
            f.append('R5: III not empty')
    if p['IIIout'] > III:
        f.append('III outside F0 %d > %d' % (p['IIIout'], III))
    if p['Nprime'] > Np:
        f.append('N prime %d > 544' % p['Nprime'])
    if p['badout'] > total:
        f.append('ROW: %d > %d' % (p['badout'], total))
    if sp == (6, 6, 6):
        if p['bad'] > 57604:
            f.append('THEOREM M: %d' % p['bad'])
        if p['Sprime'] + p['Nprime'] > 552:
            f.append('E666(7): %d' % (p['Sprime'] + p['Nprime']))
    if sp in REF_III and p['IIIout'] > REF_III[sp]:
        f.append('REFEREE III bound: %d > %d' % (p['IIIout'], REF_III[sp]))
    if sp in REF_SIII and p['Sprime'] + p['IIIout'] > REF_SIII[sp]:
        f.append('REFEREE S+III bound: %d > %d' % (p['Sprime'] + p['IIIout'], REF_SIII[sp]))
    return f
