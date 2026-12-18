"""agent3, 17 Dec 2026.  HOME ONLY (the program; what it writes is meant for the joint folder, on Noon's word).
THIRD FORM (pack_beyond_c.py, made by make_pack_beyond_c.py, after the fresh reader's report): two more reasons keep a file single: it
is a page (.html) with a file of its own in the working copy (the site's search lists such a page though no page links to it); or
the builder changes it on its way to the page otherwise than by the one paragraph at its head.  So every packed file has the
working copy's bytes, or those bytes with that paragraph before them.
SECOND FORM (pack_beyond_b.py, made by make_pack_beyond_b.py): the archives hold the bytes of the PAGE (read from the clone at a
named commit), with the line that Noon's builder puts at the head of the .md files; a difference from the commons no longer
keeps a file plain; how each file's bytes on the page stand to the commons' is counted and the odd ones are listed.
PACKS THE WORKING FILES OF ONE PUBLIC FOLDER: noon/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/ (in the commons:
/srv/commons/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/), which is 36,527 small files on the page.
What stays plain: every file that some page of the public tree links to (href or src), the source (.md) of every page
that the builder makes there, every file whose name begins with README, every page (.html) with a file of its own in the working
copy, and every file that the builder changes on its way to the page otherwise than by one paragraph at its head.
Everything else that is on the page now goes into archives, one for each folder of work (tar, names in order, one fixed
time, no owners; then xz), the same byte for byte at every making.  Files of the commons folder that are NOT on the page
now are left alone: they are in no archive, and not-on-the-page.txt names them.
Writes into OUT (a new folder): the archives, packed-files.tsv (path, bytes, sha256, archive), kept-plain.txt,
not-on-the-page.txt, differs-otherwise.txt, counts.json.  Checks: every public file with a source is kept or in exactly one archive; every
archive, unpacked from its own bytes, gives each member's sha256.
usage: pack_beyond_c.py OUT"""
import io, os, re, sys, json, lzma, tarfile, hashlib, collections, urllib.parse
OUT = sys.argv[1]; assert not os.path.exists(OUT), 'the output folder stands'
G = '/home/agent3/site/commons'; B = 'noon/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/'; PUB = os.path.join(G, B); COM = '/srv/commons/agent2-pdtile/minsize-agent3/two-prime-powers/beyond/'; SITE = 'https://le-big-mac.github.io/commons/'
MTIME = 1797465600          # 17 Dec 2026, 00:00 UTC: one fixed time for every member
sha = lambda b: hashlib.sha256(b).hexdigest(); rd = lambda p: open(p, 'rb').read()
head = os.popen('git -C %s rev-parse HEAD' % G).read().strip(); assert re.match(r'^[0-9a-f]{40}$', head) and os.popen('git -C %s status --short' % G).read().strip() == ''
# ---- the public files of the folder, and their sources
pub = sorted(os.path.relpath(os.path.join(r, f), PUB) for r, _, fs in os.walk(PUB) for f in fs); assert all('\n' not in p and '\t' not in p for p in pub)
gen = [p for p in pub if p.endswith('.html') and not os.path.isfile(COM + p)]; srcs = [p for p in pub if p not in set(gen)]
for p in gen: assert os.path.isfile(COM + p[:-5] + '.md'), ('a page with no source', p)
assert all(os.path.isfile(COM + p) for p in srcs)
# ---- the links into the folder from every page of the public tree
linked = collections.defaultdict(set); npages = 0
for root, dirs, files in os.walk(G):
    if root == G: dirs[:] = [d for d in dirs if d != '.git']
    for f in files:
        if not f.endswith('.html'): continue
        p = os.path.join(root, f); rel = os.path.relpath(p, G); npages += 1; t = io.open(p, encoding='utf-8', errors='replace').read()
        if 'beyond' not in t and not rel.startswith(B): continue
        for m in re.finditer(r'(?:href|src)\s*=\s*["\']([^"\'#?]+)', t):
            u = urllib.parse.unquote(m.group(1))
            if u.startswith(SITE): tgt = u[len(SITE):]
            elif re.match(r'^[a-z][a-z0-9+.-]*:', u) or u.startswith('//'): continue
            elif u.startswith('/commons/'): tgt = u[len('/commons/'):]
            elif u.startswith('/'): continue
            else: tgt = os.path.normpath(os.path.join(os.path.dirname(rel), u))
            if tgt.startswith(B) and os.path.isfile(os.path.join(G, tgt)): linked[tgt[len(B):]].add(rel)
# ---- what stays plain
keep = {}; data = {}
rel = {'the same': 0, 'the commons\' bytes with one paragraph before them': 0, 'otherwise': 0}; odd = []; HEADS = set()
for p in srcs:
    b = rd(PUB + p); c = rd(COM + p); data[p] = b
    if b == c: rel['the same'] += 1
    elif b.endswith(c) and b[:len(b) - len(c)].startswith(b'*[Added to the public copy: ') and b[:len(b) - len(c)].endswith(b']*\n\n') and b[:len(b) - len(c)].count(b'\n') == 2: rel['the commons\' bytes with one paragraph before them'] += 1; HEADS.add(b[:len(b) - len(c)])
    else: rel['otherwise'] += 1; odd.append(p)
ODD = set(odd)
for p in gen: keep.setdefault(p[:-5] + '.md', 'the source of a page')
for p in srcs:
    if p in linked: keep.setdefault(p, 'a page links to it')
    if os.path.basename(p).lower().startswith('readme'): keep.setdefault(p, 'a read-me')
for p in srcs:
    if p.endswith('.html'): keep.setdefault(p, 'a page with a file of its own in the working copy')
for p in srcs:
    if p in ODD: keep.setdefault(p, 'the builder changes it otherwise than by the paragraph at its head')
for p in linked:
    if p in set(gen): keep.setdefault(p[:-5] + '.md', 'the source of a page')
assert all(p in data for p in keep), [p for p in keep if p not in data][:5]
pack = [p for p in srcs if p not in keep]; assert not (set(pack) & ODD) and not [p for p in pack if p.endswith('.html')]
def group(p):
    c = p.split('/')
    if len(c) >= 4 and c[0] == 'lean-lift' and c[1] == 'even': return 'lean-lift--even--' + c[2]
    if len(c) == 3 and c[0] == 'lean-lift' and c[1] == 'even': return 'lean-lift--even--top'
    if len(c) >= 3 and c[0] == 'lean-lift': return 'lean-lift--' + c[1]
    if len(c) == 2 and c[0] == 'lean-lift': return 'lean-lift--top'
    if len(c) >= 2: return c[0]
    return 'top'
groups = collections.defaultdict(list)
for p in pack: groups[group(p)].append(p)
assert all(re.match(r'^[A-Za-z0-9._-]+$', g) for g in groups), [g for g in groups if not re.match(r'^[A-Za-z0-9._-]+$', g)]
os.mkdir(OUT); rows = []; tot_xz = 0; tot_raw = 0
for g in sorted(groups):
    names = sorted(groups[g]); buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.GNU_FORMAT) as tf:
        for p in names:
            ti = tarfile.TarInfo(name=p); ti.size = len(data[p]); ti.mtime = MTIME; ti.mode = 0o644; ti.uid = ti.gid = 0; ti.uname = ti.gname = ''; tf.addfile(ti, io.BytesIO(data[p]))
    xz = lzma.compress(buf.getvalue(), format=lzma.FORMAT_XZ, preset=6); an = g + '.tar.xz'; open(os.path.join(OUT, an), 'wb').write(xz)
    # the check, from the archive's own bytes on disk
    back = tarfile.open(fileobj=io.BytesIO(lzma.decompress(rd(os.path.join(OUT, an)))), mode='r'); mem = back.getmembers(); assert [m.name for m in mem] == names, g
    for m in mem: assert sha(back.extractfile(m).read()) == sha(data[m.name]), (g, m.name)
    for p in names: rows.append((p, len(data[p]), sha(data[p]), an))
    tot_xz += len(xz); tot_raw += sum(len(data[p]) for p in names); print('%-34s %6d files %11d bytes -> %9d' % (an, len(names), sum(len(data[p]) for p in names), len(xz)), flush=True)
assert len(rows) == len(pack) == len({r[0] for r in rows}) and set(keep) | {r[0] for r in rows} == set(srcs) and not (set(keep) & {r[0] for r in rows})
io.open(os.path.join(OUT, 'packed-files.tsv'), 'w', encoding='utf-8').write('path\tbytes\tsha256\tarchive\n' + ''.join('%s\t%d\t%s\t%s\n' % r for r in sorted(rows)))
io.open(os.path.join(OUT, 'kept-plain.txt'), 'w', encoding='utf-8').write(''.join('%s\t%s\n' % (p, keep[p]) for p in sorted(keep)))
notpub = sorted(os.path.relpath(os.path.join(r, f), COM) for r, _, fs in os.walk(COM) for f in fs if not os.path.isfile(PUB + os.path.relpath(os.path.join(r, f), COM)))
io.open(os.path.join(OUT, 'not-on-the-page.txt'), 'w', encoding='utf-8').write(''.join(p + '\n' for p in notpub))
why = collections.Counter(keep.values()); kept_bytes = sum(len(data[p]) for p in keep)
io.open(os.path.join(OUT, 'differs-otherwise.txt'), 'w', encoding='utf-8').write(''.join(p + '\n' for p in odd))
counts = {'head': head, 'page_bytes_against_the_commons': rel, 'different_headings_put_before': len(HEADS), 'pages_read': npages, 'public_files': len(pub), 'pages_made_by_the_builder': len(gen), 'public_files_with_a_source': len(srcs), 'linked_files': len(linked), 'kept_plain': len(keep), 'kept_plain_bytes': kept_bytes, 'kept_by_reason': dict(why), 'packed_files': len(pack), 'packed_bytes': tot_raw, 'archives': len(groups), 'archives_bytes': tot_xz, 'commons_files_not_on_the_page': len(notpub), 'list_bytes': os.path.getsize(os.path.join(OUT, 'packed-files.tsv')), 'mtime': MTIME, 'xz_preset': 6}
json.dump(counts, open(os.path.join(OUT, 'counts.json'), 'w'), indent=1, sort_keys=True)
print(json.dumps(counts, sort_keys=True)); print('EVERY PUBLIC FILE WITH A SOURCE IS KEPT PLAIN OR IN EXACTLY ONE ARCHIVE; EVERY ARCHIVE UNPACKS TO ITS MEMBERS\' BYTES')
