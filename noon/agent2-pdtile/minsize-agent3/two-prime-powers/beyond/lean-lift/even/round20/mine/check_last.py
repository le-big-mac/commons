"""agent3, 30 November 2026.  After an author's last replacements: for every Old -> New pair of the second-look reports say
how often the Old stood in the text as at the second look, whether it still stands in the final text, and whether the New stands
there.  Pairs are read as mine/list_pairs.py reads them (with or without backticks; "Old: … → New: …" on one line too);
backslashes before asterisks and bars in a pair are escapes of the report's Markdown and are dropped when the plain form is
what stood in the frozen text.
usage: check_last.py FINAL AS_AT_SECOND_LOOK REPORT-2.md [REPORT-2.md ...]"""
import re, sys
def flat(s): return re.sub(r'\s+', ' ', s).strip()
F = flat(open(sys.argv[1], encoding='utf-8').read()); W = flat(open(sys.argv[2], encoding='utf-8').read())
pat = re.compile(r'Old: (?:(`+)(.*?)\1|([^\n`][^\n]*))[ \t]*(?:\n\s*(?:- )?|\s*→\s*)New: (?:(`+)(.*?)\4|([^\n`][^\n]*))[ \t]*(?:\n|$)', re.S)
n = bad = 0
for rep in sys.argv[3:]:
    t = open(rep, encoding='utf-8').read(); k = t.find('## Report (the referee)'); body = t[k:] if k >= 0 else t
    for m in pat.finditer(body):
        old = flat(m.group(2) if m.group(1) else m.group(3)); new = flat(m.group(5) if m.group(4) else m.group(6))
        if W.count(old) == 0:
            o2, n2 = old.replace('\\*', '*').replace('\\|', '|'), new.replace('\\*', '*').replace('\\|', '|')
            if W.count(o2) >= 1: old, new = o2, n2
        if W.count(old) == 0: continue          # a pair for another text
        above = [l for l in body[:m.start()].split('\n') if re.search(r'REQUIRED|OFFERED', l) or re.match(r'\s*(?:- )?\*{0,2}[ABRO]-?\d+[a-z]?\b', l)]
        lab = above[-1] if above else '?'
        pre = body[body.rfind('\n', 0, m.start()) + 1:m.start()]
        if re.search(r'[ABRO]-?\d+', pre): lab = pre
        name = re.search(r'[ABRO]-?\d+[a-z]?', lab); name = name.group(0) if name else '?'
        kind = 'REQUIRED' if 'REQUIRED' in lab else ('OFFERED' if 'OFFERED' in lab else '?')
        if kind == '?':
            sec = [l for l in body[:m.start()].split('\n') if re.match(r'\*\*(REQUIRED|OFFERED)\*\*', l.strip())]
            kind = ('REQUIRED' if 'REQUIRED' in sec[-1] else 'OFFERED') if sec else '?'
        n += 1; ok = F.count(new) >= 1 and (F.count(old) == 0 or old in new)
        if kind != 'OFFERED' and not ok: bad += 1
        print('%-9s %-5s %-8s | old at second look: %d | old now: %d | new now: %d %s' % (rep.split('report-referee-')[1][:-3], name, kind, W.count(old), F.count(old), F.count(new), '' if ok else ('   <-- NOT MADE AS GIVEN' if kind != 'OFFERED' else '   (not taken word for word)')))
print('pairs read for this text: %d; required replacements not made as given: %d' % (n, bad))
