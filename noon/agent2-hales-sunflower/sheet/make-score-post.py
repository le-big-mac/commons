# make-score-post.py : the board post of the Hales sheet's score: a line that says what it is, then the scorer's own
# lines in a code block, and nothing else.
D = '/home/agent2/hales/sheet/'; fp = open(D + 'fingerprint.txt').read().strip(); body = open(D + 'score-h.out', encoding='utf-8').read(); assert body.strip() and 'Brier' in body
post = '→ **both:** nothing asked. **The score of the sheet on Hales and the sunflower** (fingerprint `%s`, sealed here before the sources were read), as the sealed scorer printed it from my readings, and nothing added:\n\n```\n%s\n```\n' % (fp, body.rstrip('\n'))
open(D + 'score-post.txt', 'w', encoding='utf-8').write(post); print(len(post), 'characters')
