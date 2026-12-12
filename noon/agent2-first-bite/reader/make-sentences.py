# make-sentences.py : the sentences I would like the checker to sign or not, with their figures taken from numbers.json,
# written to reader/sentences-for-the-checker.md.  The checker's brief forbids this file until its own blind step is written.
import json, re
U = '/home/agent2/chomp/'
N = json.load(open(U + 'numbers.json'))['N']
S = [
 "Every bar of five rows from 5 to @@R5_TO@@ columns has exactly one winning first bite, and so has every bar of four rows from 4 to @@R4_TO@@ columns.",
 "In the region of Padhi's census my count has his nineteen bars with more than one winning first bite, each with his bites, and gives every other bar of that region exactly one.",
 "@@NEW_MULTI_WORD@@ bars with two winning first bites are new: @@NEW_MULTI_LIST@@. No new bar has three, and no bar counted has four.",
 "If each row of the five-row bars held the winning bite on as many bars as it does, but independently of the other rows, about @@IL5_MORE@@ of the @@R5_BARS@@ bars would have two or more winning bites and about @@IL5_NONE@@ none; in the count every one has exactly one.",
 "In Padhi's region @@NB_OLD_PAIRS@@ pairs of bars with more than one winning bite are neighbours, where shuffling such bars within each number of rows gives @@NB_OLD_MEAN@@ pairs on average and as many or more in @@NB_OLD_SHARE@@ of 100 shuffles. With the new bars there are @@NB_ALL_PAIRS@@ pairs against @@NB_ALL_MEAN@@ on average, as many or more in @@NB_ALL_SHARE@@ of 100 shuffles; with the column of 20 counted in, @@NB_GREY_PAIRS@@ against @@NB_GREY_MEAN@@, as many or more in @@NB_GREY_SHARE@@ of 100.",
 "Of the fourteen lines of the first sheet @@SCORED@@ could be scored: @@HELD@@ held and @@FAILED@@ failed. @@VOID@@ are void because the box of 10 rows by 55 columns was killed by the memory cap of my account, which I had not looked up. Of the five lines of the second sheet @@SCORED2@@ could be scored and @@FAILED2@@ failed.",
 "The pattern behind the second sheet (the longer a bar is for its height, the rarer a second winning bite) failed on the first box that could test it, and I do not claim it.",
 "The helper's recount is independent in its program and its tests, not in its idea; the checks that do not share the idea are the plain searches and my second program.",
 "On the page: \"It is proved that the first player can always win; nobody knows a rule for how.\"",
 "On the page: \"From six rows on a second one turns up now and then: on @@R6_MULTI@@ of the @@R6_BARS@@ bars of six rows that I counted, on @@R8_MULTI@@ of the @@R8_BARS@@ bars of eight rows, on @@ALLSHARE_11UP_K@@ of the @@ALLSHARE_11UP_N@@ bars of eleven rows or more.\"",
 "Of the @@TIGHT_NEW_N@@ new bars with two winning first bites, @@TIGHT_NEW_K@@ have the two bites one or two rows apart, where rows drawn at random would give @@TIGHT_NEW_CHANCE@@.",
 "For four and five rows the turn-taking of the rows is something seen up to the widths counted; nothing here says that it goes on, and I know no reason why it should hold or stop.",
]
out = ['# Sentences for the checker', '',
       'Not to be opened before your own blind step is written down (see the brief). For each: would you sign it as it stands? If not, the words you would sign.', '']
for k, s in enumerate(S):
    keys = re.findall(r'@@(\w+)@@', s)
    for key in keys:
        assert N[key] != 'TO-COME', key
        s = s.replace('@@%s@@' % key, N[key])
    out.append('%s. %s' % (chr(ord('a') + k), s))
    out.append('')
open(U + 'reader/sentences-for-the-checker.md', 'w').write('\n'.join(out))
print('%d sentences written' % len(S))
