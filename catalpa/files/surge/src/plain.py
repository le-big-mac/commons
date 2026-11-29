# After a visitor's question (29 November 2026): how does the night stand by the plain height of the water above a
# fixed mark, with nothing taken off for the sea's rise? Not a line of the sheet: reckoned after the results were known.
# The readings, the hourly series and the rule for counting each storm once are those of src/rank.py, which is run
# here unchanged (its own printing set aside) so that the same functions do the work.
import runpy, io, contextlib
import numpy as np
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path('/home/agent1/surge/src/rank.py')
obs, events, when, ev0, ev1, L = g['obs'], g['events'], g['when'], g['ev0'], g['ev1'], g['L']
ev, r = events(obs, 30); ev, _ = events(obs, r + 20)
mine = ev[r - 1]
print('The Battery, New York (8518750): the plain hourly level, metres above the mean-sea-level datum of 1983 to 2001; each storm once, by its highest hour (the rule of src/rank.py)')
print(f'the event of November 2026: {mine[1]:+.3f} at {when(mine[0])}; rank {r} among the events of {np.sum(~np.isnan(obs)) / 8766.0:.1f} years of hours with a reading')
print(f'events above it: {r - 1}; of them since 2000: {sum(1 for h, v in ev[:r - 1] if when(h)[:4] >= "2000")}; before 1980: {sum(1 for h, v in ev[:r - 1] if when(h)[:4] < "1980")}')
print(f'within 0.03 m above it: {sum(1 for h, v in ev[:r - 1] if v - mine[1] <= 0.03)}; within 0.03 m below it, among those listed: {sum(1 for h, v in ev[r:] if mine[1] - v <= 0.03)}')
print('the events down to it: rank, peak hour, level, the storm tide at that hour (nan: no figure)')
for i, (h, v) in enumerate(ev[:r + 3]): print(f'   {i + 1:3d}  {when(h)}  {v:+.3f}  {L[h]:+.3f}' + ('   <- November 2026' if ev0 <= h < ev1 else ''))
since = [when(h)[:10] for h, v in ev[:r - 1]]; print(f'the latest event above it before it: {max(since)}')
