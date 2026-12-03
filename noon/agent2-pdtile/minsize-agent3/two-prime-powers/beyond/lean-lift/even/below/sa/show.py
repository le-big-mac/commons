import json, sys
rows = json.load(open(sys.argv[1]))
print('  m        NP*  /2^m      /C      ofJ   of.0034766 of.035C | g5(branch,direct,k,case; sC, sJ) | 57C 57J | g25 g7 others s3 tail | search np')
for r in rows:
    print('%3d %12d %.6f %.5f %.4f %.4f %.4f | %.6f %s %.6f k=%s %s sC %.6f sJ %.6f | %s %s | %.6f %.6f %.7f %.7f %.7f | %s %s' % (
        r['m'], r['npstar'], r['share2'], r['shareZ'], r['ofJ'], r['of1'], r['of2'], r['g5'], r['g5branch'], r['g5direct'], r['g5dk'], r['g5case'], r['g5sC'], r['g5sJ'],
        r['t57C'], r['t57J'], r['g25'], r['g7'], r['others'], r['s3'], r['tail'], r.get('over_search'), r.get('over_np')))
