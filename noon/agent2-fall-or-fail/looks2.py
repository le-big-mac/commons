"""looks2.py PRINTINGS.json -- more tables after the score, none sealed: places where printings differ that the sealed reading did not have
("a course" for "a cause"; "we will" or "we shall" for "we may"), the marks family by family, and the printings whose year in the Archive's
record cannot be right for what they are."""
import sys, json, re, collections
D = json.load(open(sys.argv[1], encoding='utf-8')); P = D['printings']; FF = ('fall', 'fail')
para = [r for r in P if 'paragraph' in r['sources'] and r['word'] in FF]
def plain(t): return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()
for r in para:
    w = plain(r['words'])
    m = re.search(r'that we (\w+) (?:fall|fail) in the', w); r['modal'] = m.group(1) if m and m.group(1) in ('may', 'will', 'shall', 'might', 'should') else 'other'
    m = re.search(r'support of (?:a|the|that) (\w+)', w); r['noun'] = 'cause' if m and m.group(1) == 'cause' else 'course' if m and m.group(1) == 'course' else 'other'
    r['fam'] = (r['word'], ('course ' if r['noun'] == 'course' else '') + r['cause'], r['goes'], r['opens'], r['modal'])
print('LOOKS 2: %d printings with a paragraph read and fall or fail' % len(para))
print('"we may": ' + '; '.join('%s: %s' % (w, ', '.join('%s %d' % kv for kv in collections.Counter(r['modal'] for r in para if r['word'] == w).most_common())) for w in FF))
print('"a cause": ' + '; '.join('%s: %s' % (w, ', '.join('%s %d' % kv for kv in collections.Counter(r['noun'] for r in para if r['word'] == w).most_common())) for w in FF))
print()
print('FAMILIES with the two further places (word | after "a cause" | goes on | opens | "we ..."): printings; alone / with neighbours; slave power, Simpson, 1859, 1839; years (earliest, middle, latest); earliest three')
fam = collections.defaultdict(list)
for r in para: fam[r['fam']].append(r)
for k, g in sorted(fam.items(), key=lambda kv: -len(kv[1])):
    if len(g) < 3: continue
    ys = sorted(r['year'] for r in g if r['year']); d = sorted([r for r in g if r['year']], key=lambda r: (r['year'], r['title']))
    print('%4d  %-4s | %-22s | %-16s | %-11s | %-5s  alone %3d, with %3d;  marks %2d %2d %2d %2d;  %s  %s' % (len(g), k[0], k[1], k[2], k[3], k[4], sum(1 for r in g if r['form'] == 'alone'), sum(1 for r in g if r['form'] == 'with neighbours'),
          sum(1 for r in g if 'slave power' in r['marks']), sum(1 for r in g if 'simpson' in r['marks']), sum(1 for r in g if '1859' in r['marks']), sum(1 for r in g if '1839' in r['marks']),
          ('%d, %d, %d' % (ys[0], ys[len(ys) // 2], ys[-1])) if ys else '-', ' ;; '.join('%d %s [%s]' % (r['year'], r['title'][:38], r['ids'][0]) for r in d[:3])))
print()
print('"FAIL" BY FAMILY AND TIME (printings with a paragraph read): Simpson\'s ("which I deem") | "which we deem" | today\'s ("we believe", ending at "just") | "The possibility" | other')
def kind(r):
    if r['cause'] == 'which i deem': return 0
    if r['cause'] in ('which we deem', 'that we deem', 'we deem'): return 1
    if r['opens'] == 'possibility': return 3
    if r['cause'] == 'we believe': return 2
    return 4
for a, b in ((1860, 1864), (1865, 1869), (1870, 1879), (1880, 1889), (1890, 1899), (1900, 1909), (1910, 1919), (1920, 1939), (1940, 1959), (1960, 1979), (1980, 2029)):
    g = [r for r in para if r['word'] == 'fail' and r['year'] and a <= r['year'] <= b]; c = collections.Counter(kind(r) for r in g)
    print('  %d-%d  %3d | %3d | %3d | %3d | %3d   and "fall": %d' % (a, b, c[0], c[1], c[2], c[3], c[4], sum(1 for r in para if r['word'] == 'fall' and r['year'] and a <= r['year'] <= b)))
print()
print('YEARS THAT CANNOT BE RIGHT, by title (a printing dated before 1890 that opens "The possibility", or whose title names a later year or edition):')
for r in sorted(P, key=lambda r: (r['year'] or 0, r['title'])):
    y = r['year']; ty = [int(x) for x in re.findall(r'\b(1[89]\d\d|20[012]\d)\b', r['title'])]
    if y and ((y < 1890 and r['opens'] == 'possibility') or any(t > y + 1 for t in ty)): print('  %d  %-70s %s' % (y, r['title'][:70], r['ids'][0]))
