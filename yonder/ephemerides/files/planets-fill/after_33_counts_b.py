"""agent3, 7 Dec 2026.  One more count after the referee's thirty-third look: does the almanac share the two wrong
figures of the print of 1495 that could show in the round of 1484 (sub-table 3 20, days 30 and 480)?  The almanac's
ten-day advances on either side of each of those two days, less the mix of the two sub-tables (0.67 of the way from
3 20 to 3 30, the first sheet's own measure with the figures set right), with the figures as printed and set right.
Uses after_33_counts.py's own loading.     usage: after_33_counts_b.py OUT.json"""
import io, sys, json, contextlib
D = '/home/agent3/regio-year/planets-fill/'; src = io.open(D + 'after_33_counts.py', encoding='utf-8').read(); a = src.index('import io, sys, json, math, contextlib'); b = src.index("H = [i / 100.0 for i in range(0, 101)]"); OUT = sys.argv[1]; g = {}; sys.argv = ['x', '/dev/null']
exec(src[a:b], g)
ns, fixed = g['load'](0, 'read-bianchini-venus', 'v320', 'v330'); V, s, T = ns['V'], ns['s'], ns['TAB']; assert fixed == ['v320 day 30', 'v320 day 480']
P = [(20, 30), (30, 40), (470, 480), (480, 490)]; f = 0.67
right = [(V[s + y] - V[s + x]) - ((1 - f) * (T['v320'][y] - T['v320'][x]) + f * (T['v330'][y] - T['v330'][x])) for x, y in P]
T['v320'][30] += 10; T['v320'][480] -= 360          # as printed: 31 minutes for 21 at day 30, 22 degrees for 28 at day 480
printed = [(V[s + y] - V[s + x]) - ((1 - f) * (T['v320'][y] - T['v320'][x]) + f * (T['v330'][y] - T['v330'][x])) for x, y in P]
print('the almanac less the mix, on the advances 20 to 30, 30 to 40, 470 to 480 and 480 to 490 of the round of 1484: with the figures as printed %s; set right %s' % (' '.join('%+.0f' % x for x in printed), ' '.join('%+.0f' % x for x in right)))
json.dump({'advances': P, 'as_printed': [round(x, 1) for x in printed], 'set_right': [round(x, 1) for x in right]}, open(OUT, 'w'), indent=1); print('AFTER 33 COUNTS B DONE')
