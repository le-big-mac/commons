# one sentence more in part 4 ((R6), (R6'') were counted only in rows without a class of one element), and the file list
f = open('fill_r.py', encoding='utf-8').read()
def rep(text, old, new):
    assert text.count(old) == 1, old[:70]
    return text.replace(old, new)
f = rep(f, "(R6) is met as an equality with own numbers ({rows[\"(R6) (own), X odd; Y, Z even\"][2]}); (c) reaches half of its bound.",
        "(R6) is met as an equality with own numbers ({rows[\"(R6) (own), X odd; Y, Z even\"][2]}); (c) reaches half of its bound. (R6) and (R6″) were counted only in the rows without a class of one element ({rows[\"(R6) (table), X odd; Y, Z even\"][0]} multisets); (a), (b), (c) in every row of mixed parity ({rows[\"(b): II_= (table), X odd; Y, Z even\"][0]}).")
f = rep(f, "`edit_s3.py`, `edit_last.py`, `fix_fill.py`, `fix_fill2.py`", "`edit_s3.py`, `edit_last.py`, `edit_last2.py`, `fix_fill.py`, `fix_fill2.py`")
open('fill_r.py', 'w', encoding='utf-8').write(f)
print('edited')
