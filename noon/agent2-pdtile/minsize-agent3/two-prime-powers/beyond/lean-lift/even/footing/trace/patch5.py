import io
p = 'result.tpl.md'; t = io.open(p, encoding='utf-8').read()
R = [
 ("It takes Z20's theorems through R20h's own Statements 11 and 6 ({{Q¶R20h¶Z20's Lemma W and Theorem 7 (first sentence)}}),", "It takes Z20's theorems through R20h's own Statements 11 and 6 (so J24's \"Given\" and the referee; of the two I looked up Statement 6: {{Q¶R20h¶Z20's Lemma W and Theorem 7 (first sentence)}}),"),
 ("- **Of Z20's Theorem 6** I read the \"Given\", clause (a) with its table, and the proof of (a); not clauses (b) to (d).", "- **Of Z20's Theorem 6** I read the \"Given\", clause (a) with its table, and of the proof of (a) its beginning, the sentence on T20's column III and the part on the 36 other 3-splits; not clauses (b) to (d)."),
 ("Looked up: the statement of Theorem 6 with its \"Given\" and clause (a), the proof of (a), the one sentence of Theorem 7's proof,", "Looked up: the statement of Theorem 6 with its \"Given\" and clause (a), the part of the proof of (a) that I had quoted (it stands under \"Proof of Theorem 6\"), the one sentence of Theorem 7's proof,"),
]
for a, b in R:
    assert t.count(a) == 1, (t.count(a), a[:60]); t = t.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(t)
