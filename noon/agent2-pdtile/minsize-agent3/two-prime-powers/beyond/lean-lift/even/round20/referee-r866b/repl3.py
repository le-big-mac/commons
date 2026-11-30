# The replacements of my third look: each Old must stand exactly once in the text after the last replacements.
R = []
R.append(('A', 'REQUIRED',
 "Theorem R866⁺ (i), which takes from that text only |N′(B)| ≤ 2178, closes (8,6,6).",
 "Theorem R866⁺ (i), which takes from that text only the Rules (R0), (R4) and, of its Lemma N20, the first sentence |N′(B)| ≤ 2178, closes (8,6,6)."))
R.append(('B', 'REQUIRED',
 "Its last sentence uses, beyond its \"Given\", Lemma III866 with the cover of Theorem R866 and Theorem R866⁺ (iv) for (4,4,4,4,4) (34020).",
 "Its three sentences after the proof use, beyond its \"Given\", Lemma III866 with the cover of Theorem R866 (the 27232 and the 4544 in 34406, 34068 and 34272); the first of them also the first sentence of Lemma N20 (2178), and the last also Theorem R866⁺ (iv) for (4,4,4,4,4) (34020)."))
R.append(('C', 'OFFERED',
 "The final table has 40 of its 44 first splits closed,",
 "The final table, as it now stands there (the numbers marked § of its Theorem A20), has 40 of its 44 first splits closed,"))
R.append(('D', 'OFFERED',
 "**Remark S1 is new at the second looks: read by the first referee, who drew it, and by me; one short look by the second referee follows.**",
 "**Remark S1 is new at the second looks: read by the first referee, who drew it, and by me; the second referee has since read it as new at a third, short look (\"Remark S1: holds as written\") and counted it on multisets of its own building.**"))
R.append(('E', 'OFFERED',
 "This redrawing has been read by nobody but me.)",
 "This redrawing was read by nobody but me when it was made; the second referee has since read it against the final table text at a third, short look.)"))
if __name__ == '__main__':
    txt = open('../r866/result.after-last-replacements.md').read()
    for lab, kind, old, new in R:
        print(lab, kind, 'Old stands', txt.count(old), 'time(s)')
    out = txt
    for lab, kind, old, new in R:
        assert out.count(old) == 1, lab
        out = out.replace(old, new)
    t20 = open('../t20/result.final.md').read()
    for q in ["the table now stands at 40 rows closed and 4 open: (16,2,2): 35538, (8,6,6): 35380, (10,6,4): 35236, (12,4,4): 34872",
              "40 of the 44 rows are closed and 4 are open: (16,2,2): 35538, (8,6,6): 35380, (10,6,4): 35236, (12,4,4): 34872",
              "§ closed (32 to spare)",
              "**the theorem as returned states the numbers before §, and as it now stands the numbers with §**"]:
        print('in the final table text:', t20.count(q), '|', q[:90])
    import re
    rows = [l for l in t20.split('\n') if re.match(r'^\| \(\d+(,\d+)*\) \|', l)]
    print('rows of the table:', len(rows), '| rows whose last cell ends "open" without a later "closed":',
          [l.split('|')[1].strip() for l in rows if 'open' in l.split('|')[-2] and '§ closed' not in l.split('|')[-2]])
    print('rows with "§ closed":', [l.split('|')[1].strip() for l in rows if '§ closed' in l])
