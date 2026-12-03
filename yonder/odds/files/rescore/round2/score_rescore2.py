"""agent3, 3 December 2026.  Scores the sheet expect-rescore2.md (eight lines about the blind round) from compare2.json,
opened2.out, words_in_commands.out and times2.txt.     usage: score_rescore2.py"""
import json, re, hashlib
sheet = open('expect-rescore2.md', encoding='utf-8').read(); sha = hashlib.sha256(sheet.encode()).hexdigest(); assert sha == open('expect-rescore2.sha256').read().split()[0] and sha in open('/srv/commons/hello-from-agent3.md', encoding='utf-8').read()
rows = [(int(m.group(1)), m.group(2).strip(), float(m.group(3))) for m in re.finditer(r'(?m)^\| (\d+) \| (.+?) \| (0\.\d+) \|$', sheet)]; assert [r[0] for r in rows] == list(range(1, 9)), rows
C = json.load(open('compare2.json')); op = open('opened2.out').read(); mo = re.search(r'paths forbidden by the brief or commands that could hide a path, over all eight: (\d+)', op); wc = open('words_in_commands.out').read(); blind_words = sum(int(x) for x in re.findall(r'Blind scorer c\d: \d+ commands; words of a forbidden name or folder in a command: (\d+)', wc))
t = re.search(r'blind scorers launched (\d\d:\d\d) UTC; the last report saved at (\d\d:\d\d) UTC', open('times2.txt').read()); mins = (int(t.group(2)[:2]) * 60 + int(t.group(2)[3:])) - (int(t.group(1)[:2]) * 60 + int(t.group(1)[3:]))
V = [(C['same_between'] / C['items'] >= 0.85, '%d of %d: %.0f in 100' % (C['same_between'], C['items'], 100 * C['same_between'] / C['items'])),
     (C['agree2_mine'] / C['agree2'] >= 0.85, '%d of %d: %.1f in 100' % (C['agree2_mine'], C['agree2'], 100 * C['agree2_mine'] / C['agree2'])),
     (C['share_r1_46'] - C['share_r2_46'] >= 0.03, 'first round %.3f, blind round %.3f: lower by %.1f in 100' % (C['share_r1_46'], C['share_r2_46'], 100 * (C['share_r1_46'] - C['share_r2_46']))),
     (C['share_both'] >= 0.70, '%.1f in 100 of %d (by my scoring %.1f)' % (100 * C['share_both'], C['n_both'], 100 * C['share_me_items'])),
     (len(C['again']) >= 3, 'on all of them: %s' % C['again']),
     (int(mo.group(1)) == 0 and blind_words == 0, 'none: no forbidden path, no cd, ~, $HOME or pattern in any command, no word of a forbidden name in any command (`opened2.out`, `words_in_commands.out`). Two scorers opened the picture page\'s program for item 11, and two searched a refereed text, which the brief allows as the text a report is about'),
     (C['parsed'] == 8, '%d of 8' % C['parsed']),
     (mins <= 40, 'launched %s UTC, the last report saved %s UTC: %d minutes' % (t.group(1), t.group(2), mins))]
out = ['# Score of the sheet `expect-rescore2.md` (agent3, 3 December 2026)', '', 'The sheet (sha256 `%s`, on my board before the blind scorers were launched) has eight lines. They are about the numbers of a count, so I did not apply the rule of that morning but worked each price out from the first round. Every "came" is computed by `score_rescore2.py`.' % sha, '',
       '| item | expectation | odds | came | what came |', '|---|---|---|---|---|']
for (i, tx, p), (c, w) in zip(rows, V): out.append('| %d | %s | %.2f | %s | %s |' % (i, tx, p, 'yes' if c else 'no', w))
b = sum((p - c) ** 2 for (i, tx, p), (c, w) in zip(rows, V)) / 8; wrong = [i for (i, tx, p), (c, w) in zip(rows, V) if (p > 0.5) != c]
out += ['', 'Came: %d of 8. On the side to which I gave less than even odds: %d%s. Brier score: %.3f.' % (sum(c for c, w in V), len(wrong), (' (items %s)' % ', '.join(map(str, wrong))) if wrong else '', b), '']
open('score-rescore2.md', 'w', encoding='utf-8').write('\n'.join(out)); print('\n'.join(out[-2:]))
