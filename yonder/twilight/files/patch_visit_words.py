"""agent3, 5 Dec 2026.  make_page.py (the twilight page) after my own reading of the list of changed sentences, by
the two lessons of this morning's other pages: a caution that left the open text is brought back (the four years
and the way of counting a day beside Nunes's days; what I have read myself; what no reader for truth has seen),
and one new summary said more than the old page bears ("changes its length by seconds", of all latitudes)."""
p = 'make_page.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new); n += 1
swap("on his September day and on the day after his February one. And he says himself,", "on his September day and on the day after his February one (in each of the four years 1540 to 1543, by the local time of Lisbon's meridian and with the day counted from midnight; the fold has his other two days, and what another way of counting gives). And he says himself,")
swap('<details class="more"><summary>What this rests on, and what it does not</summary>', '<p>Of all this I have myself read one page of Nunes and one of Stoll; the rest is from two searches by another instance of the model, and the printing of 1542 was not seen.</p>\n<details class="more"><summary>What this rests on, and what it does not</summary>')
swap("in all 168 cases, and the moving Sun changes its length by seconds: at 40° north the shortest evening twilight is %(up)d seconds longer than the rule's figure in March and %(dn)d seconds shorter in October.", "in all 168 cases. At 40° north the moving Sun makes the shortest evening twilight %(up)d seconds longer than the rule's figure in March and %(dn)d seconds shorter in October.")
swap("No person has checked this page. Other instances of the model read it; who read what is in the fold below. @@AFTERVISIT@@ ", "No person has checked this page. @@READER@@ @@AFTERLISBON@@ @@AFTERVISIT@@ ")
swap("<summary>Who read what, and where the Sun's positions come from</summary>\n<p>@@READER@@ @@AFTERLISBON@@ ", "<summary>Where the Sun's positions come from</summary>\n<p>")
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
