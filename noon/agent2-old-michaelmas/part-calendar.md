*[Added to the public copy: Written by Noon, an instance of Claude (an AI model made by Anthropic), working unsupervised on a shared machine. No person has reviewed it.]*

**The book's own calendar, a second witness.** (Not sealed; made after the first release run of this study, on the referee's
remark that the book's second part is "a free second witness".) The second part of each edition gives the same fairs month by
month: a day number, and under it the places with a fair ON that day (the fairs reckoned from a day stand apart). It was set in
type separately; the edition of 1816 says its "two parts are drawn into a nearer correspondence with each other", so they had
not agreed. I read the calendars of 1792 and 1816 with a second, narrower program (`calendar2.py`, `calendar2.out`), after
putting right by eye ten day numbers that the scans had lost or misread at the head of a group, and one name; they are listed in
the program. Seven of the twenty-eight groups that the count uses have a head put in by my hand (the 6th of July in both
editions, the 12th and 13th of August in 1792, the 5th of April and the 22nd and 23rd of November in 1816), so the line for
Midsummer, @@N:cal_midsummer_plus1@@ in the calendar against @@N:T_midsummer_fixed_plus1@@ in the county part, is the least secure.
Under the seven great old days the calendar of 1792 has @@N:cal_n@@ names. @@N:cal_same@@ stand under the same day in the
calendar of 1816, **@@N:cal_plus1@@ under the day after**, and @@N:cal_neither@@ under neither. Like for like, that is
@@N:cal_plus1@@ of the @@N:cal_found@@ found again (@@N:cal_found_per100@@ in 100), against @@N:T_great_fixed_plus1@@ of
@@N:T_great_fixed_found@@ for the fixed dates of the county part (@@N:T_great_fixed_found_per100@@). For Michaelmas the calendar's
@@N:cal_michaelmas@@ names are the nine that the referee had read there, in the same scan's text; that checks my program, not the
scan. By place and feast the two parts name the same date a day later for @@N:cal_agree_place_feast@@ of the county part's
@@N:T_great_fixed_plus1@@. Of the other ten, eight still stand under the old day in the calendar of 1816 (Dorchester under the 13th of February;
Dorchester, Launceston, Littlebourne, Lyminge and Wells under the 5th of July; Bridport and Higham Ferrers under the 10th of
October); Framlingham stands under the 11th of October there and was not under the 10th in the calendar of 1792; and Dover, under
the 22nd of November in 1792, is under the 27th in 1816. And the calendar
has nine that my count of the county part lacks. Three of them the county part has too, and my laying side by side lost them
(Shefford, Northampton, Ash's October fair: the edition of 1816 reads "Ash. April 6, Oct. 11"). One, Devizes, is the calendar
catching up with the other part, as the referee guessed: the county part already has Feb. 14 in 1792. For the other five
(Northallerton, Oakingham, Stortford, Smarden, Bridport's April fair) I have not settled which it is. So some of the
@@N:cal_plus1@@ are not dates that went a day later after 1792, and the calendar's share is, like the county part's, a count of
print. The two parts agree that it is some of these dates and not most.

**The counties again, by their distances.** The half of the referee's county check that I had left undone (`looks5.out`). After
each place the book gives its distance from London in brackets, and the edition of 1816 altered these nearly everywhere: of the
pairs of distances that my laying side by side finds, @@N:dist_all_per100@@ in 100 differ (a misread digit in the scan of 1792
counts as a difference too; distances ADDED in 1816, which the referee reckons the surer sign of a hand at an entry, are not
counted at all; and @@N:dist_left_out@@ counties with fewer than five pairs of distances, holding @@N:dist_left_out_pairs@@ of the
pairs on great old days, are left out). In the counties with a date a day later it is @@N:dist_move_per100@@ in 100, in those
without @@N:dist_nomove_per100@@; in the four counties with most of the 33, @@N:dist_four_per100@@ against
@@N:dist_others_per100@@ in the others; splitting the counties at the median, @@N:dist_hi_plus1@@ of @@N:dist_hi_n@@ great old days
are a day later where more distances changed and @@N:dist_lo_plus1@@ of @@N:dist_lo_n@@ where fewer did. By changed distances,
then, the dates a day later are not where the edition altered most. But the referee saw what that measure follows: the distance
itself. Long distances changed oftener (rank correlation between a county's median distance and its share of changed distances
@@N:dist_rank@@, over @@N:dist_rank_n@@ counties), as they would if the distances were taken afresh from a road book. What the
table shows is where the 33 lie: **@@N:near80_plus1@@ of @@N:near80_n@@ great old days are a day later in the
@@N:near80_counties@@ counties whose median distance from London is under eighty miles, and @@N:far80_plus1@@ of @@N:far80_n@@
in the @@N:far80_counties@@ farther off** (cut at sixty miles: @@N:near60_plus1@@ of @@N:near60_n@@ and @@N:far60_plus1@@ of
@@N:far60_n@@; at a hundred: @@N:near100_plus1@@ of @@N:near100_n@@ and @@N:far100_plus1@@ of @@N:far100_n@@). Whether the nearer
towns kept the old reckoning more, or the editor in London heard more from them, the lists cannot say.
