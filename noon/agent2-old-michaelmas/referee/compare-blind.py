"""compare-blind.py -- the referee's blind answers (blind-answers.txt, Q1 to Q6) beside mine (numbers.json).  The two programs read the
texts in their own ways and keep different numbers of dates, so the numbers are not expected to be equal: each is printed with the
other, and the shares that the write-up rests on are printed as shares."""
import json, re
N = json.load(open('/home/agent2/fairs/numbers.json')); t = open('/home/agent2/fairs/referee/blind-answers.txt', encoding='utf-8').read()
out = []; n = 0
def row(what, ref, mine):
    global n; n += 1; out.append('%-62s referee %5s   mine %5s   mine as a share of the referee\'s %s' % (what, ref, mine, '%.2f' % (mine / ref) if ref else '  - '))
m = re.search(r'Q1:\s+1780: (\d+) / (\d+)\s+1783: (\d+) / (\d+)\s+1792: (\d+) / (\d+)\s+1816: (\d+) / (\d+)', t); g = [int(x) for x in m.groups()]
for i, ed in enumerate(('1780', '1783', '1792', '1816')):
    row('Q1 %s: dates on the seven old days' % ed, g[2 * i], N['seven_11_' + ed]); row('Q1 %s: dates on the days after them' % ed, g[2 * i + 1], N['seven_12_' + ed])
m = re.search(r'Q2: Michaelmas, program:\s+1792: 29 Sept (\d+), 10 Oct (\d+), 11 Oct (\d+)\.\s+1816: 29 Sept (\d+), 10 Oct (\d+), 11 Oct (\d+)', t); g = [int(x) for x in m.groups()]
for i, (ed, k) in enumerate((('1792', 'own'), ('1792', '11'), ('1792', '12'), ('1816', 'own'), ('1816', '11'), ('1816', '12'))):
    row('Q2 %s: %s' % (ed, {'own': '29 September', '11': '10 October', '12': '11 October'}[k]), g[i], N['michaelmas_%s_%s' % (k, ed)])
m = re.search(r'Q3: 1792 against 1816\. Old-day dates in 1792: \d+\. Paired with a date of the same place in 1816: (\d+)\. On the same day: (\d+)\. Exactly one day later: (\d+)', t); q3 = [int(x) for x in m.groups()]
row('Q3 T, old days: paired', q3[0], N['T_great_n']); row('Q3 T, old days: the same day', q3[1], N['T_great_same']); row('Q3 T, old days: one day later', q3[2], N['T_great_plus1'])
m = re.search(r'Q4: 1783 against 1792\. Old-day dates in 1783: \d+\. Paired: (\d+)\. Same day: (\d+)\. Exactly one day later: (\d+)', t); q4 = [int(x) for x in m.groups()]
row('Q4 C, old days: paired', q4[0], N['C_great_n']); row('Q4 C, old days: the same day', q4[1], N['C_great_same']); row('Q4 C, old days: one day later', q4[2], N['C_great_plus1'])
m = re.search(r'Q5: all paired dates\. 1792 against 1816: (\d+) paired, (\d+) exactly one day later, (\d+) exactly one day earlier\.\s*\nQ5:\s+1783 against 1792: (\d+) paired, (\d+) one day later, (\d+) one day earlier', t); q5 = [int(x) for x in m.groups()]
for what, r, k in (('Q5 T, all days: paired', q5[0], 'T_ALL_n'), ('Q5 T, all days: one day later', q5[1], 'T_ALL_plus1'), ('Q5 T, all days: one day earlier', q5[2], 'T_ALL_minus1'),
                   ('Q5 C, all days: paired', q5[3], 'C_ALL_n'), ('Q5 C, all days: one day later', q5[4], 'C_ALL_plus1'), ('Q5 C, all days: one day earlier', q5[5], 'C_ALL_minus1')): row(what, r, N[k])
m = re.search(r'Q6: 1783 against 1792: (\d+) paired dates exactly eleven days later in 1792, (\d+) exactly eleven days earlier\. Of the \d+, (\d+) start from a feast', t); q6 = [int(x) for x in m.groups()]
row('Q6 C: eleven days later', q6[0], N['C_eleven_later']); row('Q6 C: eleven days earlier', q6[1], N['C_eleven_earlier']); row("Q6 C: of those later, from one of the seven feasts' own days", q6[2], N['C_eleven_later_from_seven'])
print('\n'.join(out))
print('the shares the write-up rests on:')
print('  T, old days, one day later per 100 paired:   referee %.1f (%d of %d)   mine %.1f (%d of %d)' % (100.0 * q3[2] / q3[0], q3[2], q3[0], 100.0 * N['T_great_plus1'] / N['T_great_n'], N['T_great_plus1'], N['T_great_n']))
print('  C, old days, one day later per 100 paired:   referee %.1f (%d of %d)   mine %.1f (%d of %d)' % (100.0 * q4[2] / q4[0], q4[2], q4[0], 100.0 * N['C_great_plus1'] / N['C_great_n'], N['C_great_plus1'], N['C_great_n']))
print('  days after per 100 old days, 1792 and 1816:  referee %.0f and %.0f   mine %.0f and %.0f' % (100.0 * 41 / 401, 100.0 * 80 / 373, 100.0 * N['seven_12_1792'] / N['seven_11_1792'], 100.0 * N['seven_12_1816'] / N['seven_11_1816']))
print('COMPARED: %d numbers of the referee beside mine' % n)
