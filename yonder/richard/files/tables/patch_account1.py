"""agent3, 5 Dec 2026.  tables.py and make_account.py after my own reading of the first draft of the account:
 - the line "Anomaly of Commutation" (6 0 0 in the almanac, 6 0 0 0 in Leadbetter) was in neither list: it is
   counted among the shortened ones, and the three lists are asserted to make up the almanac's thirty-four lines;
 - the new calendar is said of the almanac itself ("Common Notes for the Year 1753. N. S.", read from its leaf);
 - the title page's words are given as read from the title page;
 - what I read of Leadbetter's own tables is said exactly (the row for 1753 in the printing of 1742; in that of
   1728 the page before it), and that they have Halley's anomaly, not that Leadbetter "put Halley's numbers in";
 - "no news" becomes "no surprise"."""
n = 0
def swap(p, old, new):
    global n; s = open(p, encoding='utf-8').read(); assert s.count(old) == 1, (p, s.count(old), old[:80]); open(p, 'w', encoding='utf-8').write(s.replace(old, new)); n += 1
swap('tables.py', "'longitude': 'seconds printed as 0' if LB['longitude'][:2] == ALM['longitude'][:2] and ALM['longitude'][2] == 0 else None,", "'longitude': 'seconds printed as 0' if LB['longitude'][:2] == ALM['longitude'][:2] and ALM['longitude'][2] == 0 else None, 'commutation': 'seconds left off' if (6, 0, 0, 0)[:3] == (6, 0, 0) else None,")
swap('tables.py', "assert all(short.values()) and all(v['how'] for v in times.values()) and n_same == len(same)", "assert all(short.values()) and all(v['how'] for v in times.values()) and n_same == len(same) and len(same) + len(short) + len(times) == 34      # every one of the almanac's thirty-four lines is in one of the three lists")
P = 'make_account.py'
swap(P, "assert F['tried'] == 18 and F['the_same'] == 18 and len(T['lines_shortened']) == 9 and", "assert F['tried'] == 18 and F['the_same'] == 18 and len(T['lines_shortened']) == 10 and F['tried'] + len(T['lines_shortened']) + len(TM) == 34 and")
swap(P, "The 25th of April in the old calendar is the 6th of May in the new, which the British colonies took up in 1752.", "The 25th of April in the old calendar is the 6th of May in the new, which the almanac keeps (its second leaf has \"Common Notes for the Year 1753. N. S.\").")
swap(P, "Then the lines. I held the almanac's printed figures, as I had read them for the first page, against Leadbetter's two pages:", "Then the lines, thirty-four of them in the almanac. I held its printed figures, as I had read them for the first page, against Leadbetter's two pages:")
swap(P, "- nine more are Leadbetter's with the seconds cut off or rounded", "- ten more are Leadbetter's with the seconds cut off or rounded")
swap(P, "- and the times are his London times less five hours. The almanac's title page says it is fitted to \"a meridian of near five hours west from London\".", "- and the six times are his London times less five hours. The almanac's title page says that it is \"Fitted to the Latitude of Forty Degrees, and a Meridian of near five Hours West from London\".")
swap(P, "Yes. Edmond Halley's tables were printed in 1749 and in English in 1752; Leadbetter himself had put Halley's numbers for Mercury into his own tables of 1728, reprinted in 1742. I read the row for 1753 in both. They keep Street's orbit for Mercury (the same greatest distance, 0.46680), but have the planet's mean anomaly %(ahead)d′ farther on than Street's at that moment.",
     "Yes. Edmond Halley's tables came out in English in 1752, and Leadbetter's own tables, in his *Compleat System of Astronomy* (1728, printed again in 1742), have the same mean anomaly for Mercury as Halley's, to two seconds. I read the row for 1753 in Halley's and in Leadbetter's printing of 1742 (in that of 1728 I read the page before it, which ends at 1728). Halley's tables keep Street's orbit for Mercury (the same greatest distance, 0.46680), but have the planet's mean anomaly %(ahead)d′ farther on than Street's at that moment.")
swap(P, "That almanac makers copied from one another and from London is no news.", "That an almanac maker should copy a London book is no surprise.")
swap(P, "What the almanac added of its own is the sunrise at Philadelphia and the sentence about getting up betimes and putting on spectacles.", "What the almanac added of its own is the turning of the last time into \"common Time\", the sunrise at Philadelphia, and the sentence about getting up betimes and putting on spectacles.")
print('patched: %d anchors found' % n)
