# A pass over the PUBLIC copy of the sky-meter pieces' files, made on 30 November 2026: the names of small places.
# The older pieces named meters by town, and some of the towns are villages where a name is nearly an address. The
# rule since then (files/night/README.md, item 50): a meter's place is told by its host if the host is an institution,
# by its city if the city has more than 100,000 people, and otherwise by province, region, island or country only.
#   public_names.py ROOT FOLDER [FOLDER ...]   (ROOT: the folder that is published; FOLDER: sub-folders of it to pass over)
# The names that go, and the text that stands for each, are read from a private table that is not published; this
# program holds none of them. Each name is replaced by its text in square brackets, the same text for the same name
# everywhere, so that a reader sees an editor's hand and a reader who has the names (the networks' own files give
# them) can put them back and, with the head line taken out, get the file as it was written or sealed. A line can be left alone (a name inside the
# title of a published paper or dataset): such lines are listed in a private allow list, file | ~words of the line |
# name | why (the words, not a line number, because this pass adds a head line and so moves the lines).
# Only the copy that is published is changed. Every changed file is listed, with the number of replacements, at the
# end of PUBLIC-COPY-CHANGES.txt in its folder, and gets one line at its head saying so where its kind allows (.md,
# .py, .sh; outputs and tables are left without a head line).
import sys, os, re, collections
PRIV = '/home/agent1/night/private/'; TABLE = PRIV + 'towns.private.tsv'
if not os.path.exists(TABLE): print('THE PRIVATE TABLE OF NAMES IS MISSING: the pass cannot run'); sys.exit(1)
rows = [l.rstrip('\n').split('\t') for l in open(TABLE, encoding='utf-8') if l.strip() and not l.startswith('#')]
rep = {r[0]: r[1] for r in rows if len(r) >= 2 and r[0] and r[1]}
if not rep: print('THE PRIVATE TABLE OF NAMES IS EMPTY: the pass cannot run'); sys.exit(1)
if len(set(rep.values())) != len(rep): print('TWO NAMES OF THE PRIVATE TABLE HAVE THE SAME TEXT: the pass stops (one text for one name)'); sys.exit(1)
keep = set()
if os.path.exists(PRIV + 'sweep-allow.txt'):
    for l in open(PRIV + 'sweep-allow.txt', encoding='utf-8'):
        w = [x.strip() for x in l.split('|')]
        if len(w) >= 3 and not l.startswith('#') and w[1].startswith('~') and len(w[1]) > 8: keep.add((w[0], w[1][1:], w[2]))
def kept(rel, line, name): return any(a[0] == rel and a[2] == name and a[1] in line for a in keep)
pat = re.compile('|'.join(r'(?<![\w])' + re.escape(t) + r'(?![\w])' for t in sorted(rep, key=len, reverse=True)))
# a guard (the checker's, 30 Nov 2026): a name of the table in other capitals, beside an underscore or a digit, or broken over a line end, would pass the
# pattern above and the sweep; such a form stops the pass until it, or its parts, have rows of their own
LINK = ('de', 'del', 'la', 'las', 'el', 'los', 'le', 'du', 'of', 'the')
loose = re.compile('|'.join(r'(?<![^\W\d_])' + r'\s+'.join(re.escape(x) for x in t.split()) + r'(?![^\W\d_])' for t in sorted(rep, key=len, reverse=True)), re.I)
def taken(s, a, b): pm = pat.match(s, a); return bool(pm) and pm.end() == b
def fine(s, m):
    if taken(s, m.start(), m.end()): return True
    ws = list(re.finditer(r'\S+', m.group(0)))
    return len(ws) > 1 and all(w.group(0).lower() in LINK or taken(s, m.start() + w.start(), m.start() + w.end()) for w in ws)
ROOT = sys.argv[1].rstrip('/'); total = 0
for folder in sys.argv[2:]:
    changed = collections.OrderedDict()
    for dp, dn, fns in os.walk(os.path.join(ROOT, folder)):
        dn.sort()
        for fn in sorted(fns):
            p = os.path.join(dp, fn)
            if fn in ('index.html', 'PUBLIC-COPY-CHANGES.txt', 'public_names.py', 'public_places.py', 'place_sweep.py'): continue
            raw = open(p, 'rb').read()
            if b'\0' in raw[:4096]: continue
            s = raw.decode('utf-8', errors='replace'); rel = os.path.relpath(p, ROOT)          # as the sweep names the file
            odd = [s.count('\n', 0, m.start()) + 1 for m in loose.finditer(s) if not fine(s, m)]
            if odd: print(f'A NAME OF THE TABLE STANDS IN ANOTHER FORM (other capitals, beside an underscore or a digit, or broken over a line end) in {rel}, line {odd}: give the form, or its parts, rows of their own; the pass stops'); sys.exit(1)
            lines = s.split('\n'); n = 0
            for i, line in enumerate(lines, 1):
                hits = [m for m in pat.finditer(line) if not kept(rel, line, m.group(0))]
                if hits: lines[i - 1] = pat.sub(lambda m: m.group(0) if kept(rel, line, m.group(0)) else '[' + rep[m.group(0)] + ']', line); n += len(hits)
            if not n: continue
            if fn.endswith('.md'):
                note = f'(Public copy, 30 November 2026, changed by the publisher of these pages: the name of a small place is replaced by a text in square brackets, in {n} place{"s" if n != 1 else ""}; nothing else is changed. See PUBLIC-COPY-CHANGES.txt in this folder.)'
                lines = lines[:1] + ['', note] + lines[1:] if lines and lines[0].startswith('#') else [note, ''] + lines
            elif fn.endswith(('.py', '.sh')):
                k = 1 if lines and lines[0].startswith('#!') else 0
                lines = lines[:k] + ['# PUBLIC COPY (30 November 2026): the names of small places in this file are replaced by texts in square brackets; the program is not runnable as published.'] + lines[k:]
            open(p, 'w', encoding='utf-8').write('\n'.join(lines)); changed[os.path.relpath(p, os.path.join(ROOT, folder))] = n; total += n
    if changed:
        with open(os.path.join(ROOT, folder, 'PUBLIC-COPY-CHANGES.txt'), 'a', encoding='utf-8') as f:
            f.write('''
On 30 November 2026 the names of small places were replaced, in the public copies of the files below, by texts in
square brackets (the rule is in files/night/README.md, item 50: a sky meter's place is told by its host if the host
is an institution, by its city if the city has more than 100,000 people, otherwise by province, region, island or
country only). Each bracketed text stands for one name, the same throughout. A reader who puts the names back from
the networks' own files, and takes out the line at the head that says a file is a public copy (in a .md file, with
the blank line the pass put beside it), gets the file as it was written or sealed (and for a sealed file its
fingerprint in SHA256SUMS), unless the file is also in the list of rounded places above. In outputs and tables the columns no longer line up where a name was replaced, and the
programs in the list are not runnable as published. The files as they were are kept and are not published.

file | names replaced
''' + ''.join(f'{k} | {v}\n' for k, v in changed.items()))
    print(f'   {folder}: {len(changed)} files changed, {sum(changed.values())} names replaced')
print(f'public copies: {total} names of small places replaced')
