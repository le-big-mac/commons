# The story's small sums, each with a line: sizes in per cent of light (a degree of the Sun's depth taken as 1.3
# magnitudes, as on the first page) and distances in km (111.2 km a degree), from the figures that kern_score.py
# printed (out/score_real_both.out; typed in here and named).
pc = lambda d: 100 * (1 - 10 ** (-0.4 * 1.3 * d)); KM = 111.2
print('SUM (full high cover from arc +1 to +18), degrees -> per cent of the light fainter')
for lv, sun, s3, s10 in ((10, 3.53, 0.2964, 0.3322), (11, 4.32, 0.2958, 0.3270), (13, 5.83, 0.2818, 0.3139), (15, 7.34, 0.3327, 0.4197), (16, 8.19, 0.3775, 0.5190)):
    print(f'   level {lv} (Sun {sun} down): as scored (cut at 0.3) {s3:.4f} = {pc(s3):.1f} per cent; with the cut at 1.0 (not scored) {s10:.4f} = {pc(s10):.1f} per cent')
print(f'   mean over the levels as scored 0.3168 = {pc(0.3168):.1f} per cent')
print('one arc (111 km) under full high cover: slopes of 0.030 to 0.063 a degree = ' + f'{pc(0.030):.1f} to {pc(0.063):.1f} per cent; the step\'s DEPTH 0.055 (level 10) = {pc(0.055):.1f}, 0.031 (level 15) = {pc(0.031):.1f}')
print('NEAR (cloud over the meter and a degree behind), degrees -> per cent brighter: ' + ', '.join(f'{d:.3f} = {100 * (10 ** (0.52 * d) - 1):.1f}' for d in (0.0737, 0.0622, 0.0831, 0.1199, 0.1357)))
print('the far end (OUTER END) in km: ' + ', '.join(f'{e:.2f} deg = {e * KM:.0f} km' for e in (6.15, 7.05, 8.90, 10.05, 10.95)) + f'; less the Sun\'s depth, mean 2.78 deg = {2.78 * KM:.0f} km (2.60 to 2.95 = {2.60 * KM:.0f} to {2.95 * KM:.0f} km)')
print('the terminator in km: ' + ', '.join(f'{d:.2f} deg = {d * KM:.0f} km' for d in (3.53, 4.32, 5.83, 7.34, 8.19)))
print(f'the near end: the first arc toward the Sun stands for 0.5 to 1.5 degrees = {0.5 * KM:.0f} to {1.5 * KM:.0f} km from the meter; arc 0 for the {0.5 * KM:.0f} km either side of it')
print(f'how far from the terminator a cloud top H km above a sunbeam\'s lowest point can reach it: sqrt(2 H / 6371) radians: H = 7.5 km -> {(2 * 7.5 / 6371) ** 0.5 * 57.2958:.2f} deg; 10 km -> {(2 * 10 / 6371) ** 0.5 * 57.2958:.2f}; 12 km -> {(2 * 12 / 6371) ** 0.5 * 57.2958:.2f}')
print('the model\'s sunbeam tally for a cloud top at 11 km (screen_*.out of the first page, "all the light"): the last strip with a share of 1 in 100 or more, and the terminator:')
for sun, last in ((4.5, 7), (5.0, 8), (5.5, 8), (6.0, 9), (6.5, 9), (7.0, 10)): print(f'   Sun {sun} down: strips to +{last}, that is to {last + 0.5:.1f} degrees: the terminator + {last + 0.5 - sun:.1f}')
print(f'the sunbeam\'s height above its lowest point, at the near part: 1.5 degrees from the meter with the Sun 8.19 down is {8.19 - 1.5:.2f} degrees from the terminator: {6371 * ((8.19 - 1.5) / 57.2958) ** 2 / 2:.0f} km; with the Sun 3.53 down, {3.53 - 1.5:.2f} degrees: {6371 * ((3.53 - 1.5) / 57.2958) ** 2 / 2:.1f} km')
print('the middle of the stretch (from 0.5 degree to the far end), km: ' + ', '.join(f'Sun {d} down: {(0.5 + e) / 2 * KM:.0f}' for d, e in ((3.53, 6.15), (4.32, 7.05), (5.08, 7.90), (5.83, 8.90), (6.57, 9.95), (7.34, 10.05), (8.19, 10.95))))
print('the far end less the terminator, km, at the seven depths (5.08 and 6.57 are the two looked at before the sheet): ' + ', '.join(f'{(e - d) * KM:.0f}' for d, e in ((3.53, 6.15), (4.32, 7.05), (5.08, 7.90), (5.83, 8.90), (6.57, 9.95), (7.34, 10.05), (8.19, 10.95))))
print('the model\'s count of light stopped after a first scattering (screen2_5.0.out and screen2_6.5.out of the first page, "by the stretches between collisions alone", cloud top 11 km), parts in 100 by strip +1, +2, +3: Sun 5.0 down 11.7, 3.9, 0.8; Sun 6.5 down 18.9, 9.8, 1.6')
print('the two measures of how fast the far end moves (result.md): the step\'s end +1.019 degree a degree (+0.864 to +1.070); REACH +0.754 (+0.707 to +0.796); the outermost steps by REACH +1.14 for 1.64 of the Sun\'s depth (the trials: about +1.3 for one for one, nought for an end that has stopped)')
