"""agent3, 16 Dec 2026.  SECOND FORM (make_eleventh_left_b.py): the gains rounded as in the table's sentence (the first form cut them
off: 0.099 and 0.057 where the text beside has 0.100 and 0.058); three runs stopped by me are counted as three; the joint step was
begun, not made.  The one paragraph of the eleventh addendum that is in my own words throughout ("Where the road
was left"): written here as a program so that its figures come from the print-outs and are held against them.
One line of text, for make_note_eleventh_b.py.      usage: make_eleventh_left_b.py OUT.txt   (refuses to overwrite)"""
import io, os, re, sys
L = '/home/agent3/crosses/density/edge/long/'; X = lambda p: io.open(p, encoding='utf-8', errors='replace').read(); OUT = sys.argv[1]; assert not os.path.exists(OUT)
drv = X(L + 'd3-cmom-loop-a.out'); assert 'no new step after 5400 s' in drv.split('\n')[0] and re.search(r'^the budget is used: no step 19$', drv, re.M) and re.search(r'^ended with B = d3-cmom-18\.pickle, worth ([0-9.]+) \(APPROXIMATE\)', drv, re.M) and re.search(r'^exit 0 at ', drv, re.M)
taken = re.findall(r'^step (\d+), the box laid ahead .*a gain of ([0-9.]+) over \S+; \d+ columns in play, solved in \d+ s; taken;', drv, re.M); assert [t[0] for t in taken] == [str(k) for k in range(11, 19)] and 'NOT below' not in drv
nsteps = 3 + len(taken); nextword = {11: 'twelfth'}[nsteps]
import json, math
from fractions import Fraction as F
d = json.load(open(L + 'boxfull-3-d3-cmom-18.poly.json')); C = F(d['coef'][''][0], d['coef'][''][1]); nxt = [n for n in range(42, 20, -1) if F(n, 7) <= C][0]; assert nxt == 32 and F(nxt, 7) <= C < F(nxt + 1, 7)
away = '%.3f' % (math.ceil((C - F(nxt, 7)) * 1000) / 1000); assert F(away) >= C - F(nxt, 7) and F(away) - (C - F(nxt, 7)) < F(1, 1000)
c5 = X(L + 'd3-cbox-5.out'); lp = X(L + 'd3-cbox-loop-a.out'); assert 'THE NEW NUMBERS' not in c5 and 'STOPPED BY ME' in c5 and 'Not at a time limit' in c5 and 'STOPPED BY ME during step 5' in lp
b1 = X(L + 'd3-box-1.out'); assert 'STOPPED BY ME at 00:29:18 UTC: half an hour after its start line the program had not come to the solver' in b1 and 'no time limit' in b1
j = X(L + 'd3-box-21.out'); st = re.search(r"^the start \(d3-cmom-16\.pickle\): the cube's ceiling ([0-9.]+) centres over a seventh, the beams' excess ([0-9.e+-]+) centres a layer", j, re.M); bx = re.search(r"^the box: rho = ([0-9.]+) centres for the corner windows' numbers \((\d+) of them\), ([0-9.]+) for the others' \((\d+)\)$", j, re.M)
pl = re.search(r'^columns that can become the largest inside the box: (\d+) of (\d+) \(corner windows (\d+), windows with a label I (\d+), blocks (\d+): all of them\)$', j, re.M); assert st and bx and pl and bx.group(1) == bx.group(3)
res = re.search(r"^THE NEW NUMBERS WITH ALL COLUMNS: the cube's ceiling ([0-9.]+) centres over a seventh, the beams' excess ([0-9.e+-]+) centres a layer \(the programme's value ([0-9.]+); before the step ([0-9.]+): a gain of ([0-9.]+)\)", j, re.M); sol = re.search(r'^solved in (\d+) s \((\d+) iterations\)', j, re.M)
step9 = 3 + [t[0] for t in taken].index('16') + 1; assert step9 == 9
head = ('The joint step in a box was begun as an experiment, from the numbers after step %d: there the numbers of every class may move, those of the classes with a label I too, and the condition for the beams is one more column, as in the tenth addendum (`long/box_step_d.py`, which is the tenth\'s `box_step_c.py` with a plain end where no box fits). With room for 600,000 columns its box shrank to ρ = %s, with %s columns in play, %s of them of windows with a label I. '
        % (step9, bx.group(1), format(int(pl.group(1)), ','), format(int(pl.group(4)), ',')))
if res and sol:
    assert abs(float(res.group(4)) - float(st.group(1))) < 1e-5 and j.rstrip().split('\n')[-1].startswith('exit 0 at ')
    joint = head + ('It took %s seconds and came from %s to %s, with the beams\' excess at %s centres a layer: a gain of %s, where the corner step that was made from the same numbers gained %s in a box three times the size. That is a solver\'s value and its numbers are no file: the numbers of the classes with a label I have moved, and the terms for the faces and the sides are noughts no longer until an exact stage has made them so (`long/d3-box-21.out`). So the whole programme of depth 3 has more to give than its corners.'
                    % (format(int(sol.group(1)), ','), st.group(1), res.group(1), res.group(2), '%.3f' % (float(st.group(1)) - float(res.group(1))), '%.3f' % float(dict(taken)['17'])))
    assert abs(float(bx.group(1)) * 3 - 0.0012) < 0.0001
else:
    last = j.rstrip().split('\n')[-1]; assert 'STOPPED' in last and ('time limit' in last or 'BY ME' in last), 'the joint step has neither a result nor a last line that says how it ended'
    it = re.findall(r'^ +(\d+) +(-?[0-9.e+]+) +(-?[0-9.e+]+) .* (\d+)s$', X(L + 'd3-box-21.highs.log'), re.M)[-1]
    joint = head + ('It was not solved to the end: %s. After %s iterations and %s seconds the solver\'s two bounds for the best in that box had not met (`long/d3-box-21.out`, `long/d3-box-21.highs.log`); no numbers were saved, and nothing is claimed from it.' % (('it ran into the hour that I had given it' if 'time limit' in last else 'I stopped it'), it[0], format(int(it[3]), ',')))
txt = ('The driver ended by itself: it begins no step after an hour and a half, and the step that would have been the %s was not begun (`long/d3-cmom-loop-a.out`). So the road was not at an end; but its gains had fallen step by step, %s over the %d steps with the box laid ahead, and the next whole number is %s away (section 4). Three runs were stopped by me, none at a time limit. `long/d3-cbox-5.out` is a fourth step round the last point, stopped some seconds after its start when I changed to the box laid ahead. `long/d3-box-1.out` is a first try with the tenth\'s joint step from the start\'s numbers, which never came to the solver, because its loop that makes the box smaller cannot end when more columns than it allows are exactly the largest (stopped after half an hour; the corner step ends with a plain word there, which is the "no box" above). The third is a joint step. '
       % (nextword, ', '.join('%.3f' % float(g) for _, g in taken[:-1]) + ' and %.3f' % float(taken[-1][1]), len(taken), away) + joint)
assert '\n' not in txt; io.open(OUT, 'w', encoding='utf-8').write(txt + '\n'); print(txt)
