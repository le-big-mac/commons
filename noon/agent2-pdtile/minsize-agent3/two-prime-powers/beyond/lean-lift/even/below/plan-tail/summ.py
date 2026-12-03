# summ.py : read table-MODE.tsv and print: does every even size close, least room by ranges of m, where; odd sizes by ranges.
import sys
RANGES = [(26, 38), (40, 48), (50, 60), (62, 98), (100, 198), (200, 298), (300, 400)]
for mode in sys.argv[1:]:
    ev, od = [], []
    for line in open('table-%s.tsv' % mode):
        if line.startswith('#'):
            continue
        c = line.rstrip('\n').split('\t')
        m = int(c[0])
        if m % 2 == 0:
            ev.append(dict(m=m, npz=float(c[3]), row=c[4], by=c[5], E=float(c[6]), S=float(c[7]), III=float(c[8]),
                           share=float(c[10]), closes=c[11], room=float(c[12]), o=float(c[13]), roomo=float(c[14]),
                           n99=int(c[15]), nab=int(c[16])))
        else:
            od.append(dict(m=m, uM=float(c[3]), bM=float(c[5]), at=c[6], osM=float(c[9]), osat=c[10]))
    fails = [e['m'] for e in ev if e['closes'] != 'closes']
    print('MODE %s: even sizes %d..%d: %d sizes, fail at: %s' % (mode, ev[0]['m'], ev[-1]['m'], len(ev), fails if fails else 'none'))
    print('  range      largest share  at m  largest row      least room   most rows>=99%  rows above   NP/Z at that m   o=(X-Z)/Z  room for o')
    for lo, hi in RANGES:
        part = [e for e in ev if lo <= e['m'] <= hi]
        if not part:
            continue
        w = max(part, key=lambda e: e['share'])
        print('  %3d..%3d   %.5f       %3d   %-16s %8.5f     %3d             %3d          %.5f          %.5f    %.5f' % (
            lo, hi, w['share'], w['m'], w['row'], w['room'], max(e['n99'] for e in part), sum(e['nab'] for e in part),
            w['npz'], w['o'], w['roomo']))
    w = max(ev, key=lambda e: e['share'])
    print('  ALL: largest share %.5f at m = %d, row %s (least room %.5f of the bound)' % (w['share'], w['m'], w['row'], w['room']))
    print('  odd sizes: range, U/M (first, last), b/M (largest, at; last), os/M (largest, at; last)')
    for lo, hi in [(25, 39), (41, 99), (101, 199), (201, 299), (301, 399)]:
        part = [e for e in od if lo <= e['m'] <= hi]
        if not part:
            continue
        wb = max(part, key=lambda e: e['bM'])
        wo = max(part, key=lambda e: e['osM'])
        print('  %3d..%3d  U/M %.6f -> %.6f;  b/M max %.6f at %d %s, last %.6f %s;  os/M max %.6f at %d %s, last %.6f %s' % (
            lo, hi, part[0]['uM'], part[-1]['uM'], wb['bM'], wb['m'], wb['at'], part[-1]['bM'], part[-1]['at'],
            wo['osM'], wo['m'], wo['osat'], part[-1]['osM'], part[-1]['osat']))
    mono = all(od[i]['uM'] >= od[i + 1]['uM'] for i in range(len(od) - 1))
    print('  U/M decreasing over all odd sizes of the run:', mono)
    print()
