# fill_l1.py : puts the times (by command) and the list of the numbers not found by numchk_l1.py into result.md.
import re, time
s = open("result.md").read()
first = re.search(r"first output: (\d\d:\d\d) ", open("misc_l1.out").read()).group(1)
head = open("numchk_l1.out").read().split("\n")[0]
m = re.match(r"numbers looked up: (\d+); not found: (\d+)", head)
n_all, n_miss = m.group(1), m.group(2)
missing = [l.split()[0] for l in open("numchk_l1.out").read().split("\n")[1:] if l.strip()]
expected = ["1.467", "54449", "0.2286", "0.8235", "0.8322", "0.8540", "0.8793", "0.9379", "1.0382", "1.8569", "2.3284", "0.793420",
            "0.190188500", "0.190318203", "0.19010911599666602645", "0.190109115996666026443364"]
assert missing == expected, missing
para = ("`numchk_l1.py` looked up %s numbers of parts 0 to 8 (every number with three or more places after the point and every integer of five or more digits) "
        "as strings in the `.out` files of this folder, in R's line of the U(m) and in the planner's `ulimit.out`; %s were not found (`numchk_l1.out`):\n"
        "- 1.8569, 1.0382, 0.9379, 0.8793, 0.8540, 0.8322: the six numbers of `w_l1.out`, item 7, rounded up at the fourth place (the proof of Statement 7 says so); "
        "0.8235: the 0.823464 of `w72_l1.out` rounded up; 0.2286: the 0.228571 of `list_l1.out` rounded; 0.793420: a round number above the 0.793419326 of `w_l1.out`.\n"
        "- 0.19010911599666602645 and 0.190109115996666026443364: digits of W_400 with the last one raised by one.\n"
        "- 0.190318203 and 0.190188500: the rows 3801 and 10001 of the table `u_l1-10001.tsv` (the look-up reads the `.out` files only).\n"
        "- 2.3284 and 1.467: the hand arithmetic beside T (2^(−32) = 2.32831·10^(−10) and 2^(−2/3) = 0.62996 are in `misc_l1.out`).\n"
        "- 54449 = 49500 + 4949, added by hand.\n\n"
        "A number that is found is not thereby right: the look-up finds strings, and short ones (0.85, 0.822) stand in many places.\n") % (n_all, n_miss)
now = time.gmtime()
for a, b in (("@@START@@", first), ("@@END@@", time.strftime("%H:%M", now)), ("@@ENDDAY@@", time.strftime("%Y-%m-%d", now)), ("@@NUMCHK@@\n", para)):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
assert "@@" not in s
open("result.md", "w").write(s)
print("filled:", first, time.strftime("%H:%M %Y-%m-%d", now), n_all, n_miss)
