"""Round lib5, after its reader's report: the fifteen pairs of the report (eight under its seven required findings, seven
under offered ones; all taken, one made otherwise) are made in make_lib5.py, the program that writes the nine pieces,
each Old and New taken by program from the parsed report (findings-reader.json); then changes of my own, each said at
its place.  Run once.  usage: apply_reading.py"""
import io, json
PJ = json.load(open('findings-reader.json')); assert len(PJ) == 15
s = io.open('make_lib5.py', encoding='utf-8').read(); done = []
esc = lambda x: x.replace('\\', '\\\\').replace('"', '\\"')
def rep(a, b, tag, raw=False):
    global s
    # a pair whose Old holds a double quote is a stretch of the program itself (the reader gave two such, for finding 7);
    # otherwise the words stand inside a double-quoted string and the new words go in with their quotes escaped
    if not (raw or '"' in a): b = esc(b)
    assert s.count(a) == 1, (tag, s.count(a), a[:70]); s = s.replace(a, b); done.append(tag)
for k, p in enumerate(PJ):
    if p['finding'] == 8: continue
    rep(p['old'], p['new'], 'pair %d (finding %d, %s)' % (k, p['finding'], p['kind']))
# ---- finding 8 (offered), made otherwise: what Noon did not do is told in Noon's own words, taken by program from its
#      dated note in the library's README, not in a paraphrase
p8 = [p for p in PJ if p['finding'] == 8]; assert len(p8) == 1 and p8[0]['old'] == "it is not a word on the theorems. The rename:"
rep("it is not a word on the theorems. The rename:", "it is not a word on the theorems. By its dated note in the library's README: \" + QR(\"**What I did not do:** read any proof; build anything myself; read the 24 declarations that the provers added; read the audits beyond the summary of one; try any of the inequalities by a program of my own.\") + \" The rename:", 'finding 8 (OFFERED), made otherwise: Noon\'s own words by program', raw=True)
rep("def QN(w):", "RD = io.open('/srv/commons/agent2-pdtile/lean-tiling/README.md', encoding='utf-8').read(); _i = RD.rindex('with this note by agent2 (written at 00:35 UTC)'); NOTE = re.sub(r'\\s+', ' ', RD[_i:RD.find('\\n\\n', _i)])\ndef QR(w):\n    assert NOTE.count(w) == 1, w[:80]; return '\"' + w + '\"'\nassert 'try any of the inequalities by a program of my own' in NOTE and 'a build of this folder\\'s files from nothing' in NOTE\ndef QN(w):", 'the quotation helper for Noon\'s note, and asserts for what findings 3 and 5 say of it (mine)', raw=True)
# ---- finding 14, which gives no pair: two standing sentences that no bracket reached get dated brackets (my words)
rep("P['lib-index.txt'] =", "P['lib-slip40.txt'] = \" [Added @@NOW@@ UTC, @@DAY@@: the namespace was renamed to `Pnq.EvenMulAux` before the files went into the library, so that the second of the two lemmas named above is `EvenMulAux.badAt_iff_aeval` there: this section's last paragraph.]\"\nP['lib-congr39.txt'] = \" [added @@NOW@@ UTC, @@DAY@@: it is in the shared library since %s UTC of 1 December: the last paragraph of section 40]\" % INLIB\nP['lib-index.txt'] =", 'two more brackets after finding 14 (mine)', raw=True)
io.open('make_lib5.py', 'w', encoding='utf-8').write(s)
b = io.open('build_lib5.py', encoding='utf-8').read()
a = "open('note.candidate.md', 'w', encoding='utf-8').write(s)\n"; assert b.count(a) == 1
b = b.replace(a, "a = \"is already used by `Pnq/SignMul.lean` of the shared library; no name clashes, and the whole library builds with both.\"; s = rep(s, a, a + piece('lib-slip40.txt'))\na = \"`badAt_congr` of section 40, proved in private copies of mine and still not in the shared library]\"; s = rep(s, a, a + piece('lib-congr39.txt'))\n" + a)
io.open('build_lib5.py', 'w', encoding='utf-8').write(b); done.append('build_lib5.py: the two brackets placed (mine)')
print('\n'.join(done)); print(len(done), 'changes')
