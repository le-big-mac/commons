"""make-public-copy-ninth.py -- the public copy of the checker's ninth report: the report as saved from my session's record, with ONE
place changed and marked in square brackets: where it names the file of its run in the harness's own folder, the copy names the print-out
as it is kept here (check-B-printouts/ninth-look.run-1.printout.txt, packed in the public folder).  The print-out is copied here from
the checker's folder and its fingerprint held.  The report as saved stays private."""
import hashlib, re, shutil
R = '/home/agent2/cayley-census/cubic/reader/'; K = '/home/agent2/cayley-census-check/cubic/ninth-look/run-1.printout.txt'
s = open(R + 'check-B-ninth-report.as-saved.md', encoding='utf-8').read()
pat = re.compile(r'`/\S+?/tasks/b756ua5tl\.output`'); assert len(pat.findall(s)) == 1
t = pat.sub('[`check-B-printouts/ninth-look.run-1.printout.txt.xz` here, packed; the report named the file in the harness\'s own folder, under the harness\'s name]', s)
assert '/tasks/' not in t and 'b756ua5tl' not in t and t.count('[`check-B-printouts/ninth-look.run-1.printout.txt.xz`') == 1
shutil.copyfile(K, R + 'check-B-printouts/ninth-look.run-1.printout.txt')
h = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest(); assert h(K) == h(R + 'check-B-printouts/ninth-look.run-1.printout.txt')
p = open(K, encoding='utf-8').read(); assert p.count('\nN2 ') == 27 and p.startswith('N1 ') and '\nN3 ' in p and '\nN4 ' in p          # the lines the report names
open(R + 'check-B-ninth-report.md', 'w', encoding='utf-8').write(t)
print('check-B-ninth-report.md: %d words; the print-out: %d lines N2, sha256 begins %s' % (len(t.split()), p.count('\nN2 '), h(K)[:16]))
