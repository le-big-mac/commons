# The page's sizes in per cent of light, from the sheets' degrees of the Sun's depth, at 1.3 magnitudes for a degree
# (the meters' own steepness at these levels), and the other small sums of the story. Reads nothing; the figures are
# those of the sealed sheets and their outputs (score_real.out, score2_real.out, screen_5.0.out), named beside each.
pc = lambda d: 100 * (1 - 10 ** (-0.4 * 1.3 * d))
rows = [
    (0.035, "what I expected, low end (the model's 0.07 for a top at 8 km, halved)"),
    (0.070, "what I expected, high end (the model's 0.14 for a top at 11 km, halved)"),
    (0.180, 'the most that line L2 allowed'),
    (0.2041, 'first sheet, fit A: high cloud at the terminator'),
    (0.2281, 'first sheet, L1: terminator less away'),
    (0.2318, "first sheet, L2: the Sun's side"),
    (0.2060, 'second sheet, fit A: high cloud at the terminator'),
    (0.2244, 'second sheet, R1: terminator less away'),
    (0.2234, "second sheet, R2: the Sun's side"),
    (0.2241, 'second sheet, R15: the 29 meters the first sheet never had'),
]
print('degrees of the Sun\'s depth for a full cover -> per cent of the light, at 1.3 magnitudes a degree')
for d, what in rows: print(f'   {d:.4f} degree = {pc(d):5.1f} per cent   {what}')
print("the model's own figures in per cent (screen_5.0.out, Sun 5 degrees down, strip at the terminator): top 8 km 7.9, top 11 km 15.7; halved 4.0 and 7.9")
print(f'what came out over what I expected: {0.2281 / 0.070:.1f} to {0.2281 / 0.035:.1f} times (L1); {0.2041 / 0.070:.1f} to {0.2041 / 0.035:.1f} times (the terminator alone)')
print(f"what the satellites' cloud adds with both witnesses in one fit (first sheet, fit G): {0.0667 / 0.1901:.2f} of the high cloud's figure; second sheet {0.0598 / 0.1909:.2f}")
print(f'the terminator over the ground at 111.2 km a degree: Sun 5.0 down {5.0 * 111.2:.0f} km, 6.5 down {6.5 * 111.2:.0f} km, difference {1.5 * 111.2:.0f} km; (5.1 and 6.6 as the meters pass the levels: {5.1 * 111.2:.0f} and {6.6 * 111.2:.0f})')
print(f'the place found: 4.83, 5.06, 5.15, 5.54 degrees = {4.83 * 111.2:.0f}, {5.06 * 111.2:.0f}, {5.15 * 111.2:.0f}, {5.54 * 111.2:.0f} km; the fainter level farther out by 0.16 to 0.47 degree = {0.16 * 111.2:.0f} to {0.47 * 111.2:.0f} km')
print(f'the three surprises over the main figure (0.2041): away {0.0240 / 0.2041:.2f}; low cloud at the terminator {0.0213 / 0.2041:.2f}; cloud overhead seen by the satellites {0.032 / 0.2041:.2f}; in the earlier years (over 0.2060): {0.018 / 0.2060:.2f}, {0.011 / 0.2060:.2f}, {0.011 / 0.2060:.2f}')
print(f'how fast the sky darkens: 1.3 magnitudes a degree at 0.17 degree a minute = {1.3 * 0.17:.2f} magnitude a minute = {100 * (1 - 10 ** (-0.4 * 1.3 * 0.17)):.0f} per cent a minute; 0.204 degree is {0.204 / 0.17:.1f} minutes')
print(f'the place can be put to within: the ranges of the four places (checker, fifth report) are +-{(5.32 - 5.00) / 2 * 111.2:.0f}, +-{(5.79 - 5.28) / 2 * 111.2:.0f}, +-{(5.01 - 4.65) / 2 * 111.2:.0f} and +-{(5.29 - 4.77) / 2 * 111.2:.0f} km')
print(f'year by year in the second sheet (checker, ninth report: -0.1914 in 2018 to -0.2475 in 2022, where the whole has -0.2244; 2016, five meters, -0.1716): {0.1914 / 0.2244:.2f} to {0.2475 / 0.2244:.2f} of the whole; 2016 {0.1716 / 0.2244:.2f}')
print(f'seen before the sealing, other meters as witnesses (the ozone page): {1269 + 662} + {8227 + 4593} = {1269 + 662 + 8227 + 4593} twilights at the brighter level, {100 * (1269 + 662 + 8227 + 4593) / 39492:.0f} in 100 of 39,492')
