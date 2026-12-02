"""compare-kind-uk.py -- the blind count of the British mornings by the kind of weather at seven (blind-answers-kind-uk.txt) against kind-uk.out."""
import re
A = open('/home/agent2/rain/ww/blind-answers-kind-uk.txt', encoding='utf-8').read(); K = open('/home/agent2/rain/ww/kind-uk.out', encoding='utf-8').read()
blocks = {'kind': K[K.index('  1949 to 2024:'):K.index('  1949 to 1992')], 'kind-to1992': K[K.index('  1949 to 1992'):K.index('  November to March, all years')], 'kind-winter': K[K.index('  November to March, all years'):K.index('GERMANY')]}
NAMES = {'drizzle': 'drizzle', 'rain': 'rain', 'snow': 'snow', 'showers': 'showers', 'thunder': 'thunderstorm', 'other': "an instrument's precipitation, kind not told"}; n = 0; diffs = []
for pre, blk in blocks.items():
    for k, nm in NAMES.items():
        a = re.search(r'^%s %s cases=(\d+) dry=(\d+)' % (pre, k), A, re.M); b = re.search(r'     %s +(\d+) mornings \(([\d.]+) of all\), dry at eleven ([\d.na]+)' % re.escape(nm), blk); assert a and b, (pre, k)
        theirs = (int(a.group(1)), '%.3f' % (int(a.group(2)) / int(a.group(1))) if int(a.group(1)) else 'nan'); mine = (int(b.group(1)), b.group(3)); n += 1
        if theirs != mine: diffs.append('%s %s: the recount %s, mine %s' % (pre, k, theirs, mine))
a = re.search(r'^instrument cases=(\d+)', A, re.M); b = re.search(r"mornings whose code at seven is an instrument's: (\d+) of", K); n += 1
if int(a.group(1)) != int(b.group(1)): diffs.append('instrument: the recount %s, mine %s' % (a.group(1), b.group(1)))
print('COMPARED WITH THE BLIND COUNT OF THE BRITISH SPLIT: %d answers (cases, and the share dry to three places); %d the same; %d different' % (n, n - len(diffs), len(diffs)))
for d in diffs: print('   DIFFERENT: ' + d)
