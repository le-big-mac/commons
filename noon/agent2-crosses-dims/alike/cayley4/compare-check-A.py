"""compare-check-A.py : the blind checker's table (in its report, reader/check-A-report.md) held against my own counts, entry by entry:
the graphs read against the unpacker's table (members.tsv), the graphs that have all the needed numbers against my list of passers
(passed-final.tsv), and the graphs that the checker left undecided against my tally (tally.tsv)."""
import re
H = '/home/agent2/cayley-census/'; t = open(H + 'reader/check-A-report.md', encoding='utf-8').read(); i = t.index('```'); j = t.index('```', i + 3); block = t[i + 3:j]
ent = re.findall(r'(\d+) (\d) (\d+) (\d+) (\d+) (\d+)( S)?', block)
L = {int(r[0]): int(r[2]) for r in (l.rstrip('\n').split('\t') for l in open(H + 'members.tsv', encoding='utf-8'))}
mine = {}
for l in open(H + 'passed-final.tsv', encoding='utf-8'):
    f, ln, h = l.rstrip('\n').split('\t')[:3]; k = (int(f[len('quarticcay_'):-3]), int(h)); mine[k] = mine.get(k, 0) + 1
need = [(n, h) for n in range(5, 1026) for h, d in ((3, 23), (4, 29), (5, 110)) if n % d == 0]
seen = set(); bad = []; whole = 0; sampled = []; gw = 0; allnum = 0; codes = 0; und = 0
for n, h, g, a, c, u, s in ent:
    n, h, g, a, c, u = map(int, (n, h, g, a, c, u)); seen.add((n, h)); codes += c; und += u
    if s:
        sampled.append(n)
        if g != 300 or a != 0 or c != 0: bad.append(('sampled', n, h, g, a))
    else:
        whole += 1; gw += g; allnum += a
        if g != L[n] or a != mine.get((n, h), 0) or c != 0: bad.append(('whole', n, h, g, L[n], a, mine.get((n, h), 0)))
assert sorted(seen) == sorted(need) and len(ent) == len(need)
files_whole = sorted({n for n, h in seen} - set(sampled)); g_whole = sum(L[n] for n in files_whole); g_sampled_files = sum(L[n] for n in sampled)
print('the checker\'s table has %d entries, one for each number of points and number of layers that the count allows (%d files; 667 points twice)' % (len(ent), len({n for n, h in seen})))
print('files done whole by the checker: %d, with %d graphs; files of which it drew 300 lines each: %d (%s), which hold %d graphs' % (len(files_whole), g_whole, len(sampled), ', '.join(map(str, sorted(sampled))), g_sampled_files))
print('entries in which the checker\'s count differs from mine (graphs read; graphs with all the needed numbers): %d %s' % (len(bad), bad[:6]))
print('graphs with all the needed numbers, by the checker: %d; by me in the same files: %d; with a perfect code, by the checker: %d; left undecided by the checker: %d' % (allnum, sum(v for (n, h), v in mine.items() if n in files_whole), codes, und))
m660 = re.search(r'n=660: lines? ([\d, and]+) \(CP-SAT limit 900 s\); lines ([\d, ]+) \(limit 240 s\)', t); m990 = re.search(r'n=990: lines ([\d, ]+) \(limit 240 s\)', t)
cu = {(660, int(x)) for x in re.findall(r'\d+', m660.group(1) + ' ' + m660.group(2))} | {(990, int(x)) for x in re.findall(r'\d+', m990.group(1))}; assert len(cu) == und
T = {(int(r[0][len('quarticcay_'):-3]), int(r[1])): r for r in (l.rstrip('\n').split('\t') for l in list(open(H + 'tally.tsv', encoding='utf-8'))[1:])}
print('of the %d graphs that the checker left undecided: in my list of passers %d; refuted by a search of my own (no solver) %d; refuted by my runs of the solver as well %d' % (len(cu), sum(1 for k in cu if k in T), sum(1 for k in cu if 'NONE' in T[k][4:8]), sum(1 for k in cu if T[k][3] == 'NONE')))
dec_both = sum(1 for k, r in T.items() if k not in cu)
print('so of my %d passers: %d are refuted by the checker\'s own search as well as by mine; %d by mine alone' % (len(T), dec_both, len(cu)))
