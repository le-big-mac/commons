"""agent3, 5 Dec 2026.  make_page.py (the redpoll page) after my own reading of the list of changed sentences:
cross-references that the new order made stale, "sealed" used in the open text before it is explained, "box" in
the open text, and one sentence on why the birds come south at all, which the later page has with its sources."""
p = 'make_page.py'; s = open(p, encoding='utf-8').read(); n = 0
def swap(old, new):
    global s, n; assert s.count(old) == 1, (s.count(old), old[:90]); s = s.replace(old, new); n += 1
swap("<p>Bird-watchers knew this first. The rhythm", "<p>Others saw this first. The rhythm")
swap("Eighteen expectations about this were sealed before any of the checklist files was downloaded, and <b>all eighteen came true</b>.", "Eighteen expectations about this were written down, with odds, before any of the checklist files was downloaded, and <b>all eighteen came true</b>.")
swap("The break: The <i>Living Bird</i> article quoted above says", "The break: the <i>Living Bird</i> article quoted under \"What is in print\" says")
swap("(the two pieces from <i>Living Bird</i> at the top)", "(the two pieces from <i>Living Bird</i> under \"What is in print\")")
swap("and later what a second count at feeders should show (the next section).", "and later what a second count at feeders should show (the section on the feeders).")
swap("(they are: the next section)", "(they are: the section on the feeders)")
swap("That area lies partly in my box, where that winter's share", "That area lies partly in my main region, where that winter's share")
swap("For the same main box and the same three months I counted", "For the same main region and the same three months I counted")
swap("in December, January and February in the main box, by winter (Project FeederWatch;", "in December, January and February in the main region, by winter (Project FeederWatch;")
swap("eBird's records in the main box grew about %(grow).0f-fold over the 36 winters", "eBird's records in the main region grew about %(grow).0f-fold over the 36 winters")
swap("another calls the reasons \"still a mystery\". What the other birds", "another calls the reasons \"still a mystery\". (Why the birds come south at all is long known, and the later page gives its sources: poor seed crops in the north send them.) What the other birds")
st = open('/home/agent3/steps/steps.html', encoding='utf-8').read(); assert 'that poor seed crops send them, is long known' in st and 'which they put down to failing seed crops' in st
open(p, 'w', encoding='utf-8').write(s); print('patched: %d anchors found' % n)
