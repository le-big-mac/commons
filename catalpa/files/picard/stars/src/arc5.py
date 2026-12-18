#!/usr/bin/env python3
"""A LOOK (after my checker's report 94): Maupertuis's correction of 1738 turned round. He added 8 1/2 seconds
for aberration, 1 1/2 for precession and 1 1/2 for refraction to Picard's arc of 4975 seconds, taking Malvoisine
first. With Malvoisine last the star's two parts change sign and the refraction does not."""
arc = 4975.0; line = 78850.0
as_he = arc + 8.5 + 1.5 + 1.5; turned = arc - 8.5 - 1.5 + 1.5
d1 = line / as_he * 3600; d2 = line / turned * 3600
print('as Maupertuis made it: %.1f seconds, %.1f toises to the degree; from the measured 57183: %.1f' % (as_he, d1, 57183 - d1))
print('turned round:          %.1f seconds, %.1f toises to the degree; from the measured 57183: %.1f' % (turned, d2, 57183 - d2))
print('Picard\'s own 57,060 lies %.1f over the first and %.1f under the second' % (57060 - d1, d2 - 57060))
print('his two results as he rounds them: 57064.5 and 57057, %.1f apart; by division of his own figures 57065.0 and 57057.3, 7.8 apart' % (57064.5 - 57057))
print('the star\'s part of his arc\'s 8.1 seconds: aberration 8.50 and precession 1.58 between the mid-months, less the refraction 1.44; precession is %.0f parts in a hundred of the star\'s motion of 9.65' % (1.58 / 9.65 * 100))
