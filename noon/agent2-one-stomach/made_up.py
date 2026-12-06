"""made_up.py OUTDIR -- a made-up case for the scorer, small enough to work by hand: five rows (one without a time in the stomach), six meal lines
(one not agreed between the readers, one "NONE"), two matchers who differ on two pairs.  By hand: STRICT (both matchers S): exact rows 2 (rice,
pork); one of the two has only a mixed exact meal; rows with one bearing meal 1; with none 2; no row with three timed meals (line 6 void); bearing
meals 3, mixed 2; the readers agree on 4 of 5 meals with both hours.  LOOSE: the pork row has three meals (mean 3:30 against 4:00: not within 15
minutes); bread has two; rows with none 1; bearing meals 4, mixed by both readers 2."""
import os, sys
O = sys.argv[1]; os.makedirs(O, exist_ok=True); w = lambda n, t: open(os.path.join(O, n), 'w', encoding='utf-8').write(t)
w('table.tsv', '# made up\n1\t292\tRice\tBoiled\t1:00\t-\t-\t\n2\t292\tPork\tFried\t4:00\t-\t-\t\n3\t292\tEggs\tRaw\t2:00\t-\t-\t\n4\t292\tBone\t-\t-\tEntire piece\t80:00\t\n5\t292\tBread\tBaked\t3:00\t-\t-\t\n')
cols = lambda i, l, e1, e2, m1, m2, f1, f2, ag, mn, food: '\t'.join([i, l, '01', 'd', 'd', e1, e2, m1, m2, '-', '-', f1, f2, '-', '-', ag, mn, 'clock' if mn else '', food, food, '', '', '', '']) + '\n'
w('meals.tsv', '# made up\n' + cols('4-1', '1', '09:00', '09:00', '10:00', '10:00', '-', '-', 'yes', '60', 'boiled rice') + cols('4-2', '1', '09:00', '09:00', '13:00', '13:00', 'mixed', 'mixed', 'yes', '240', 'fried pork, bread') + cols('4-3', '1', '09:00', '09:00', '12:00', '12:00', 'mixed', 'mixed', 'yes', '180', 'fried pork, bread') + cols('4-4', '1', '09:00', '09:00', '12:30', '12:30', 'mixed', '-', 'yes', '210', 'fried pork, bread') + cols('4-5', '1', '09:00', '09:00', '11:00', '11:30', '-', '-', 'no', '', 'raw eggs') + cols('4-6', '1', 'NONE', 'NONE', '-', '-', '-', '-', 'yes', '', 'vials'))
w('numbers.tsv', '# made up\nM001\t4-1\t1\nM002\t4-2\t1\nM003\t4-3\t1\nM004\t4-4\t1\nM005\t4-5\t1\n')
w('match-A.md', 'M001 | R001:S\nM002 | R002:S, R005:U\nM003 | R002:S, R005:U\nM004 | R002:S, R005:U\nM005 | R003:S\n')
w('match-B.md', 'M001 | R001:S\nM002 | R002:S, R005:U\nM003 | R002:S\nM004 | R002:U, R005:U\nM005 | R003:S\n')
