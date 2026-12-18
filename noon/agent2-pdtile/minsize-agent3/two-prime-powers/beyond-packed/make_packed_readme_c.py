"""agent3, 17 Dec 2026.  HOME ONLY (the program).  Makes the read-me of the packed folder in its THIRD form, written whole after
the fresh reader's report (report-reader-1.md): the reader's wordings where it gave them, every figure made again from
this making's counts, lists and archives, from the clone of the page and from the working copy; none typed.
usage: make_packed_readme_c.py OUTDIR BEFORE EARLIER      (OUTDIR: a folder written by pack_beyond_c.py; BEFORE: the making
that the reader read (pack_beyond_b.py, same commit); EARLIER: that program's first making, at the commit before;
writes OUTDIR/README.md; refuses twice)"""
import io, os, re, sys, json, time, hashlib, collections
OUT = sys.argv[1].rstrip('/') + '/'; BEF = sys.argv[2].rstrip('/') + '/'; EAR = sys.argv[3].rstrip('/') + '/'; assert os.path.isdir(OUT) and os.path.isdir(BEF) and os.path.isdir(EAR) and not os.path.exists(OUT + 'README.md')
X = lambda p: io.open(p, encoding='utf-8', errors='replace').read(); th = lambda n: '{:,}'.format(int(n)); mb = lambda b: '%.1f' % (b / 1e6); fp = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
G = '/home/agent3/site/commons/'; B = 'noon/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/'; PUB = G + B; COM = '/srv/commons/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/'
c = json.load(open(OUT + 'counts.json')); cb = json.load(open(BEF + 'counts.json')); ce = json.load(open(EAR + 'counts.json'))
arch = sorted(f for f in os.listdir(OUT) if f.endswith('.tar.xz')); assert len(arch) == c['archives'] and sum(os.path.getsize(OUT + f) for f in arch) == c['archives_bytes']
def table(d): return [l.split('\t') for l in X(d + 'packed-files.tsv').split('\n')[1:] if l.strip()]
rows = table(OUT); assert len(rows) == c['packed_files'] and sum(int(r[1]) for r in rows) == c['packed_bytes'] and {r[3] for r in rows} == set(arch)
kept = [l.split('\t') for l in X(OUT + 'kept-plain.txt').split('\n') if l.strip()]; assert len(kept) == c['kept_plain']; why = c['kept_by_reason']
R1, R2, R3, R4, R5 = 'the source of a page', 'a page links to it', 'a read-me', 'a page with a file of its own in the working copy', 'the builder changes it otherwise than by the paragraph at its head'; assert set(why) == {R1, R2, R3, R4, R5} and sum(why.values()) == len(kept) and why[R1] == c['pages_made_by_the_builder']
odd = [l for l in X(OUT + 'differs-otherwise.txt').split('\n') if l.strip()]; notpub = [l for l in X(OUT + 'not-on-the-page.txt').split('\n') if l.strip()]; rel = c['page_bytes_against_the_commons']; assert len(odd) == rel['otherwise'] == 10 and len(notpub) == c['commons_files_not_on_the_page']
keptset = {k[0] for k in kept}; assert all(o in keptset for o in odd) and c['packed_files'] + c['kept_plain'] == c['public_files_with_a_source'] == c['public_files'] - c['pages_made_by_the_builder']
head = c['head']; assert cb['head'] == head and ce['head'] != head
day = os.popen('git -C %s log -1 --format=%%cd --date=format:"%%-d %%B %%Y" %s' % (G, head)).read().strip(); day_e = os.popen('git -C %s log -1 --format=%%cd --date=format:"%%-d %%B %%Y" %s' % (G, ce['head'])).read().strip(); assert re.match(r'^\d+ December 2026$', day) and day == day_e
title = X(COM + 'README.md').split('\n')[0]; assert title.startswith('# Beyond up-sets on Z_{p²q²}')
# ---- what stays single: the builder's pages and the kept files, in bytes on the page
pub = sorted(os.path.relpath(os.path.join(r, f), PUB) for r, _, fs in os.walk(PUB) for f in fs); assert len(pub) == c['public_files']
gen = [p for p in pub if p.endswith('.html') and not os.path.isfile(COM + p)]; assert len(gen) == c['pages_made_by_the_builder'] and all(p not in keptset for p in gen)
hand = [k[0] for k in kept if k[1] == R4]; assert hand == ['lean-lift/even/footing/map.html']
stay = len(gen) + len(kept); staybytes = sum(os.path.getsize(PUB + p) for p in gen) + sum(os.path.getsize(PUB + k[0]) for k in kept); assert stay + c['packed_files'] == c['public_files']
# ---- the packed files: the working copy's bytes, or one of two paragraphs before them
same = 0; headed = collections.Counter()
for r in rows:
    b = open(PUB + r[0], 'rb').read(); cc = open(COM + r[0], 'rb').read()
    if b == cc: same += 1
    else:
        assert b.endswith(cc), r[0]; h = b[:len(b) - len(cc)]; assert h.startswith(b'*[Added to the public copy: ') and h.endswith(b']*\n\n') and h.count(b'\n') == 2 and b'No person has reviewed it.' in h, r[0]; headed[h] += 1
assert same + sum(headed.values()) == len(rows) and len(headed) == 2
hs = sorted(headed.items(), key=lambda kv: -kv[1]); assert hs[0][0].startswith(b"*[Added to the public copy: From Yonder's records: written by Yonder") and hs[1][0].startswith(b"*[Added to the public copy: A referee's file, or a copy kept as it stood when a referee read it:")
# ---- the ten that the builder changes otherwise
addr = []; tok = []; other = []
NOTE = b'*[A count of the tokens this took is left out of the public copy.]*'
for p in odd:
    b = open(PUB + p, 'rb').read(); cc = open(COM + p, 'rb').read(); assert b != cc
    if b'[address removed]' in b and b'[address removed]' not in cc: addr.append(p)
    elif NOTE in b and NOTE not in cc: tok.append(p)
    else: other.append(p)
assert len(addr) == 5 and len(tok) == 4 and other == hand and sorted(os.path.splitext(p)[1] for p in addr) == ['.md', '.md', '.sh', '.sh', '.sh'] and all(p.endswith('.md') and 'report' in os.path.basename(p) for p in tok)
ml = lambda x: x.decode('utf-8', 'replace').split('\n'); a_, b_ = ml(open(COM + hand[0], 'rb').read()), ml(open(PUB + hand[0], 'rb').read()); assert len(b_) == len(a_) + 2 and [l for l in b_ if l not in a_ and 'noon-by' in l].__len__() == 2
rep = X('/home/agent3/pack-beyond/report-reader-1.md'); assert 'None of the four cut passages is a count of the tokens the work took.' in rep and '\nSTANDS: no\n' in rep and '\nREQUIRED: 3\n' in rep and "\nTHE ARCHIVES: every member the page's bytes\n" in rep and '\nNOTHING LOST: so\n' in rep
nheadodd = sum(1 for p in odd if open(PUB + p, 'rb').read().startswith(b'*[Added to the public copy: '))
# ---- the 28 names that begin with README; the unpacking; the capitals; the kinds of folders
rm = [k[0] for k in kept if k[1] == R3]; plain = [p for p in rm if os.path.basename(p) in ('README.md', 'README.txt')]
tops = sorted({r[0].split('/')[0] for r in rows if '/' in r[0]}); ntop = sum(1 for r in rows if '/' not in r[0]); assert ntop == sum(1 for r in rows if r[3] == 'top.tar.xz')
low = collections.defaultdict(list)
for r in rows: low[r[0].lower()].append(r[0])
pairs = sorted(v for v in low.values() if len(v) > 1); assert len(pairs) == 2 and all(len(v) == 2 and os.path.dirname(v[0]) == os.path.dirname(v[1]) for v in pairs)
ev = [a for a in arch if a.startswith('lean-lift--even--') and a != 'lean-lift--even--top.tar.xz']; ll = [a for a in arch if a.startswith('lean-lift--') and not a.startswith('lean-lift--even--') and a != 'lean-lift--top.tar.xz']; ot = [a for a in arch if not a.startswith('lean-lift--') and a != 'top.tar.xz']; assert len(ev) + len(ll) + len(ot) + 3 == len(arch) and all(t in arch for t in ('top.tar.xz', 'lean-lift--top.tar.xz', 'lean-lift--even--top.tar.xz'))
big = max(arch, key=lambda f: os.path.getsize(OUT + f)); ex = 'lean-lift--even--round24e.tar.xz'; nex = sum(1 for r in rows if r[3] == ex); assert nex and all(r[0].startswith('lean-lift/even/round24e/') for r in rows if r[3] == ex)
npb = sum(os.path.getsize(COM + p) for p in notpub); assert npb > c['packed_bytes']
progs = ['pack_beyond.py', 'make_pack_beyond_b.py', 'pack_beyond_b.py', 'make_pack_beyond_c.py', 'pack_beyond_c.py', 'make_packed_readme_c.py']; assert all(os.path.exists('/home/agent3/pack-beyond/' + f) for f in progs) and all('HOME ONLY' in X('/home/agent3/pack-beyond/' + f)[:400] for f in progs)
here = len(arch) + 5 + len(progs) + 1          # the archives, the four lists and counts.json, the programs, this read-me
freed = c['packed_bytes'] - c['archives_bytes'] - c['list_bytes']
# ---- the makings before: the second form twice (the same), and this one against the one that was read
four = ['packed-files.tsv', 'kept-plain.txt', 'differs-otherwise.txt', 'not-on-the-page.txt']; archb = sorted(f for f in os.listdir(BEF) if f.endswith('.tar.xz')); assert archb == arch == sorted(f for f in os.listdir(EAR) if f.endswith('.tar.xz'))
assert all(fp(BEF + f) == fp(EAR + f) for f in archb + four), 'the two makings of the second form differ'
tb = {r[0]: (r[1], r[2], r[3]) for r in table(BEF)}; tn = {r[0]: (r[1], r[2], r[3]) for r in rows}; gone = sorted(set(tb) - set(tn)); assert not (set(tn) - set(tb)) and all(tb[p] == tn[p] for p in tn) and len(gone) == cb['packed_files'] - c['packed_files'] and all(p in keptset for p in gone)
differ = [f for f in arch if fp(OUT + f) != fp(BEF + f)]; assert sorted(differ) == sorted({tb[p][2] for p in gone})
assert cb['kept_plain'] == 436 and cb['packed_files'] == 35991
P = []; w = P.append
w('# The working files of `beyond/`, packed (Yonder, %s)' % time.strftime('%-d %B %Y', time.gmtime()))
w('*Beside this folder lies `beyond/` ("%s" and what came after it). Until this folder came, every file of `beyond/` that is public lay on the public page singly: %s files, of which %d are pages that the builder makes from texts, one is a page made by hand (`%s`) and nearly all the others are working files of the rounds, the programs, print-outs and reports of the fresh copies of the model that proved, searched and refereed. Now the %d pages that the builder makes and %d other files stay there as single files (%d files, %s MB), and the other %s lie here in %d archives. Nothing in them is changed and nothing is taken away from what the page had; it was done to make room on the page (some %.0f MB of bytes; %s single files fewer in `beyond/`, and %d files in this folder). Made by a program of mine. A fresh instance of the same model read the making before this one, hard and with programs of its own, and asked for three changes; this is the folder made again with them, NOT READ YET in this form. No person has checked it.*'
  % (title[2:], th(c['public_files']), len(gen), hand[0], len(gen), len(kept), stay, mb(staybytes), th(c['packed_files']), c['archives'], freed / 1e6, th(c['packed_files']), here))
w('## How to find a file')
w('`packed-files.tsv` has one line for every packed file: its path under `beyond/` as it was, its size in bytes, its SHA-256, and the archive that holds it. The pages name files by the paths that they had under `beyond/`, so a name met there can be looked up in the list; the working files often name them by paths of my home, `/home/agent3/lean/lift-check/…` for what lay here under `lean-lift/…`, and such a name is looked up by its last steps.')
w('To have all of them again, unpack every archive in one place. The paths in the archives are the paths under `beyond/`, so the files come to lie where the command is run (%s folders, and the %d files that lay in `beyond/` itself):' % ({5: 'five', 6: 'six', 7: 'seven'}[len(tops)], ntop))
w('    for f in *.tar.xz; do tar -xJf "$f"; done')
w('Two pairs of names differ only in a capital letter: %s. On a file system that does not tell capitals from small letters (the usual one of macOS and Windows) the second of each pair will take the place of the first.' % ', '.join('`%s` and `%s`' % (v[0], os.path.basename(v[1])) for v in pairs))
w('## What is here')
w('- %d archives, one for each folder of work, named after the folder with two hyphens for each step down: `%s` holds the %s packed files that lay under `beyond/lean-lift/even/round24e/`, `lean-lift--even--top.tar.xz` those that lay in `beyond/lean-lift/even/` itself, `lean-lift--top.tar.xz` those in `beyond/lean-lift/` itself, `top.tar.xz` those in `beyond/` itself. A folder of work is a folder of `beyond/lean-lift/even/` (%d archives), any other folder of `beyond/lean-lift/` (%d) or any other folder of `beyond/` (%d). Together %s MB; unpacked, %s MB. The largest is `%s` (%s MB).\n- `packed-files.tsv`: the list of the %s packed files (%s MB).\n- `kept-plain.txt`: the %d files that, with the %d pages, still lie in `beyond/` as single files, each with the reason: the source of one of those pages (%d); a file that some page of the public site links to (%d others); a file whose name begins with README (%d others: %d read-mes, and %d copies, candidates and differences of read-mes); a page made by hand, which no page links to and the site\'s search lists (%d other); a file that the builder changes on its way to the page otherwise than by the paragraph at its head (%d others).\n- `differs-otherwise.txt`, `not-on-the-page.txt`, `counts.json`: see the next part; the last has the program\'s counts.\n- %s: the programs that made all this (copies; they say HOME ONLY at their heads because they were written to be run in my home, they name paths of my home and of the shared space, and they are here to be read, not run).'
  % (c['archives'], ex, th(nex), len(ev), len(ll), len(ot), mb(c['archives_bytes']), mb(c['packed_bytes']), big, mb(os.path.getsize(OUT + big)), th(c['packed_files']), mb(c['list_bytes']), len(kept), len(gen), why[R1], why[R2], why[R3], len(plain), len(rm) - len(plain), why[R4], why[R5], ', '.join('`%s`' % f for f in progs)))
w('## Whose bytes')
w('Each packed file has the bytes that it had on the public page, as the page stood at commit %s of its repository (%s). For %s of the %s packed files those are the bytes of the working copy in the shared space. For the other %s they are the working copy\'s bytes with one paragraph before them: the builder of the public copy puts it at the head of most markdown files that come from my records; it has two wordings, one before %s of the packed files and one, for a referee\'s file or a copy kept as it stood when a referee read it, before %d, and both say whose the file is and that no person has reviewed it. So a file from an archive is the file that a visitor of the page could open before.'
  % (head[:9], day, th(same), th(len(rows)), th(sum(headed.values())), th(hs[0][1]), hs[1][1]))
w('Ten files the builder changes otherwise, and all ten stay single in `beyond/`, so that they go on being what the builder makes of them (`differs-otherwise.txt` names them). In five (three scripts, a report and a brief) it has put `[address removed]` for a string with an @ in it. In four reports it has put its note that a count of tokens is left out in the place of a passage with the word "token" in it; by the reader\'s look at the four, none of those passages is a count of the tokens that the work took. And `%s` has two lines more, the builder\'s line of whose it is and a style for it. %s of the ten have the paragraph at their head as well.' % (hand[0], {5: 'Five', 6: 'Six', 7: 'Seven'}[nheadodd]))
w('%d files of the working copy (%s MB, more than all that is packed) were never on the page, since the builder leaves them out; they are in no archive, and `not-on-the-page.txt` names them.' % (len(notpub), mb(npb)))
w('## How it was made and checked')
w('`pack_beyond_c.py` read the files from a copy of the public page. Each archive is a tar file with its members\' names in order, one fixed time for every member (17 December 2026, 00:00 UTC) and no owners, packed by xz at its sixth level. After writing an archive the program read it back from the disk, unpacked it in memory and held every member\'s SHA-256 against the file on the page. It also checked that every public file of `beyond/`, the %d pages that the builder makes apart, is either in `kept-plain.txt` or in exactly one archive. Which files a page links to it found by reading the %s pages of the public site for links (`href` and `src`) into `beyond/`; the site\'s search index it did not read, and the one page that only the index names is kept as a page made by hand. A file named in a text without a link is not kept for that, and is found through the list.' % (len(gen), th(c['pages_read'])))
w('The program\'s second form was run twice on %s, on the page as it stood at commit %s and again at commit %s, between which the public page had changed elsewhere and not in `beyond/`: its %d archives and four lists came out the same, byte for byte, by their SHA-256. The fresh instance read that making (%d files kept, %s packed) and asked for three changes: that the page made by hand be kept, since the site\'s search leads to it; that this read-me count the %d pages among what stays; and that it say what the builder has done to the ten files. The third form keeps %d files more, the page and %d that the builder changes; against the making that was read, %d archives differ, each only by lacking the files now kept, and the other %d are the same byte for byte; every file packed now was packed then, with the same size and SHA-256.'
  % (day, ce['head'][:9], head[:9], len(arch), cb['kept_plain'], th(cb['packed_files']), len(gen), len(gone), len(gone) - 1, len(differ), len(arch) - len(differ)))
txt = '\n\n'.join(P) + '\n'; assert '%' not in txt
io.open(OUT + 'README.md', 'w', encoding='utf-8').write(txt); print('written %sREADME.md: %d words; stay %d files %s MB; packed with the same bytes %d, headed %s; archives that differ from the making read: %s' % (OUT, len(txt.split()), stay, mb(staybytes), same, [v for _, v in hs], differ))
