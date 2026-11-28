# edit_after_second_look.py: makes result.md from the text as it stood at the referee's second look
# (result.as-at-second-look.md, the coordinator's copy, which is only read): the six replacements of the second report's
# section 6, word for word (the strings are taken from the report itself), the sentence on what the referee has read,
# and a sub-list at the end of the last section, written from the same strings.  Nothing else is touched; in particular
# the line of times in §8 stays as it stands.  The time in the sub-list is taken once and kept in second_look_time.txt,
# so that running this program again gives the same text.
import hashlib, os, re, subprocess
src = open('result.as-at-second-look.md').read()
assert hashlib.sha256(src.encode()).hexdigest() == 'f6b4547bc6604eb0d4b44e1a4419b311e5cef767f646f45a6f95fddc89167806'
rep = open('../report-referee-t-2.md').read()
sec6 = rep[rep.index('## 6. Sentences to replace'):rep.index('## What I did not do at this look')]
pairs = []   # the quoted strings of the lines "- Old…:" and "- New:" in order
for line in sec6.split('\n'):
    m = re.match(r'\s*- (Old|New)[^:]*: "(.*)"\s*$', line)
    if m: pairs.append((m.group(1), m.group(2)))
assert [k for k, _ in pairs] == ['Old', 'New'] * 8, pairs
S = [(pairs[2 * i][1], pairs[2 * i + 1][1]) for i in range(8)]
verdict = re.search(r'\*\*Verdict: (.*?)\*\*', rep).group(1)

i10 = src.index("\n## 10. Changes after the referee's report\n")
body, last = src[:i10], src[i10:]
k = last.index("\n**Renumbering (required change 6).**")
intro, records = last[:k], last[k:]          # the first paragraph of §10, and the record of the first changes

READ = "The referee has read the changes in a second look (28 November 2026): all six made, nothing else changed; its verdict: pass, with six sentences to replace, which are made; it has not read them as made."
items = [  # (number, place, where, old, new)
 ('1', "§3, description of `t_par.py`", 'body') + S[0],
 ('2, first place', "§6, item 2", 'body') + S[1],
 ('2, second place', "§6, item 2", 'body') + S[2],
 ('3, first place', "head, \"Status\"", 'body') + S[3],
 ('3, second place', "the first paragraph of §10", 'intro') + S[4],
 ('4', "§5, bullet \"The texts'\", last sentence", 'body') + S[5],
 ('5', "§3, \"What the referee's tests add\", the \"In short\" sentence", 'body') + S[6],
 ('6', "item (2), the parenthesis", 'body') + S[7],
 ('the sentence on what the referee has read, first place', "head, \"Status\"", 'body', "The referee has not yet read the changes.", READ),
 ('the sentence on what the referee has read, second place', "the first paragraph of §10", 'intro', "The referee has not read these changes.", READ),
]
for num, place, where, old, new in items:
    if where == 'body':
        assert body.count(old) == 1, ('NOT FOUND EXACTLY ONCE', num, body.count(old))
        body = body.replace(old, new)
    else:
        assert intro.count(old) == 1, ('NOT FOUND EXACTLY ONCE', num, intro.count(old))
        intro = intro.replace(old, new)

# the figure of replacement 2, looked up before it is written
assert '257/4096' in S[2][1]
mine = [l for l in open('t_dp.out').read().split('\n') if 'largest P(all u ≠ 0, sum of u ≢ n) / prod f among "other": 257/4096' in l]
first = open('../report-referee-t.md').read()
theirs = [l for l in first.split('\n') if l.startswith('| Z_') and l.rstrip().endswith('| 257/4096 |')]
assert len(mine) == 1 and len(theirs) == 4
# the counts of replacement 5, looked up in the first report
for a in ('- 8260 random decorations', '- 7657 of them have the single structure at some prime', '- Proposition 7: 2450 decorations with nothing shared', '- Proposition 9: 2608 decorations with exactly one sharing pair'):
    assert a in first, a

if not os.path.exists('second_look_time.txt'):
    open('second_look_time.txt', 'w').write(subprocess.run(['date', '-u', '+%H:%M'], capture_output=True, text=True).stdout.strip())
done = open('second_look_time.txt').read().strip()

def fence(x): return "````\n" + x + "\n````"
L = ["\n**After the referee's second look (28 November 2026).** The referee read the text as changed above (kept, untouched, as `result.as-at-second-look.md`, the coordinator's copy); its second report is `../report-referee-t-2.md`, with the verdict, in its words: \"" + verdict + "\" The six replacements of its section 6 are made, word for word as it gives them (the strings are taken from the report by `edit_after_second_look.py`; number 2 is two places, number 3 is two places), and the sentence on what the referee has read is replaced at the head and in the first paragraph of this section, in the coordinator's words. Nothing else was changed. The old and new wordings recorded above in this section keep the words that they had: they are the record of the first changes. The figure 257/4096 in the second place of number 2 was looked up before it was written: it is the largest share of the \"wrong\" parity in my `t_dp.out` (the tree formula) and the largest share in case (iii) in four rows of the table of the referee's first report (by counts). **The referee has not read these replacements as made.** The second report was opened at 19:10 and the replacements were made by " + done + " UTC (by `date`).\n"]
for num, place, where, old, new in items:
    L.append("**Second look, %s. %s.**\nOld:\n%s\nNew:\n%s\n" % (num, place[0].upper() + place[1:], fence(old), fence(new)))
out = body + intro + records.rstrip('\n') + '\n' + '\n'.join(L)
open('result.md', 'w').write(out)
print(len(out), done, hashlib.sha256(out.encode()).hexdigest())
