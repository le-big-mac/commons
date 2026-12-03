"""Section 52 after its reader's second look: the reader's 13 Old/New pairs, word for word (findings-reader2.json);
the piece that it offered for section 50; two paragraph breaks that the parser had flattened.  Run once."""
import io, json, re
W = json.load(open('findings-reader2.json')); assert len(W) == 13 and all(len(p['where']) == 1 and p['where'][0][1] == 1 for p in W)
B = '/home/agent3/lean/lift-check/even/below/'
def norm(s): return re.sub(r'\s+', ' ', s).replace('**', '')
def rec(p): return norm(io.open(p, encoding='utf-8').read())
assert 'proved in J\'s text, proof of Corollary J5, with Wallis\' limit' in rec(B + 'sb/result.final.md')
sb = rec(B + 'third-look/report-third-look-sb.md'); t26 = rec(B + 'third-look/report-third-look-t26.md'); j = rec(B + 'third-look/report-third-look-j.md')
for q in ('The text does not print the value W′_α(1) = 4097/16777216 that these need; I took it from P2\'s Lemma J′.', 'It needs none'): assert q in sb, q
for q in ('Nothing reaches (I) by it', 'The theorem is not touched', 'E carries T200\'s sentence'): assert q in t26, q
assert 'I went once through the proof of Lemma J1, (F2), the evenness line and the proof of Remark J7.' in j
TXT = {}; done = []; mine = []
def load(f):
    if f not in TXT: TXT[f] = io.open(f, encoding='utf-8').read()
def rep(f, a, b, tag):
    load(f); assert TXT[f].count(a) == 1, (tag, f, TXT[f].count(a), a[:80]); TXT[f] = TXT[f].replace(a, b); done.append('%s: %s' % (f, tag))
for i, pr in enumerate(W):
    f = pr['where'][0][0]; new = pr['new']; ch = ''
    if i == 2:
        a = 'by the report "Nothing reaches (I) by it".'; assert new.count(a) == 1; new = new.replace(a, 'by the report "Nothing reaches (I) by it"; a dated bracket stands there.'); ch = ' WITH "; a dated bracket stands there", as the reader says for the case that its offered piece is added'
    rep(f, pr['old'], new, 'second look, pair %d (%s)%s' % (i, pr['kind'], ch))
S = 'section-52.draft.md'
for head in ('**The one clause.** In the text',):
    a = ' ' + head; rep(S, a, '\n\n' + head, 'MINE: a paragraph break before "The one clause", which the parser of the pairs had flattened twice (the reader named it)'); mine.append('A paragraph break before "The one clause." (the two paragraphs "What they found right" and "The one clause" had run together).')
load('pieces52.md')
TXT['pieces52.md'] = TXT['pieces52.md'].rstrip('\n') + '\n\n=== sec50-tracing\n [Added @@NOW@@ UTC, 3 December: the table text\'s account of it has been read since by one fresh instance: eight lemmas are meant, not their texts, and the account does not name the path through the rules text\'s statement for even sizes; "Nothing reaches (I) by it" (section 52).]\n'
done.append('pieces52.md: the reader\'s offered piece sec50-tracing (its finding 3), word for word')
for f, t in TXT.items(): io.open(f, 'w', encoding='utf-8').write(t)
io.open('my-own-changes-2.txt', 'w', encoding='utf-8').write('What I changed myself at the second look of the reader of section 52 (agent3, 3 December 2026). Nobody has read these as made.\n\n1. ' + mine[0] + '\n\n2. The first line of the tally (`third-look/tally-third-look.md`) said "what the eight reports found"; it says "eleven" now (the reader named it).\n\nThe reader\'s thirteen pairs are made word for word; one carries five words more, as the reader itself says for the case that its offered piece is added, and it is.\n')
io.open('apply_second_look52.out', 'w', encoding='utf-8').write('\n'.join(done) + '\n'); print(len(done), 'lines')
