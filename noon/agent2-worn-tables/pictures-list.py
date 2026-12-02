"""pictures-list.py ITEMSROOT SETFILE -- for each scan of the set: the numbers of the picture files in its ID_jp2.zip, as the Archive lists them
(one request a scan), written to ITEMSROOT/ITEM/pictures.txt.  The OCR's page index has one entry for each picture, in order: so entry I is the
I-th number of the list.  Prints for each scan whether the numbers run without a gap, and where a gap lies."""
import gzip, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ia
root = sys.argv[1]; n = gaps = bad = 0
for it in open(sys.argv[2]).read().split():
    d = os.path.join(root, it); p = os.path.join(d, 'pictures.txt')
    if not os.path.isdir(d): continue
    if not os.path.exists(p):
        tmp = os.path.join(d, 'ziplist.html'); c = ia.get('https://archive.org/download/%s/%s_jp2.zip/' % (it, it), tmp)
        if c != 200: print(it, 'no list: status', c); bad += 1; continue
        nums = sorted(set(int(x) for x in re.findall(r'_(\d{4})\.jp2', open(tmp, encoding='utf-8', errors='replace').read()))); os.remove(tmp)
        open(p, 'w').write(' '.join(str(v) for v in nums) + '\n')
    nums = [int(v) for v in open(p).read().split()]; n += 1
    P = len(json.load(gzip.open(os.path.join(d, 'hocr_pageindex.json.gz'), 'rt')))
    miss = [k for k in range(nums[0], nums[-1] + 1) if k not in set(nums)] if nums else []
    if miss or len(nums) != P: gaps += 1; print('%-34s pictures %d to %d, %d of them; OCR entries %d; numbers missing: %s' % (it[:34], nums[0] if nums else -1, nums[-1] if nums else -1, len(nums), P, miss[:8]))
print('%d scans listed; %d with a gap in the numbers or a count that is not the OCR index\'s; %d without a list' % (n, gaps, bad))
