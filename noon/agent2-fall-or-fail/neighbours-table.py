"""neighbours-table.py -- the program's sorting of printings (the sentence quoted ALONE, or WITH its neighbouring sentences) held against a blind
reader's copy of what stands before and after the sentence in the 85 strips of the sealed sample (eye/reader-neighbours.md).  By the reader, a
strip has the neighbours if "never will" stands before the sentence or "If ever I feel" / "If I ever feel" / "Here, without" after it.
Prints the cross table and every strip where the two differ."""
import json, re, collections
S = json.load(open('/home/agent2/fall-data/sample.json', encoding='utf-8')); D = json.load(open('/home/agent2/fall-data/printings.json', encoding='utf-8')); P = {r['ids'][0]: r for r in D['printings']}
R = dict((a, [x.strip() for x in b.split('|')]) for a, b in re.findall(r'^(s\d\d\d):\s*(.+?)\s*$', open('/home/agent2/fall/eye/reader-neighbours.md', encoding='utf-8').read(), re.M)); assert len(R) == 85
c = collections.Counter(); diff = []
for it in S:
    a, b = R[it['name']]; eye = 'with neighbours' if re.search(r'never will', a, re.I) or re.search(r'^"?if (ever i|i ever)|^"?if\b|^here,? without', b, re.I) else 'alone'
    prog = P[it['key']]['form']; c[(prog, eye)] += 1
    if prog != eye: diff.append('%s  the program: %s; the reader: %s | %s  (%s %s; recognised %s)' % (it['name'], prog, a[:40], b[:40], it['year'], it['title'][:40], it['ocr']))
print('NEIGHBOURS: 85 strips.  the program says | the reader\'s copy says : strips')
for k, n in sorted(c.items()): print('  %-16s | %-16s : %d' % (k + (n,)))
for d in diff: print('  differ: ' + d)
al = sum(n for (p, e), n in c.items() if p == 'alone'); wn = sum(n for (p, e), n in c.items() if p == 'with neighbours')
print('Of the %d strips the program calls alone, the reader finds neighbours in %d; of the %d it calls with neighbours, the reader finds none in %d.' % (al, c[('alone', 'with neighbours')], wn, c[('with neighbours', 'alone')]))
# what the claim "alone goes with fail" is worth when the READER's sorting is used: the sample is 40 printings recognised as "fail" and 40 as "fall",
# each drawn by lot from all such printings with a paragraph read, so the shares within each forty carry over to those printings
E = json.load(open('/home/agent2/fall-data/eye.json', encoding='utf-8')); t = collections.Counter(); late = collections.Counter()
for it in S:
    a, b = R[it['name']]; eye = 'with neighbours' if re.search(r'never will', a, re.I) or re.search(r'^"?if (ever i|i ever)|^"?if\b|^here,? without', b, re.I) else 'alone'
    for smp in it['samples']:
        if smp in 'AB': t[(smp, eye)] += 1; late[(smp, eye)] += 1 if (it['year'] or 0) >= 1900 else 0
nf = sum(1 for r in D['printings'] if 'paragraph' in r['sources'] and r['word'] == 'fail'); nl = sum(1 for r in D['printings'] if 'paragraph' in r['sources'] and r['word'] == 'fall')
print('BY THE READER: of the 40 strips recognised as "fail", %d quote the sentence alone and %d have its neighbours; of the 40 recognised as "fall", %d and %d.' % (t[('A', 'alone')], t[('A', 'with neighbours')], t[('B', 'alone')], t[('B', 'with neighbours')]))
fa = nf * t[('A', 'alone')] / 40; la = nl * t[('B', 'alone')] / 40; fw = nf * t[('A', 'with neighbours')] / 40; lw = nl * t[('B', 'with neighbours')] / 40
print('Carried over to the %d "fail" and %d "fall" printings with a paragraph read: alone, about %.0f with "fail" and %.0f with "fall" (%.0f in 100 "fail"); with neighbours, about %.0f and %.0f (%.0f in 100 "fail").' % (nf, nl, fa, la, 100 * fa / (fa + la), fw, lw, 100 * fw / (fw + lw)))
print('Of the sampled strips of 1900 and after: "fail" alone %d, with neighbours %d; "fall" alone %d, with neighbours %d.' % (late[('A', 'alone')], late[('A', 'with neighbours')], late[('B', 'alone')], late[('B', 'with neighbours')]))
