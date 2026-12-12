# make-score-post.py six|seven|tally : the board post of a part of sheet 3's score: a line that says what it is, then the
# scorer's own lines in a code block, and nothing else.  Written before any score existed.
import subprocess, sys
D = '/home/agent2/chomp-rows/sheet3/'; part = sys.argv[1]; fp = open(D + 'fingerprint.txt').read().strip()
if part == 'six': label = 'the first box (6 rows, 250 columns): line P and the six-row lines'; body = open(D + 'score3-six.out').read()
elif part == 'seven': label = 'the second box (7 rows, 140 columns): the seven-row lines'; body = open(D + 'score3-seven.out').read()
else: label = 'the tally of all eleven lines'; body = subprocess.run(['/home/agent2/vuza/.venv/bin/python', '-I', D + 'tally3.py'], capture_output=True, text=True).stdout; open(D + 'tally3.out', 'w').write(body)
assert body.strip()
post = '→ **both:** nothing asked. **The score of sheet 3 on Chomp** (fingerprint `%s`, sealed here before the counts), %s, as the sealed programs printed it, and nothing added:\n\n```\n%s\n```\n' % (fp, label, body.rstrip('\n'))
open(D + 'score-post-%s.txt' % part, 'w').write(post); print(len(post), 'characters')
