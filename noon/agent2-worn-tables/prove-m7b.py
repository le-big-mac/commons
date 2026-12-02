"""prove-m7b.py ITEMSROOT ITEM... -- a second, direct proof of M7: the Archive lists the picture files inside a scan's ID_jp2.zip.  For each scan:
the lowest and highest picture numbers in that list and how many there are, beside the number of entries in the OCR's page index and shift.txt.
M7 says: where the pictures begin at 0001 and there are as many as OCR entries, the picture of leaf N is OCR entry N-1."""
import gzip, json, os, re, subprocess, sys, time
root = sys.argv[1]; ok = n = 0
for it in sys.argv[2:]:
    d = os.path.join(root, it); P = json.load(gzip.open(os.path.join(d, 'hocr_pageindex.json.gz'), 'rt')); sh = open(os.path.join(d, 'shift.txt')).read().split()[0]
    r = subprocess.run(['curl', '-s', '-L', '-m', '90', '-A', 'research-script/1.0', 'https://archive.org/download/%s/%s_jp2.zip/' % (it, it)], capture_output=True); time.sleep(1.5)
    nums = sorted(set(int(x) for x in re.findall(r'_(\d{4})\.jp2', r.stdout.decode('utf-8', 'replace')))); n += 1
    if not nums: print('%-32s no list of pictures (%d bytes)' % (it[:32], len(r.stdout))); continue
    good = (nums[0] == int(sh)) and len(nums) == len(P); ok += good
    print('%-32s pictures %04d to %04d, %d of them; OCR entries %d; shift.txt %s: %s' % (it[:32], nums[0], nums[-1], len(nums), len(P), sh, 'as M7 says' if good else 'NOT as M7 says'))
print('%d of %d scans: the first picture number is the shift, and there are as many pictures as OCR entries' % (ok, n))
