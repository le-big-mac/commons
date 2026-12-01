# Copy A: puts the summaries of the runs together (counts by kind, checks by clause, largest values)
import sys, re, ast
from collections import defaultdict

kinds = defaultdict(int)
clauses = defaultdict(int)
big = {}
done = []
fails = []
nlines = 0
extra = {}
odd = []
npd = defaultdict(int)
for fn in sys.argv[1:]:
    sec = None
    for line in open(fn):
        if line.startswith('{'):
            nlines += 1
            d = ast.literal_eval(line.strip())
            n7 = d.get('Nq', {}).get(7)
            h5, h7 = d.get('heavy5'), d.get('heavy7')

            def ex(key, val):
                if val is not None and (key not in extra or val > extra[key][0]):
                    extra[key] = (val, d['kind'], d['n'])
            if h7 is not None and h5 is None:
                ex('|N_7|, heavy at 7, not heavy at 5 (T23: 51032; O23: 49164)', n7)
            if h7 is not None and h5 is not None:
                ex('|N_7|, heavy at 7 and at 5 (O23: exactly 48620)', n7)
                if n7 != 48620:
                    odd.append(('N_7 not 48620 in the setting-M-like case', d['kind'], d['n'], n7))
            if h5 is None:
                ex('|N(B)|, not heavy at 5 (T23: 201382; O23: 199514)', d['N'])
            if h5 is not None and h7 is None:
                ex('|N(B)|, heavy at 5, not at 7 (T23 and O23: 228264)', d['N'])
            if 'NpD' in d:
                for v in d['NpD']:
                    npd[v] += 1
                if h5 is None:
                    ex("|Bad| - 705432 - |N'(D)| = part N(B) bound used, case (B) (T23: 201382; O23: 199514)", d['bad'] - 705432 - max(d['NpD']))
            continue
        if 'FAILURE' in line or 'REFUTATION' in line:
            fails.append((fn, line.strip()[:400]))
        if line.startswith('DONE'):
            done.append((fn, line.strip()))
        if line.startswith('--- kinds:'):
            for k, v in ast.literal_eval(line[len('--- kinds:'):].strip()):
                kinds[k] += v
            sec = None
            continue
        if line.startswith('--- clauses'):
            sec = 'c'
            continue
        if line.startswith('--- largest'):
            sec = 'b'
            continue
        if line.startswith('h5'):
            sec = None
            print(line.strip()[:900])
            continue
        if sec and line.startswith('     '):
            body = line.strip()
            if sec == 'c':
                k, v = body.rsplit(' : ', 1)
                clauses[k] += int(v)
            else:
                mm = re.match(r'(.*) : (-?\d+)(.*)$', body)
                k, v, rest = mm.group(1), int(mm.group(2)), mm.group(3).strip()
                if k not in big or v > big[k][0]:
                    big[k] = (v, rest, fn)
print('files:', len(sys.argv) - 1, '; multisets (lines):', nlines)
for d in done:
    print('  ', d)
print('FAILURES:', fails if fails else 'none')
print('kinds:')
for k in sorted(kinds):
    print('   %6d  %s' % (kinds[k], k))
print('checks by clause:')
for k in sorted(clauses):
    print('   %6d  %s' % (clauses[k], k))
print('from the lines of the multisets:')
for k in sorted(extra):
    print('   %8d  %s   %s' % (extra[k][0], k, extra[k][1:]))
print('   odd:', odd[:10])
print("   |N'(D)| values, the largest twelve with their numbers of occurrences:", sorted(npd.items())[-12:])
print('largest values met:')
for k in sorted(big):
    v, rest, fn = big[k]
    print('   %8d  %s   [%s] %s' % (v, k, fn, rest[:330]))
