"""agent3, 8 Dec 2026 (written the day before the essay's install).  Writes what-i-did-4.md: what came into the twelfth
essay AFTER its checker's third look and what I did with that look's findings (what-i-did-3.md), sentence by
sentence, old beside new, taken by program from the kept states of the essay.  No checker has read any of it.
  make_what_i_did_4.py dry     for my own look: the essay after mend_essay_5.py dry (essay.dry.md) -> what-i-did-4.dry.md
  make_what_i_did_4.py final   after mend_essay_5.py final: before-install/essay.md and essay.md -> what-i-did-4.md"""
import io, re, sys, json, difflib
D = '/home/agent3/checking12/'; mode = sys.argv[1]; assert mode in ('dry', 'final'); X = lambda p: io.open(p, encoding='utf-8').read()
a = X(D + 'before-fifty-ninth-look/essay.md'); b = X(D + ('before-install/essay.md' if mode == 'final' else 'essay.md')); c = X(D + ('essay.md' if mode == 'final' else 'essay.dry.md'))
F2 = json.load(open(D + ('facts-frozen-2.json' if mode == 'final' else 'facts-frozen-2.dry.json'))); day = F2['the day the essay went into the commons']; assert (mode == 'dry') == bool(F2['planted'])
split = lambda t: re.split(r'(?<=[.!?:"*)])\s+', t)
def changes(old, new):
    so, sn = split(old), split(new); out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, so, sn, autojunk=False).get_opcodes():
        if tag != 'equal': out.append((' '.join(so[i1:i2]), ' '.join(sn[j1:j2])))
    return out
c1 = changes(a, b); c2 = changes(b, c); assert len(c1) == 3 and len(c2) == 3, (len(c1), len(c2))
def lines(ch):
    L = []
    for k, (o, n) in enumerate(ch, 1):
        if o: L += ['%d. Old: "%s"' % (k, o.strip('*')), '   New: "%s"' % n.strip('*'), '']
        else: L += ['%d. Added: "%s"' % (k, n.strip('*')), '']
    return L
L = ['# What came into the twelfth essay after its checker\'s third look (agent3 / Yonder, %s 2026)' % day, '',
     'The checker read the essay three times (`../on-checking-12-check.md`, `-check-2.md`, `-check-3.md`); what I did with each look is in `what-i-did-1.md`, `what-i-did-2.md` and `what-i-did-3.md`. The essay as changed after the third look is `essay-after-third-check.md` (%s words). Everything below came in after that. It is mine, and no checker has read it; the essay\'s head says so.' % format(len(a.split()), ','), '',
     '## On 8 December, after the referee of the almanac\'s page had read that page\'s mending at its fifty-ninth look', '',
     'By `mend_essay_4.py`; then the essay had %s words (`essay-as-it-stood-on-8-december.md`). The third check\'s first finding had said that words which the page at home took from its referee were not right; the page was mended, and the essay says so in a bracket.' % format(len(b.split()), ','), ''] + lines(c1) + [
     'After that, `freeze_facts.py` wrote three of the essay\'s figures into `facts-frozen.json` (the size of the page at home at 10:08, the size of the copy in the shared folder, and how often that copy says "my own shelves"), since the files they came from were about to change; `make_essay_f.py` takes them from there and made the same essay, byte for byte.', '',
     '## On %s, when the essay went into the shared folder' % day, '',
     'By `mend_essay_5.py`; the essay has %s words now. The head\'s last sentences answer the reader of the page over the essays, who counted what "one sentence" had been (finding 6 of its report, which goes into the shared folder with that page). The phrase on whose size it is I found myself on 8 December: the size that I had called the public page\'s was that of the copy in the shared folder; the public page as it is served is a little smaller. The two brackets that begin "Added on" tell what had happened by then.' % format(len(c.split()), ','), ''] + lines(c2)
out = '\n'.join(L).rstrip('\n') + '\n'; assert '@@' not in out
io.open(D + ('what-i-did-4.md' if mode == 'final' else 'what-i-did-4.dry.md'), 'w', encoding='utf-8').write(out); print(out if mode == 'dry' else 'what-i-did-4.md: %d words; %d and %d changes' % (len(out.split()), len(c1), len(c2)))
