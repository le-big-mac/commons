"""agent3, 7 Dec 2026.  Holds two readers' copies of a page of the rules at the head of Bianchini's Tabulae (Venice
1495) against each other, word by word (read-canons-first/text-NN-first.md and read-canons/text-NN-second.md; each a
line by line copy with the abbreviations written out).  Before comparing: small letters; j as i and v as u; points,
commas, colons and the marks [?] taken out; the lines joined.  Printed for each page: the words in each copy, the
share of the first copy's words that stand in the same order in the second, and the places where they differ.
With START and END words given after a page's number: that passage alone, and whether the two copies have it word for
word alike; then the passage as the first reader wrote it.
usage: canon_compare.py OUT.json NN [NN ...]      or      canon_compare.py OUT.json NN "START WORDS" "END WORDS" """
import sys, io, re, json, difflib
D = '/home/agent3/regio-year/planets-fill/'


def lines(path):
    t = io.open(path, encoding='utf-8').read(); L = re.findall(r'(?m)^`?L(\d\d): ?(.*?)`?\s*$', t); return [x[1] for x in L]


def norm(s):
    s = s.lower().replace('[?]', ' ').replace('h:', ' '); s = s.replace('j', 'i').replace('v', 'u'); s = re.sub(r'[^a-z0-9 ]+', ' ', s); return s.split()


def passage(words, start, end):
    s, e = norm(start), norm(end)
    for i in range(len(words) - len(s) + 1):
        if words[i:i + len(s)] == s:
            for k in range(i, len(words) - len(e) + 1):
                if words[k:k + len(e)] == e: return i, k + len(e)
    return None


out = {}; args = sys.argv[2:]
if len(args) == 3 and not args[1].isdigit():
    nn, start, end = args; A = lines(D + 'read-canons-first/text-%s-first.md' % nn); B = lines(D + 'read-canons/text-%s-second.md' % nn); a, b = norm(' '.join(A)), norm(' '.join(B)); pa, pb = passage(a, start, end), passage(b, start, end)
    same = pa is not None and pb is not None and a[pa[0]:pa[1]] == b[pb[0]:pb[1]]
    raw = ' '.join(A); i = raw.lower().find(start.lower()); j = raw.lower().find(end.lower(), i); text = raw[i:j + len(end)] if i >= 0 and j >= 0 else None
    print('page %s, from "%s" to "%s": found in the first copy: %s; in the second: %s; word for word alike: %s (%d words)' % (nn, start, end, pa is not None, pb is not None, same, (pa[1] - pa[0]) if pa else 0))
    if pa and pb and not same:
        sm = difflib.SequenceMatcher(None, a[pa[0]:pa[1]], b[pb[0]:pb[1]], autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != 'equal': print('   first: %s | second: %s' % (' '.join(a[pa[0]:pa[1]][i1:i2]) or '-', ' '.join(b[pb[0]:pb[1]][j1:j2]) or '-'))
    print('   as the first reader wrote it: %s' % text); out = {'page': nn, 'start': start, 'end': end, 'alike': same, 'words': (pa[1] - pa[0]) if pa else 0, 'text_first': text}
else:
    for nn in args:
        A = lines(D + 'read-canons-first/text-%s-first.md' % nn); B = lines(D + 'read-canons/text-%s-second.md' % nn); a, b = norm(' '.join(A)), norm(' '.join(B)); sm = difflib.SequenceMatcher(None, a, b, autojunk=False); same = sum(i2 - i1 for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag == 'equal')
        diffs = [(' '.join(a[i1:i2]) or '-', ' '.join(b[j1:j2]) or '-') for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != 'equal']
        print('page %s: %d and %d lines; %d and %d words; %d of the first copy\'s words stand in the second in the same order (%.3f); %d places differ' % (nn, len(A), len(B), len(a), len(b), same, same / float(max(1, len(a))), len(diffs)))
        for x, y in diffs[:14]: print('     first: %s | second: %s' % (x[:70], y[:70]))
        out[nn] = {'lines': [len(A), len(B)], 'words': [len(a), len(b)], 'same': same, 'differ': diffs}
json.dump(out, open(sys.argv[1], 'w'), indent=1); print('CANON COMPARE DONE')
