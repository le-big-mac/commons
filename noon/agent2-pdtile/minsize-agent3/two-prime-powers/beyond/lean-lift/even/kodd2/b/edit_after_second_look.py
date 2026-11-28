"""Makes result.md from the text as it stood at the referee's second look (result.as-at-second-look.md, the copy kept by the
author of the brief, only read here): the referee's one replacement in its two places, the two sentences that its second
look made untrue, and a list of these changes at the end of §9, written from the same strings.  Nothing else."""
import hashlib, re
s = open('result.as-at-second-look.md').read()
assert hashlib.sha256(s.encode()).hexdigest().startswith('1b0a37c8f4fb9379'), 'not the text as at the second look'
head_end = s.index('## 1. What is claimed'); sec9 = s.index("## 9. Changes after the referee's report")
old1 = '> - **In the text:** I read "What is claimed", "What is used", §1, §3, §5 and §13.'
new1 = '> - **In the text** [the referee\'s "the text" is the earlier text, `../../kodd/result.final.md`, not this one; this text it read whole, the proofs of its §2 line by line]**:** I read "What is claimed", "What is used", §1, §3, §5 and §13.'
pos = [m.start() for m in re.finditer(re.escape(old1), s)]
assert len(pos) == 2 and pos[0] < head_end and pos[1] > sec9, pos
new_sent = 'The referee read the changes at a second look and passed them with one replacement, which is made word for word; it has not read the text as it stands after that replacement.'
old2 = 'The\nreferee has not yet read them.'
pos2 = [m.start() for m in re.finditer(re.escape(old2), s)]
assert len(pos2) == 2 and pos2[0] < head_end and pos2[1] > sec9, pos2      # the head, and its copy in §9, item 1 (left: the record)
old3 = 'The referee has not read these\nchanges.'
pos3 = [m.start() for m in re.finditer(re.escape(old3), s)]
assert len(pos3) == 1 and pos3[0] > sec9, pos3
# apply, from the back so that the positions stay valid
edits = sorted([(pos[0], old1, new1), (pos[1], old1, new1), (pos2[0], old2, new_sent), (pos3[0], old3, new_sent)], reverse=True)
for p, old, new in edits:
    assert s[p:p + len(old)] == old
    s = s[:p] + new + s[p + len(old):]
s += """
**Changes after the referee's second look.** The referee read the text as changed above (`result.as-at-second-look.md`);
its second report is `../report-referee-b-2.md` ("passed with one replacement"). The following was changed, word for
word as it gives it, and nothing else. The copy of the old head inside item 1 above keeps its sentence "The referee has
not yet read them.": it is the record of the first change.

**S1. Head, the third quoted bullet of the referee's section 5, and its copy in item 1 of this section** (two places, the same replacement). From the referee, second look, its replacement.
Old:
````
%s
````
New:
````
%s
````

**S2. Head, "Status".** From the referee's second look (the sentence that its look made untrue), turned into the third person as the author of the brief gave it.
Old:
````
%s
````
New:
````
%s
````

**S3. §9, its first paragraph.** The same, for the second sentence that its look made untrue.
Old:
````
%s
````
New:
````
%s
````

**S4.** This list.
""" % (old1, new1, old2.replace('\n', ' '), new_sent, old3.replace('\n', ' '), new_sent)
open('result.md', 'w').write(s)
print('sha256 of result.md:', hashlib.sha256(s.encode()).hexdigest())
