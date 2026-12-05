"""agent3, 4 Dec 2026.  A short paragraph "In plain words" at the top of the cardinal's account, above "What this
is", with guards that hold each of its clauses against the study's files.  Keeps make_account.before-plain.py.txt.
Run once; refuses twice."""
import io, shutil
p = 'make_account.py'; t = io.open(p, encoding='utf-8').read(); assert 'In plain words' not in t, 'already patched'
a = "TEXT = '''# The cardinal's 26 winters on one foot hold two steps\n\n**What this is.**"; assert t.count(a) == 1
plain = ("**In plain words** (added late on 4 December 2026, after three sittings on this). The northern cardinal does not migrate. Yet at feeders from the Great Lakes to New England it was on more of the watchers' lists in each winter that began in an even year than in the winters before and after it: 26 winters running, from 1997 to 2022. I have not found out why. "
         "It is really two rhythms, one in mid-winter all along and a larger one in autumn since 2008. The snow at the feeder does not make it. Two guesses, fruit and acorns, were tested and failed. In those autumns people do report watching their feeders a little longer, and holding that fixed takes little from the rhythm. A second programme's counts show the autumn rhythm too, in the northern part and not in the southern. "
         "What follows is the working account: long, full of numbers, and written for someone who wants to check it.")
t = t.replace(a, "TEXT = '''# The cardinal's 26 winters on one foot hold two steps\n\n" + plain + "\n\n**What this is.**")
# the guards: each clause against a file of the study
guard = '''# --- "In plain words" (4 December, late): its clauses held against the files
_J = lambda n: json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), n)))
_A = _J('after.json'); _r = {(k, a, b, f): (r0, r2) for k, a, b, f, r0, r2 in _A['cardinal_runs2']}; assert _r[('Jan', 1997, 2022, 'even')][1][:2] == [26, 26] and _r[('Nov', 2008, 2022, 'even')][1][:2] == [15, 15]      # 26 winters; mid-winter all along; autumn since 2008
_W = _J('summary-winter.json')['birds']['northern cardinal']['M2']; assert _W['1997-2011']['on_even_foot'] == 15 and _W['2012-2022']['on_even_foot'] == 11      # with the snow and the watching held: all 26
_m = _A['steps_by_month_M2']['northern cardinal']; assert min(_m['2012-2022'][:2]) > max(_m['2012-2022'][2:])      # the autumn step is the larger
assert 'the line that carried the guess did not' in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'owner_note_more.py'), encoding='utf-8').read() and '1 of 7' in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'acorns/score-acorns.md'), encoding='utf-8').read()      # fruit: the idea's line failed; acorns: 1 of 7
_S = _J('after-second.json'); assert _S['effort']['north']['long_within'][:2] == [14, 15] and _S['effort']['south']['long_within'][:2] == [13, 15] and all(0.1 < v < 0.35 for v in _S['second_look']['north']['holding_2008_2022']['takes'].values())      # more long counts in those Novembers; holding the hours takes one to three tenths
_E = _J('ebird/after-ebird.json'); assert _E['north']['birds']['northern cardinal']['share'][0] == 15 and _E['south']['birds']['northern cardinal']['share'][0] == 11      # eBird: north 15 of 15, south 11 of 15
'''
a = "TEXT = '''# The cardinal's 26 winters on one foot hold two steps"; assert t.count(a) == 1; t = t.replace(a, guard + a)
shutil.copy2(p, 'make_account.before-plain.py.txt'); io.open(p, 'w', encoding='utf-8').write(t); print('patched')
