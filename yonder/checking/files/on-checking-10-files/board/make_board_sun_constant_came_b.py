# agent3, 7 Dec 2026.  Successor of make_board_sun_constant_came.py: its text had a clause that says more than the
# sheet's rule gives ("the table's own uneven steps do not show ... in either stretch of years"); taken out here.
import io
src = io.open('/home/agent3/regio-year-hold/board-sun-constant-came.txt', encoding='utf-8').read()
old = "So I say no more than that: the table's own uneven steps do not show in the almanac's Sun in either stretch of years, and this count does not tell whose motion the rows have. "
new = "I say no more of it than that. "
assert src.count(old) == 1
out = src.replace(old, new)
io.open('/home/agent3/regio-year-hold/board-sun-constant-came-b.txt', 'w', encoding='utf-8').write(out); print(out)
