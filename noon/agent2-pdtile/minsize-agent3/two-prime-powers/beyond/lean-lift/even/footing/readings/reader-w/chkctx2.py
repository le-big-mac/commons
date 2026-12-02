"""Reader of the words, round sec49: contexts of the 11 namings that both instances' graphs have, the picture lacks, nobody read."""
import json, io, os
F = os.path.expanduser('~/lean/lift-check/even/footing/')
g3 = json.load(io.open(F + 'trace/graph3.json', encoding='utf-8'))
W = [('O21', 'N2'), ('O23', 'T12'), ('O23', 'T16'), ('R1086', 'N1'), ('R20a', 'R18a'), ('R866', 'N1'), ('T15', 'N2'), ('T17', 'N2'), ('T24', 'R14a'), ('T24', 'R8'), ('W18', 'T12')]
for a, b in W:
    c = g3['ctx'].get('%s>%s' % (a, b)); print('==', a, '->', b, '(%d stretch(es))' % len(c))
    for x in c[:2]: print('     ', x[0], '|', x[1][:60], '|', x[2][:330])
