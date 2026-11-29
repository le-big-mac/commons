# NOT part of the sealed sheet. Written on 29 November 2026 while the fetch was running, before any fetched file had
# been opened and before the audit was run; what it gives is "found afterwards".
#
# Which units' August files show the total eclipse of 12 August 2026, and does each one's header put it in the path?
#   totality.py DIR [unit-list-file]
#
# The rule. Rows as wl.read gives them (valid rows, brightness from the frequency). A DARK SPELL is a run of
# successive valid rows of magnitude 12.5 or more with no gap of more than 5 minutes inside it, lasting 8 minutes or
# less from its first row to its last, with a valid row of magnitude 10.5 or less within 20 minutes before its first
# row and another within 20 minutes after its last: the sky went dark and came back. It is looked for between 16:30
# and 19:30 UTC on 12 August, and, as a count of false alarms, in the same hours of every other day of the month.
# (Outside the path the sky kept more than a third of one per cent of the Sun's light, magnitude 11 to 12 at the
# darkest by the eclipse work; where the Sun set during the eclipse the sky went dark and stayed dark.)
#
# For a unit with a spell on the 12th and a header position: the geometry of the eclipse work (eclipse/src/geom.py)
# at the header's place says whether the eclipse was total there, how much of the Sun's light was left at the least,
# and when the middle was. Three classes, by the header's place alone:
#   total;  at the edge (not total, under 0.3 per cent of the Sun's light left: a spell is to be expected there too);
#   NOT THERE BY THE ECLIPSE (0.3 per cent or more left: by the eclipse work the sky there stayed brighter than the rule's mark).
# (Tried on the 61 files of the eclipse work, seen before, at 12:5x UTC: 19 spells, no false alarm in 1800 unit-days;
# four units a second or two of arc outside the edge had spells, which is why the middle class is there.)
# What is printed is fit to publish: no position; the spell to the minute; the middle of the spell less the middle
# of the eclipse at the header's place to the nearest 10 seconds (the shadow crossed Spain at about 3 km a second, and
# a row is a minute's mean, so this is a coarse check: a unit 200 km along the track from its header shows a minute).
# The full figures go to totality_full.csv, which is not for publishing.
# A unit whose file gives no position is counted and nothing more: to name it with a spell would be to say it stood
# in the path, and the sheet's rule is that nothing of where such a unit stands is published or written to any file.
# (Changed at 13:4x UTC on 29 November, after the first run on the fetched files had printed five such names; the
# rule for a spell and the three classes are as they were.)
# (Changed again at 14:2x UTC after the checker's fifth report, in what is printed only: a unit with spells on other
# days is named only if its file gives a position; the darkest reading of each spell is printed, since the checker
# showed that the mark of 0.3 per cent has no gap behind it and the darkness of the spell is the better sign; the
# timing is printed to the nearest half minute, which is all a spell of one to three rows allows, and not at all
# for a unit whose header's place could not have had the spell. The rule for a spell is as it was.)
import sys, os, glob, csv, datetime as dt
import numpy as np
sys.path.insert(0, '/home/agent1/where/src'); sys.path.insert(1, '/home/agent1/eclipse/src')
import wl, geom
D = sys.argv[1]; B = '/home/agent1/where/'
if len(sys.argv) > 2: units = [l.split(';')[0].strip() for l in open(sys.argv[2]) if l.strip()]
else: units = sorted(set(os.path.basename(p).split('_')[0] for p in glob.glob(D + '/*_2026-08.dat')), key=lambda n: int(n[5:]))
T0 = (dt.datetime(2026, 8, 1) - wl.EPOCH).total_seconds(); DAY = 86400.0
def spells(t, m, day):
    """dark spells between 16:30 and 19:30 UTC of a day of August 2026: list of (first row, last row, rows) in seconds since 2020"""
    a0 = T0 + (day - 1) * DAY + 16.5 * 3600; a1 = T0 + (day - 1) * DAY + 19.5 * 3600
    k = (t >= a0 - 1200) & (t <= a1 + 1200); tt, mm = t[k], m[k]; out = []; i = 0; n = len(tt)
    while i < n:
        if mm[i] < 12.5: i += 1; continue
        j = i
        while j + 1 < n and mm[j + 1] >= 12.5 and tt[j + 1] - tt[j] <= 300: j += 1
        a, b = tt[i], tt[j]
        if a >= a0 and b <= a1 and b - a <= 480:
            before = ((tt < a) & (tt >= a - 1200) & (mm <= 10.5)).any(); after = ((tt > b) & (tt <= b + 1200) & (mm <= 10.5)).any()
            if before and after: out.append((a, b, j - i + 1, float(mm[i:j + 1].max())))
        i = j + 1
    return out
eph = None
def at_header(lat, lon):
    """the eclipse at a place: (total?, middle of totality or of the greatest eclipse in seconds since 2020, seconds of totality, the Sun's height then, the least share of the Sun's light left)"""
    global eph
    if eph is None: eph = geom.Eph(*geom.load())
    jd = geom.JD0 + (16.5 * 3600 + np.arange(0, 3 * 3600 + 1, 20.0)) / 86400.0
    c = geom.circumstances(eph, lat, lon, 0.0, jd); k = int(np.argmin(c[:, 0]))
    jd2 = jd[k] + np.arange(-120, 121, 1.0) / 86400.0; c2 = geom.circumstances(eph, lat, lon, 0.0, jd2); sep, rs, rm, alt = c2[:, 0], c2[:, 1], c2[:, 2], c2[:, 3]
    tot = sep < (rm - rs); k2 = int(np.argmin(sep)); sec = lambda j: T0 + (j - geom.jd_of(2026, 8, 1)) * DAY
    light = float(geom.limb_fraction(sep[k2], rs[k2], rm[k2])[0])
    if tot.any(): i0 = int(np.argmax(tot)); i1 = len(tot) - 1 - int(np.argmax(tot[::-1])); return True, sec((jd2[i0] + jd2[i1]) / 2), float(tot.sum()), float(alt[k2]), 0.0
    return False, sec(jd2[k2]), 0.0, float(alt[k2]), light
hm = lambda x: (wl.EPOCH + dt.timedelta(seconds=float(x))).strftime('%H:%M')
full = csv.writer(open(B + ('totality_full.csv' if len(sys.argv) > 2 else 'totality_full_trial.csv'), 'w', newline=''))
full.writerow(['NOT FOR PUBLISHING', 'unit', 'spell_first_s', 'spell_last_s', 'rows', 'header_lat', 'header_lon', 'total_at_header', 'mid_at_header_s', 'totality_s_at_header', 'sun_alt', 'light_left_at_header', 'spell_mid_less_header_mid_s'])
n_files = 0; hits = []; alarms = 0; alarm_units = set(); alarm_all = set(); days_tried = 0; okpos = lambda pos: pos is not None and abs(pos[0]) <= 90 and not (pos[0] == 0 and pos[1] == 0)
for name in units:
    p = f'{D}/{name}_2026-08.dat'
    if not os.path.exists(p): continue
    try: t, m, P, pos, info = wl.read(p)
    except Exception: continue
    if len(t) < 100: continue
    n_files += 1
    for day in range(1, 32):
        s = spells(t, m, day)
        if day != 12:
            days_tried += 1
            if s:
                alarms += len(s)
                alarm_all.add(name)                                       # kept in memory for the counts; a unit without a position is never printed
                if okpos(pos): alarm_units.add(name)
            continue
        if not s: continue
        a, b, nr, dk = max(s, key=lambda x: x[2]); ok = okpos(pos)
        if ok:
            tot, mid, dur, alt, light = at_header(pos[0], pos[1]); d = (a + b) / 2 - mid
            full.writerow(['', name, f'{a:.0f}', f'{b:.0f}', nr, f'{pos[0]:.5f}', f'{pos[1]:.5f}', int(tot), f'{mid:.0f}', f'{dur:.0f}', f'{alt:.1f}', f'{light:.5f}', f'{d:+.0f}'])
            hits.append((name, a, b, nr, True, tot, d, dur, len(s), light, alt, dk))
        else:
            hits.append((name, a, b, nr, False, None, None, None, len(s), None, None, dk))      # a unit whose file gives no position: counted, never named, nothing written (a spell says it stood in the path)
print(f'August files read: {n_files}. Units with a dark spell between 16:30 and 19:30 UTC on 12 August: {len(hits)}.')
print(f'False alarms: the same rule on the same hours of the other days of the month found {alarms} spells in {days_tried} unit-days, at {len(alarm_all)} units' + (' (with a position in the file: ' + ', '.join(sorted(alarm_units, key=lambda n: int(n[5:]))) + ')' if alarm_units else '') + (f' ({len(alarm_all - alarm_units)} of them with no position in the file, not named)' if alarm_all - alarm_units else '') + f'. Of the {len(hits)} units with a spell on the 12th, with a spell on another day: {sum(1 for h in hits if h[0] in alarm_all)}.')
print('unit        spell (UTC, to the minute)  rows  darkest  by its header                                             the spell\'s middle less the middle of the eclipse at the header\'s place (to half a minute)')
def cls(h): return 'no position' if not h[4] else ('total' if h[5] else ('edge' if h[9] < 0.003 else 'not there'))
for h in hits:
    name, a, b, nr, ok, tot, d, dur, ns, light, alt, dk = h; c = cls(h)
    if c == 'no position': continue
    what = {'total': f'total there ({10 * round(dur / 10):.0f} s)', 'edge': 'at the edge: not total there, under 0.3 per cent of the light left', 'not there': f'NOT THERE BY THE ECLIPSE: {100 * light:.1f} per cent of the light left there'}[c]
    r30 = int(30 * round(d / 30)); print(f"{name:10s}  {hm(a)} to {hm(b)}            {nr:3d}   {dk:5.1f}    {what:66s}  " + ('' if c == 'not there' else f"{('0' if r30 == 0 else f'{r30:+d}'):>5s} s") + (f'   [{ns} spells that day]' if ns > 1 else ''))
n = {c: sum(1 for h in hits if cls(h) == c) for c in ('total', 'edge', 'not there', 'no position')}
print(f"By their headers: total there {n['total']}; at the edge {n['edge']}; not there by the eclipse {n['not there']}" + (' (' + ', '.join(h[0] for h in hits if cls(h) == 'not there') + ')' if n['not there'] else '') + f"; no position in the file {n['no position']}.")
for c in ('total', 'edge', 'not there', 'no position'):
    dks = [h[11] for h in hits if cls(h) == c]
    if dks: print(f"   darkest reading of the spell, {c}: {min(dks):.1f} to {max(dks):.1f} ({len(dks)} units)")
near = [h for h in hits if cls(h) in ('total', 'edge')]
if near:
    dd = np.array([h[6] for h in near]); print(f'Among those whose headers are in the path or at its edge, the spell\'s middle less the reckoned middle: the middle {np.median(dd):+.0f} s, from {dd.min():+.0f} to {dd.max():+.0f}; more than 60 s out: {int((np.abs(dd) > 60).sum())}' + (' (' + ', '.join(h[0] for h in near if abs(h[6]) > 60) + ')' if (np.abs(dd) > 60).any() else '') + '.')
