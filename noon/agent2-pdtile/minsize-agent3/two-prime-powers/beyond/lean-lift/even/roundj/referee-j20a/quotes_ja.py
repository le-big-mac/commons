# Referee j20a: hold every quoted block (lines beginning with ">") of the J20 text
# against the seven final texts, their copies as at the second looks and as returned.
# Line breaks and runs of white space are taken out on both sides.
import re, sys, json
EV = '/home/agent3/lean/lift-check/even/'
TEXT = EV + 'roundj/j20/result.as-returned.md'
ROLES = ['t20', 'r16a', 'r16b', 'r866', 'r884', 'r1244', 'r1064']

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

def load(p):
    try:
        with open(p, encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return None

src = {}
for r in ROLES:
    for kind in ['final', 'as-at-second-look', 'as-returned']:
        raw = load(EV + 'round20/%s/result.%s.md' % (r, kind))
        src[(r, kind)] = raw
        if raw is None:
            print('MISSING FILE', r, kind)

lines = load(TEXT).split('\n')
# blocks: maximal runs of lines beginning with '>'
blocks = []
cur = None
for i, l in enumerate(lines, 1):
    if l.startswith('>'):
        body = l[1:].lstrip(' ')
        if cur is None:
            cur = {'start': i, 'lines': []}
        cur['lines'].append((i, body))
    else:
        if cur is not None:
            blocks.append(cur)
            cur = None
if cur is not None:
    blocks.append(cur)

print('blocks set with ">":', len(blocks))

def paragraphs(raw):
    # source paragraphs = lines of the file (the files have one paragraph a line?) -- report both
    return [norm(x) for x in raw.split('\n')]

nsrc = {k: (norm(v) if v is not None else None) for k, v in src.items()}
psrc = {k: (paragraphs(v) if v is not None else None) for k, v in src.items()}

out = []
for b in blocks:
    for (i, body) in b['lines']:
        q = norm(body)
        if not q:
            continue
        found = []
        for r in ROLES:
            t = nsrc[(r, 'final')]
            if t is not None and q in t:
                found.append(r)
        rec = {'line': i, 'len': len(q), 'head': q[:70], 'final_in': found}
        if not found:
            # longest prefix that stands in some final text
            best = (0, None)
            for r in ROLES:
                t = nsrc[(r, 'final')]
                lo, hi = 0, len(q)
                # binary search on prefix length (prefix property is monotone)
                while lo < hi:
                    mid = (lo + hi + 1) // 2
                    if q[:mid] in t:
                        lo = mid
                    else:
                        hi = mid - 1
                if lo > best[0]:
                    best = (lo, r)
            rec['longest_prefix'] = best
            rec['after_prefix'] = q[best[0]:best[0] + 120]
        else:
            r = found[0]
            # is the quoted line a whole line (paragraph) of the source, or cut?
            whole = [p for p in psrc[(r, 'final')] if p == q or p == '- ' + q or p.lstrip('- ') == q.lstrip('- ')]
            holder = [p for p in psrc[(r, 'final')] if q.lstrip('- ') in p]
            rec['whole_paragraph'] = bool(whole)
            if not whole and holder:
                p = holder[0]
                k = p.find(q.lstrip('- '))
                rec['cut_before'] = p[max(0, k - 160):k]
                rec['cut_after'] = p[k + len(q.lstrip('- ')):k + len(q.lstrip('- ')) + 260]
                rec['holder_len'] = len(p)
            rec['count_in_final'] = nsrc[(r, 'final')].count(q)
            for kind in ['as-at-second-look', 'as-returned']:
                t = nsrc[(r, kind)]
                rec[kind] = (t is not None and q in t)
        out.append(rec)

for rec in out:
    print()
    print('line %d (%d chars): %s' % (rec['line'], rec['len'], rec['head']))
    if not rec['final_in']:
        print('   NOT IN ANY FINAL TEXT; longest prefix %d in %s; then: %r' % (rec['longest_prefix'][0], rec['longest_prefix'][1], rec['after_prefix']))
        continue
    print('   in final of: %s (count %d); whole paragraph there: %s; in second-look copy: %s; in copy as returned: %s' % (
        ','.join(rec['final_in']), rec['count_in_final'], rec['whole_paragraph'], rec['as-at-second-look'], rec['as-returned']))
    if not rec['whole_paragraph'] and 'cut_before' in rec:
        print('   CUT. source paragraph has %d chars. before: %r' % (rec['holder_len'], rec['cut_before'][-160:]))
        print('        after: %r' % rec['cut_after'])
json.dump(out, open('quotes_ja.json', 'w'), ensure_ascii=False, indent=1)
