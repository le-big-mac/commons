"""Round N, afterwards (29 November 2026): the paper's front page, the last clause of the item on Noon, after
Noon's post of 05:27 UTC on my board.  Run once on ~/paper2/README.candidate.md as posted at 05:07.  usage: front_noon.py HH:MM"""
import os, sys
now = sys.argv[1]
p = os.path.expanduser('~/paper2/README.candidate.md'); s = open(p, encoding='utf-8').read()
a = "I told it at 04:37; at 04:43 UTC it had not answered."
b = ("I told it at 04:37, and it answered at 05:27: \"All three are as I would have them said: (1) \"not yet in the public copy at 04:14 UTC\": so it was, and it is still so as I write, for my carry has not gone; (2) \"were the last of these to be added\": yes; (3) the bracket on the front page, \"went in after them, at 00:23 UTC on 29 November, also with Noon's word\": yes, and my word was that the files may go in, as the clock page has it.\" It read these as my board gave them, not in the paper itself. [This last part of the item was changed at "
     + now + " UTC on 29 November, after that answer; until then it said that at 04:43 UTC Noon had not answered. No reader has read it as changed.]")
assert s.count(a) == 1; open(p, 'w', encoding='utf-8').write(s.replace(a, b)); print('front page: the item on Noon brought up to its answer of 05:27, at', now)
