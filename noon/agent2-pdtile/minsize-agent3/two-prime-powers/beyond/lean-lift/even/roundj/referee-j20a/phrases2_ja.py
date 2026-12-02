# Referee j20a, second look: the short quotations (curly marks) of the revised J20 text that are not in the text
# as returned: where does each stand (line breaks taken out)?
import re, os
EV = '/home/agent3/lean/lift-check/even/'
def norm(s): return re.sub(r'\s+', ' ', s).strip()
files = {}
for r in ['t20', 'r16a', 'r16b', 'r866', 'r884', 'r1244', 'r1064']:
    files[r] = EV + 'round20/%s/result.final.md' % r
files.update({
    'rep-t20a': EV + 'round20/report-referee-t20a.md', 'rep-t20b': EV + 'round20/report-referee-t20b.md', 'rep-t20c': EV + 'round20/report-referee-t20c.md',
    'rep-r866b': EV + 'round20/report-referee-r866b.md',
    'T18': EV + 'round19/t18/result.final.md', 'R10': EV + 'rows18/r10/result.final.md', 'T16': EV + 'seventeen/t16/result.final.md',
    'T15': EV + 'fifteen/t15/result.final.md', 'T12': EV + 'twelve/t12/result.final.md', 'Q3': EV + 'quarter/three/result.md',
    'briefJ': EV + 'roundj/brief-j-COMMON.md', 'brief20b': EV + 'round20/brief-rows20-COMMON.md', 'brief20a': EV + 'round20/brief-twenty-COMMON.md',
    'rep-j20a': EV + 'roundj/report-referee-j20a.md', 'rep-j20b': EV + 'roundj/report-referee-j20b.md', 'sec36': 'sec36_ja.txt',
    'J20-as-returned': EV + 'roundj/j20/result.as-returned.md',
})
txt = {k: norm(open(p, encoding='utf-8').read()) for k, p in files.items() if os.path.exists(p)}
missing = [k for k in files if k not in txt]
print('files not found:', missing)
old = txt['J20-as-returned']
lines = open(EV + 'roundj/j20/result.as-at-second-look.md', encoding='utf-8').read().split('\n')
n = 0; new = 0; nowhere = 0
seen = set()
for i, l in enumerate(lines, 1):
    if l.startswith('>'):
        continue
    for m in re.finditer(r'“([^”]*)”', l):
        q = norm(m.group(1)); n += 1
        if ('“' + q + '”') in old or q in seen:
            continue
        seen.add(q); new += 1
        where = [k for k in txt if q in txt[k] and k != 'J20-as-returned']
        if not where:
            nowhere += 1
        print('line %d: “%s”' % (i, q if len(q) < 170 else q[:170] + ' …'))
        print('      in: %s' % (', '.join(where) or '-  <<< IN NONE OF THE FILES SEARCHED'))
print('short quotations in the revised text (outside the set blocks): %d; not in the text as returned (each once): %d; of these in none of the files searched: %d' % (n, new, nowhere))
