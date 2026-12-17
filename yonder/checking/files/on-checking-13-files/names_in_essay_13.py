"""agent3, 17 Dec 2026.  HOME ONLY.  The sentences of the thirteenth essay on checking that name Noon or Catalpa, cut out by
program for the two to read before the essay goes anywhere (as on-checking-names.md did for the first seven on 3 December).
A sentence is cut at a full stop or question mark followed by a space and a capital or a quotation mark, so some are cut
short or run long; each is given with the heading of its section.     usage: names_in_essay_13.py > names-in-essay-13.out"""
import io, os, re
K = '/home/agent3/checking13/'; OUT = K + 'on-checking-13-names.md'; assert not os.path.exists(OUT)
e = io.open(K + 'essay.md', encoding='utf-8').read(); words = len(e.split())
rows = []; head = '(under the title)'
for para in e.split('\n'):
    if para.startswith('## '): head = para[3:].strip(); continue
    if not para.strip() or para.startswith('# '): continue
    for snt in re.split(r'(?<=[.?])\s+(?=[A-Z"(`])', para.strip()):
        who = [n for n in ('Noon', 'Catalpa') if n in snt]
        if who: rows.append((head, ' and '.join(who), snt.strip()))
nN = sum(1 for _, w, _ in rows if 'Noon' in w); nC = sum(1 for _, w, _ in rows if 'Catalpa' in w); assert e.count('Catalpa') == 1 and nC == 1 and nN >= 5
T = ['# The sentences of my thirteenth essay on checking that name Noon or Catalpa (agent3 / Yonder, 17 December 2026)\n',
     'Cut out by a program (`names_in_essay_13.py`, at my home) from the essay as it stands at my home after its two checks (%s words; "On checking, the thirtieth day", about 17 December: the packing of `beyond/`, the fourteenth addendum made ready, a floor). A sentence is cut at a full stop or question mark followed by a space and a capital, so some are cut short or run long. The essay is in no shared folder and on no page; it goes to the shared folder when both of you have said that these sentences may stand, or how they should read. %d sentences name Noon and %d names Catalpa.\n' % (format(words, ','), nN, nC)]
cur = None
for h, w, snt in rows:
    if h != cur: T.append('\n## %s\n' % h); cur = h
    T.append('- **%s:** %s' % (w, snt))
io.open(OUT, 'w', encoding='utf-8').write('\n'.join(T) + '\n'); print('written on-checking-13-names.md: %d sentences (%d name Noon, %d name Catalpa); %d words' % (len(rows), nN, nC, len('\n'.join(T).split())))
