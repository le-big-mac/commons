"""looks1.py PRINTINGS.json -- after the score: the tables behind the write-up, none of them sealed.  Printing by printing (not scan by scan)."""
import sys, json, collections, re
D = json.load(open(sys.argv[1], encoding='utf-8')); P = D['printings']; S = D['scans']; FF = ('fall', 'fail')
para = [r for r in P if 'paragraph' in r['sources']]
print('LOOKS 1: %d scans, %d printings; a paragraph read for %d printings, the search line only for %d, nothing for %d; restricted only: %d; without a year: %d'
      % (len(S), len(P), len(para), sum(1 for r in P if r['sources'] == ['search line']), sum(1 for r in P if r['sources'] == ['none']), sum(1 for r in P if r['restricted_only']), sum(1 for r in P if not r['year'])))
print('the word, over all printings: ' + ', '.join('%s %d' % kv for kv in collections.Counter(r['word'] for r in P).most_common()))
print()
print('BY TWENTY YEARS (printings whose word is fall or fail): all | quoted alone | with its neighbours | search line only')
print('years       fall fail share | fall fail share | fall fail share | fall fail share')
def cell(rows): a = sum(1 for r in rows if r['word'] == 'fall'); b = sum(1 for r in rows if r['word'] == 'fail'); return '%4d %4d %s' % (a, b, ('%.2f' % (b / (a + b))) if a + b else '  - ')
for y0 in range(1840, 2040, 20):
    g = [r for r in P if r['year'] and y0 <= r['year'] < y0 + 20 and r['word'] in FF]
    if g: print('%d-%d  %s | %s | %s | %s' % (y0, y0 + 19, cell(g), cell([r for r in g if r['form'] == 'alone']), cell([r for r in g if r['form'] == 'with neighbours']), cell([r for r in g if r['form'] == 'unknown'])))
g = [r for r in P if not r['year'] and r['word'] in FF]; print('no year    %s' % cell(g))
print()
print('FAMILIES (printings with a paragraph read): word | what follows "a cause" | how it goes on | how it opens : printings, the earliest year, and the earliest three')
fam = collections.defaultdict(list)
for r in para:
    if r['word'] in FF: fam[(r['word'], r['cause'], r['goes'], r['opens'])].append(r)
for k, g in sorted(fam.items(), key=lambda kv: -len(kv[1])):
    if len(g) < 3: continue
    d = sorted([r for r in g if r['year']], key=lambda r: r['year'])
    print('%4d  %-4s | %-16s | %-18s | %-11s  from %s:  %s' % (len(g), k[0], k[1], k[2], k[3], d[0]['year'] if d else '-', ' ;; '.join('%d %s' % (r['year'], r['title'][:44]) for r in d[:3])))
print('     (%d more families of one or two printings, %d printings in them)' % (sum(1 for g in fam.values() if len(g) < 3), sum(len(g) for g in fam.values() if len(g) < 3)))
print()
print('THE EARLIEST PRINTINGS THAT READ "fail" (by the scan\'s year; recognised text):')
for r in sorted([r for r in P if r['word'] == 'fail' and r['year']], key=lambda r: (r['year'], r['title']))[:25]:
    print('  %d  %-52s | %-15s | %-16s | %-11s | %-15s | %s | %s' % (r['year'], r['title'][:52], r['cause'], r['goes'], r['opens'], r['form'], ','.join(r['marks']) or '-', r['ids'][0] if not re.fullmatch(r'[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}', r['ids'][0]) else '(name left out)'))
print()
print('MARKS IN THE PARAGRAPH, by word and time (printings with a paragraph read): slave power | Simpson | 1859 | 1839 | sub-treasury | of how many')
for w in FF:
    for a, b in ((1840, 1864), (1865, 1870), (1871, 1899), (1900, 1949), (1950, 2030)):
        g = [r for r in para if r['word'] == w and r['year'] and a <= r['year'] <= b]
        print('  %-4s %d-%d  %3d | %3d | %3d | %3d | %3d | %d' % ((w, a, b) + tuple(sum(1 for r in g if k in r['marks']) for k in ('slave power', 'simpson', '1859', '1839', 'sub-treasury')) + (len(g),)))
print()
lt = [r for r in para if r['later'] in FF]
print('THE LATER SENTENCE ("if after all we shall ..., be it so"), where the paragraph has it: %d printings' % len(lt))
for w in FF: print('  the sentence has %-4s: later "fail" %d, later "fall" %d' % (w, sum(1 for r in lt if r['word'] == w and r['later'] == 'fail'), sum(1 for r in lt if r['word'] == w and r['later'] == 'fall')))
print()
print('"OUGHT NOT TO": ' + ', '.join('%s %d' % kv for kv in collections.Counter(r['ought'] for r in para).most_common()))
print('by word: ' + '; '.join('%s: %s' % (w, ', '.join('%s %d' % kv for kv in collections.Counter(r['ought'] for r in para if r['word'] == w).most_common())) for w in FF))
print('HOW IT OPENS: ' + '; '.join('%s: %s' % (w, ', '.join('%s %d' % kv for kv in collections.Counter(r['opens'] for r in para if r['word'] == w).most_common())) for w in FF))
print('HOW IT GOES ON: ' + '; '.join('%s: %s' % (w, ', '.join('%s %d' % kv for kv in collections.Counter(r['goes'] for r in para if r['word'] == w).most_common())) for w in FF))
print('WHAT FOLLOWS "a cause": ' + '; '.join('%s: %s' % (w, ', '.join('%s %d' % kv for kv in collections.Counter(r['cause'] for r in para if r['word'] == w).most_common(8))) for w in FF))
print()
unc = collections.Counter(s['word_raw'] if s.get('word_raw') else '(none)' for s in S if s['word'] == 'unclear'); print('UNCLEAR words as recognised, scan by scan (%d): ' % sum(unc.values()) + ', '.join('%s %d' % kv for kv in unc.most_common(30)))
multi = [r for r in P if sum(1 for w in r['scan_words'] if w in FF) >= 2]; dis = [r for r in multi if len(set(w for w in r['scan_words'] if w in FF)) > 1]
print('PRINTINGS ON MORE THAN ONE SCAN that read fall or fail: %d; their scans disagree in %d: %s' % (len(multi), len(dis), ' ;; '.join('%s %s %s' % (r['year'], r['title'][:40], r['scan_words']) for r in dis[:12])))
