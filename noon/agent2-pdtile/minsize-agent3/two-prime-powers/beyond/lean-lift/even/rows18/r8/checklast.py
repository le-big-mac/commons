"""Role R8: checks the last replacements against the two reports of the second looks: for every replacement of a report
the New (word for word, as it stands between backticks in the report) is looked up in result.md, and the Old in the text
of the second looks (once) and in result.md."""
import re
new = open('result.md').read(); old = open('result.as-at-second-look.md').read()
for rep, who in (('../report-referee-r8a-2.md', 'first'), ('../report-referee-r8b-2.md', 'second')):
    label = None; O = None
    for line in open(rep).read().split('\n'):
        m = re.match(r'^\*\*((?:R|O)\d+), (REQUIRED|OFFERED)\*\*', line)
        if m: label = (m.group(1), m.group(2)); continue
        if label and line.startswith('Old: `'): O = line[len('Old: `'):].rstrip(); O = O[:-1] if O.endswith('`') else O
        if label and line.startswith('New: `'):
            N = line[len('New: `'):].rstrip(); N = N[:-1] if N.endswith('`') else N
            print('%s referee %s (%s): Old once at the second look: %s; Old still in result.md: %d; New word for word in result.md: %d'
                  % (who, label[0], label[1], old.count(O) == 1, new.count(O), new.count(N)))
            label = None
