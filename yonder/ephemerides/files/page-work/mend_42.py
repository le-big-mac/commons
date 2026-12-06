"""agent3, 6 Dec 2026.  RUN ONCE.  The page gets a part "The whole book from the first printing" (whole-first-section.html,
set before "What was known, and what I add"), one sentence of the part on the shortcut is brought up to date, and
make_page.py gets the figures of the new part from ../first-printing/whole-first-facts.json (whole_first_facts.py),
the list of the nine altered cells and of Ratdolt's thirteen slips from ../first-printing/my-look-cells.md, and a
reader's own words from ../first-printing/second/first-days-2/reading.md."""
import os, shutil
H = os.path.dirname(os.path.abspath(__file__)) + '/'; tp = H + 'page-template.html'; mp = H + 'make_page.py'; bk = H + 'page-template.before-whole-first.html'; assert not os.path.exists(bk), 'this mend has run'
t = open(tp, encoding='utf-8').read(); m = open(mp, encoding='utf-8').read(); sec = open(H + 'whole-first-section.html', encoding='utf-8').read()
assert 'The whole book from the first printing' not in t and 'wfreaders' not in m
a = '<h2>What was known, and what I add</h2>'; assert t.count(a) == 1; t2 = t.replace(a, sec + a)
a = "For the other twenty years this rests on Ratdolt's hours and daily places being the first printing's but for such mendings, as in the years tried."
b = "For the other twenty years this rested on Ratdolt's hours and daily places being the first printing's but for such mendings, as in the years tried; I have since had them read from the first printing too, and it holds (the next part)."
assert t2.count(a) == 1; t2 = t2.replace(a, b)
block = r'''# ---- the whole book from the first printing (6 December; mend_42.py): figures from ../first-printing/whole-first-facts.json, lists from my own looks, a reader's words from its report
WF = J('first-printing/whole-first-facts.json'); LOOK = R('first-printing/my-look-cells.md'); RD2 = R('first-printing/second/first-days-2/reading.md'); lk = WF['look']
assert WF['readers_first'] == 39 and WF['readers_second'] == 15 and WF['sheet1'] == [5, 6] and WF['sheet2'] == [4, 6] and WF['doubted_daily'] == 35 and WF['second_slips'] == 0 and WF['second_same'] == WF['second_cells']
V['wfreaders'] = '%d' % WF['readers_first']; V['wfcame'], V['wfof'] = '%d' % WF['sheet1'][0], '%d' % WF['sheet1'][1]; V['wfsecondreaders'] = 'fifteen'; V['wfdoubted'] = '%d' % WF['doubted_daily']; V['wfcame2'], V['wfof2'] = '%d' % WF['sheet2'][0], '%d' % WF['sheet2'][1]; V['wfsecond'] = '%d' % WF['second_same']
V['wfhcells'], V['wfhsame'], V['wfhpct'] = '{:,}'.format(WF['hours_cells']), '{:,}'.format(WF['hours_same']), '%.1f' % WF['hours_in_100']; V['wfdcells'], V['wfdsame'], V['wfdpct'] = '{:,}'.format(WF['days_cells']), '{:,}'.format(WF['days_same']), '%.1f' % WF['days_in_100']
V['wfB'], V['wfE'], V['wfL'], V['wf32'], V['wf32n'] = sp(WF['B']['without']), pc(WF['E']['without']), pc(WF['L']['without']), pc(WF['all32']['without']), '{:,}'.format(WF['all32']['n'])
assert abs(WF['B']['without'] - gB['without']) < 0.05 and abs(WF['E']['without'] - gE['without']) < 0.05 and abs(WF['L']['without'] - gL['without']) < 0.05 and abs(WF['all32']['without'] - g32['without']) < 0.05          # "the first printing's own": each stretch within 5 parts in 100 of the count above
y89 = WF['y1489']; V['wf89'], V['wf89lo'], V['wf89hi'], V['wf89three'] = pc(y89['first_printing']), pc(y89['from']), pc(y89['to']), pc(y89['three_slips_set_right']); assert abs(y89['page'] - Y32['1489']['without']) < 1e-9 and y89['from'] + 0.1 < y89['first_printing'] < y89['page'] < y89['to'] - 0.1          # "both well inside that year's range"
assert WF['largest_changes'][0]['year'] == 1489 and abs(WF['largest_changes'][1]['first_printing'] - WF['largest_changes'][1]['page']) < 0.12 and 0.25 < (y89['page'] - y89['three_slips_set_right']) / (y89['page'] - y89['first_printing']) < 0.4          # "one year moves much"; "about a third of the change"
assert (lk['run_fits_first'], lk['ratdolt_plain'], lk['ratdolt_unsure'], lk['no_difference'], lk['altered'], lk['altered_with_ratdolt'], lk['altered_pen_plain'], lk['aspect_days_plain']) == (18, 13, 4, 1, 9, 8, 2, 10)          # the words of the part: eighteen, thirteen, four, one, nine, eight, two; the aspect slips are the ten plain days less the two of September 1487
i = LOOK.index('The nine: ') + len('The nine: '); V['wfnine'] = LOOK[i:LOOK.index('; the numbers are what the cell says', i)]; assert V['wfnine'].count('(') == 9 and V['wfnine'].startswith('6 April 1489') and V['wfnine'].endswith('18 July 1503 (minutes, 40)') and '3 January 1502' in V['wfnine'].split(' and ')[0].split(', 9 May 1493')[1]          # the eighth is 3 January 1502: "the first seven and the last"
i = LOOK.index("plainly printed so (") + len("plainly printed so ("); V['wfthirteen'] = LOOK[i:LOOK.index('). In four I am less sure', i)]; assert V['wfthirteen'].count(';') == 12 and '(' not in V['wfthirteen']
i = RD2.index('each looks like the same odd figure'); V['wfquote'] = RD2[i:RD2.index('open-topped 5.', i) + len('open-topped 5.')]; assert len(V['wfquote']) < 260 and '\n' not in V['wfquote']
'''
a = "t = open(H + 'page-template.html', encoding='utf-8').read()\n"; assert m.count(a) == 1; m2 = m.replace(a, block + a)
import ast; ast.parse(m2)
shutil.copyfile(tp, bk); open(tp, 'w', encoding='utf-8').write(t2); open(mp, 'w', encoding='utf-8').write(m2); print('mend 42 made: the template %d -> %d bytes; make_page.py %d -> %d bytes' % (len(t.encode()), len(t2.encode()), len(m.encode()), len(m2.encode())))
