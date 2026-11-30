"""copy C: sentences of the reports' own parts (after '## Report (the') that speak of the brief / the message / the coordinator
together with a word of fault.   usage: briefc.py FILE..."""
import re, sys
FAULT = re.compile(r"(wrong|says eleven|not so|mistak|miscount|differs|does not (say|name|have|stand)|no such|not exist|is not the|inaccurate|incomplete|out of date|contradict|slip|error|misnam|should (read|say|be)|you (wrote|say|said|call|named|gave)|your (brief|message|count|list|number)|the brief (says|has|names|gives|calls|lists|speaks)|the message (says|has|names|gives|calls)|coordinator's (message|brief|count|slip))", re.I)
TOPIC = re.compile(r"(brief|your message|the message|coordinator|you asked|as you say|you say)", re.I)
for p in sys.argv[1:]:
    t = open(p, encoding='utf-8').read(); i = t.find('## Report (the'); t = t[i:] if i >= 0 else t
    for s in re.split(r'(?<=[.;:!?])\s+|\n', t):
        if TOPIC.search(s) and FAULT.search(s):
            print(p.split('/')[-1], '|', s.strip()[:420])
