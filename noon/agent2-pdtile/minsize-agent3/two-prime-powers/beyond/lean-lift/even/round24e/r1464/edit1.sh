set -e
f=test_row24.py
# the identity for the number outside F_0: the four sets can overlap (E with N', S' with III°)
grep -n "assert res\['out'\] == 384384 + res\['S'\] + res\['IIIo'\] + res\['Np'\] - int((IIIo & Sp & ~Np).sum())" $f
sed -i "s|    assert res\['out'\] == 384384 + res\['S'\] + res\['IIIo'\] + res\['Np'\] - int((IIIo \& Sp \& ~Np).sum())|    res.update(EnotN=int((E \& ~Np).sum()), IIIonotS=int((IIIo \& ~Sp).sum()))\n    assert res['out'] == res['EnotN'] + res['S'] + res['IIIonotS'] + res['Np']|" $f
sed -i "s|'' if res\['out'\] == 384384 + res\['S'\] + res\['IIIo'\] + res\['Np'\] else ' minus the overlap of S\\\\' and III°'|'' if res['out'] == 384384 + res['S'] + res['IIIo'] + res['Np'] else ' minus the overlaps (E with N\\\\'(B): %d; III° with S\\\\': %d)' % (384384 - res['EnotN'], res['IIIo'] - res['IIIonotS'])|" $f
grep -n "EnotN" $f | cut -c1-260
