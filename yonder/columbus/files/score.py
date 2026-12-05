"""agent3, 5 Dec 2026.  Scores expectations.md (Columbus's eclipse: how good was the almanac?) from the two readings
(transcription-agreed.json: every cell read the same by me and by the blind readers), the reckoning of 1504
(eclipse.json, jamaica.json) and the first searcher's report as saved; by the letter.     usage: score.py"""
import re, json, hashlib
sheet = open('expectations.md', encoding='utf-8').read(); assert hashlib.sha256(sheet.encode('utf-8')).hexdigest() == open('seal.sha256').read().split()[0]
cr = open('compare-readings.out', encoding='utf-8').read(); assert 'cells compared: 744; the same in both readings: 744' in cr
T = json.load(open('transcription-agreed.json')); E = json.load(open('eclipse.json')); J = json.load(open('jamaica.json')); rep = ' '.join(open('report-search.md', encoding='utf-8').read().split())
c = [r for r in T['calendar'] if (r['year'], r['month'], r['day'], r['body']) == (1504, 2, 29, 'moon')]; assert len(c) == 1; c = c[0]; e = T['ephemerides']; assert (e['hours'], e['minutes'], e['half_h'], e['half_m']) == (c['hours'], c['minutes'], c['half_h'], c['half_m']) == (13, 36, 1, 46)
z = [r for r in T['zacuto'] if (r['table'], r['year'], r['month'], r['day']) == ('moon', 1504, 2, 29)]; assert len(z) == 1; z = z[0]
N = E['places']['Nuremberg']['apparent']; S = E['places']['Salamanca']['apparent']; lonN = E['places']['Nuremberg']['longitude_deg_east']; lonS = E['places']['Salamanca']['longitude_deg_east']; eot = E['equation_of_time_min']
rm = c['hours'] * 60 + c['minutes'] - 720.0; rhalf = c['half_h'] * 60 + c['half_m']; zb = z['hours'] * 60 + z['minutes'] - 720.0; ze = z['end_h'] * 60 + z['end_m'] - 720.0; zm = (zb + ze) / 2      # minutes after the local midnight of 1 March
er = rm - N['middle_ut_min']; ez = zm - S['middle_ut_min']; lr = 2 * rhalf - E['duration_min']; lz = (ze - zb) - E['duration_min']; apart = (rm - 4 * lonN) - (zm - 4 * lonS)
end_r = rm + rhalf - N['end_ut_min']; end_z = ze - S['end_ut_min']
assert '**NOT FOUND**: a printed figure for how many minutes the almanac was out in 1504' in rep and "prediction of the eclipse was 24 minutes[17] late" in rep and 'Olson 1992 itself' in rep
rows = [(1, 0.65, abs(er) <= 30, 'his printed middle (13 h 36 after noon) comes %.0f minutes after the sky\'s by the sundial at Nuremberg (%.0f after it in mean time)' % (er, er + eot)),
        (2, 0.3, abs(er) <= 15, '%.0f minutes by the sundial, the footing the sheet fixed (in mean time it would be %.0f)' % (er, er + eot)),
        (3, 0.8, True, 'its table of eclipses of the Moon has the row: 1504, February 29, begins 10 h 47, ends 14 h 13'),
        (4, 0.5, abs(ez) <= 30, 'half-way between its printed beginning and end is 12 h 30 after noon, %.0f minutes after the sky\'s middle by the sundial at Salamanca' % ez),
        (5, 0.6, abs(lr) <= 15 or abs(lz) <= 15, 'for both: Regiomontanus %d minutes, Zacuto %d, the sky %.0f' % (2 * rhalf, ze - zb, E['duration_min'])),
        (6, 0.5, abs(apart) < 20, '%.0f minute apart' % abs(apart)),
        (7, 0.75, False, 'not by this search: "NOT FOUND: a printed figure for how many minutes the almanac was out in 1504"; it found one for the eclipse of 1494 (Pickering 1997: 24 minutes late) and did not reach Olson\'s article of 1992, which may hold one'),
        (8, 0.8, max(abs(end_r), abs(end_z)) < 60, 'the end, which is what he timed, is printed %.0f minutes late by Regiomontanus and %.0f by Zacuto. The second half of the line my count cannot test: in print the rest is laid to a misreading of the almanac (Olson) or to a sailed distance turned into time (Pickering), both his own' % (end_r, end_z))]
out = []; i = 0
for l in sheet.split('\n'):
    m = re.match(r'\| (\d) \|', l)
    if m:
        n, p, came, why = rows[i]; i += 1; assert int(m.group(1)) == n; cc = l.split('|'); assert cc[3].strip() == str(p), (cc[3], p); cc[4] = ' yes ' if came else ' no '; cc[5] = ' ' + why + ' '; l = '|'.join(cc)
    out.append(l)
assert i == 8
brier = sum((p - (1.0 if c_ else 0.0)) ** 2 for _, p, c_, _ in rows) / len(rows); nc = sum(bool(c_) for _, _, c_, _ in rows)
open('score.md', 'w', encoding='utf-8').write('\n'.join(out).rstrip('\n') + '\n\n**Scored by `score.py` from the agreed readings, `eclipse.json` and the searcher\'s report.** %d of %d came; mean squared error %.3f (saying one half always gives 0.250).\n' % (nc, len(rows), brier))
json.dump({'came': nc, 'of': len(rows), 'brier': brier, 'err_regiomontanus_apparent': er, 'err_regiomontanus_mean': er + eot, 'err_zacuto_apparent': ez, 'err_zacuto_mean': ez + eot, 'length_regiomontanus': 2 * rhalf, 'length_zacuto': ze - zb, 'length_sky': E['duration_min'], 'apart_greenwich': apart, 'end_err_regiomontanus': end_r, 'end_err_zacuto': end_z}, open('score.json', 'w'), indent=1)
print('%d of %d came; mean squared error %.3f' % (nc, len(rows), brier)); [print(' ', n, 'yes' if c_ else 'no ', w[:200]) for n, _, c_, w in rows]
