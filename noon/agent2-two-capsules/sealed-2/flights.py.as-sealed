"""flights.py : the flights of who-knows/conditions.md as my program takes them, and my reckoning of each one's greatest deceleration.
Nothing here is taken from who-knows/peaks.md, which I had not opened when this was written and sealed with sheet 2.
Three kinds of reckoning:
 EARTH (F05 to F11): the program (sim/entry.py, with gravity and the Earth's curve, the 1976 standard atmosphere), started at the height the
   sources give with the speed and the angle RELATIVE TO THE AIR.  Where a source gives the angle only in the frame that does not turn with
   the Earth, the angle relative to the air is taken so that the speed downward is the same: sin(relative) = sin(inertial) * inertial speed
   / relative speed.
 MERCURY-REDSTONE (F01 to F04): the sources give the state at the booster's cutoff and the greatest height, not the entry.  The program is
   started at the greatest height, level, with the cutoff's horizontal speed (space fixed; the sources give no other), and falls from there.
   The capsule's ballistic coefficient is not in the sources: 300 kg/m^2 is MY ASSUMPTION.
 MARS (F12 to F17): the program with Mars's radius and gravity and an exponential atmosphere, 0.016 kg/m^3 at the ground and a scale height
   of 9 km: MY GUESS at the air where these landers brake hardest (the peak hardly depends on the first figure).
 ELSEWHERE (F18 to F23, Titan, Venus, Jupiter; all but Jupiter's steep): the OLD FORMULA v^2 sin(angle) / (2 e H) with a scale height from
   the gas law, H = R T / (M g), for a temperature, a molar mass and a gravity that I wrote down from memory: Titan 175 K, 27.8, 1.11 m/s^2
   (47 km); Venus 200 K, 43.45, 8.64 (4.4 km); Jupiter 160 K, 2.31, 24.8 (23 km)."""
import sys, math
sys.path.insert(0, '/home/agent2/reentry/sim'); import entry as E
MARS = dict(R=3389500.0, mu=4.2828e13); MARS_AIR = E.exponential(0.016, 9000.0)
def rel_angle(inertial_deg, v_in, v_rel): return math.degrees(math.asin(math.sin(math.radians(inertial_deg)) * v_in / v_rel))
FT, NMI = 0.3048, 1852.0
# id, name, how, then what the reckoning needs
EARTH = [('F05', 'Project FIRE II, 1965', 11350.339, 14.737, 164.1, 121920.0, 'relative speed and angle at 121.92 km (the flight report\'s table); B from the guide'),
         ('F06', 'PAET, 1971', 6660.0, 41.0, 68.4, 93000.0, 'relative speed and angle at 93 km (the guide)'),
         ('F07', 'Genesis capsule, 2004', 10800.0, rel_angle(8.0, 11040.0, 10800.0), 80.0, 134400.0, 'relative speed from the guide; angle from the paper\'s inertial 8.0 degrees; the height taken as Stardust\'s (the same radius of entry, the same place): my assumption'),
         ('F08', 'Stardust capsule, 2006', 12450.0, rel_angle(8.2, 12800.0, 12450.0), 60.0, 134400.0, 'the guide\'s speeds, relative and inertial; the paper\'s inertial angle; the guide\'s height'),
         ('F09', 'Hayabusa capsule, 2010', 11650.0, rel_angle(12.3545, 12035.0, 11650.0), 133.72, 201922.3, 'the observation paper\'s inertial state at 201.9 km; relative speed from the guide'),
         ('F10', 'Hayabusa2 capsule, 2020', 11580.0, 12.06, 113.5, 200000.0, 'the guide only; its angle taken as relative and at 200 km, as its figures for Hayabusa are: my assumption'),
         ('F11', 'OSIRIS-REx capsule, 2023', 12200.0, rel_angle(8.2, 12380.0, 12200.0), 71.0, 134400.0, 'the paper\'s design speed and angle taken as inertial; relative speed from the guide; the height taken as Stardust\'s: my assumptions')]
REDSTONE = [('F01', 'Mercury-Redstone 1A, 1960', 7200.0, 41.0, 113.56), ('F02', 'Mercury-Redstone 2, 1961', 8590.0, 40.4, 136.43), ('F03', 'Mercury-Redstone 3, 1961', 7388.0, 41.0, 101.24), ('F04', 'Mercury-Redstone 4, 1961', 7580.0, 41.0, 102.76)]
MARSF = [('F12', 'Mars Pathfinder, 1997', 7479.0, 13.649, 62.4, 3522200.0 - 3389500.0, 'the navigation paper\'s relative state at a radius of 3522.2 km'),
         ('F13', 'Spirit, 2004', 5630.0 * 5.39 / 5.78, rel_angle(11.5, 5.78, 5.39), 88.96, 3522200.0 - 3389500.0, 'the paper\'s inertial speed and nominal angle; relative over inertial as in the guide (5.39 / 5.78); the radius of entry taken as 3522.2 km: my assumption'),
         ('F14', 'Opportunity, 2004', 5700.0 * 5.39 / 5.78, rel_angle(11.5, 5.78, 5.39), 88.96, 3522200.0 - 3389500.0, 'as Spirit'),
         ('F15', 'Phoenix, 2008', 5600.0, 13.0, 65.0, 3522200.0 - 3389500.0, 'the paper\'s inertial design values (no relative ones in the sources); B from the guide'),
         ('F16', 'Schiaparelli, 2016', 5790.0, 12.48, 75.2, 120000.0, 'the guide only: relative speed, the angle at 120 km'),
         ('F17', 'InSight, 2018', 5542.2, 12.57, 65.0, 3522140.0 - 3389500.0, 'the paper\'s reconstructed relative state at a radius of 3522.14 km; B from the guide')]
ELSE = [('F18', 'Huygens at Titan, 2005', 6000.0, 65.4, 47000.0), ('F19', 'Pioneer Venus Large Probe, 1978', 11540.0, 32.37, 4400.0), ('F20', 'Pioneer Venus Small North Probe, 1978', 11540.0, 68.74, 4400.0),
        ('F21', 'Pioneer Venus Small Night Probe, 1978', 11540.0, 41.50, 4400.0), ('F22', 'Pioneer Venus Small Day Probe, 1978', 11540.0, 25.42, 4400.0), ('F23', 'Galileo probe at Jupiter, 1995', 47410.0, 8.41, 23000.0)]
def reckon():
    out = []
    for fid, name, v, ang, B, h0, how in EARTH:
        r = E.fly(v, ang, B, h0=h0); out.append(dict(id=fid, name=name, kind='earth', g=r['peak'], old=E.formula(v, ang, 7200.0), h=r['h_peak'] / 1000, v=v, ang=ang, B=B, how=how))
    for fid, name, vc, av, ha in REDSTONE:
        vh = vc * FT * math.sin(math.radians(av)); r = E.fly(vh, 0.0, 300.0, h0=ha * NMI); out.append(dict(id=fid, name=name, kind='redstone', g=r['peak'], old=float('nan'), h=r['h_peak'] / 1000, v=vh, ang=0.0, B=300.0, how='level at %.1f km with %.0f m/s; B assumed' % (ha * NMI / 1000, vh)))
    for fid, name, v, ang, B, h0, how in MARSF:
        r = E.fly(v, ang, B, rho=MARS_AIR, h0=h0, planet=MARS); out.append(dict(id=fid, name=name, kind='mars', g=r['peak'], old=E.formula(v, ang, 9000.0), h=r['h_peak'] / 1000, v=v, ang=ang, B=B, how=how))
    for fid, name, v, ang, H in ELSE:
        out.append(dict(id=fid, name=name, kind='else', g=E.formula(v, ang, H), old=E.formula(v, ang, H), h=float('nan'), v=v, ang=ang, B=float('nan'), how='the old formula with a scale height of %.1f km' % (H / 1000)))
    return out
if __name__ == '__main__':
    print('my reckoning of each flight\'s greatest deceleration, in g (from who-knows/conditions.md alone)')
    for r in reckon(): print('%s  %-38s %8.2f g   (%s: %7.0f m/s, %5.2f degrees, B %6.1f; hardest at %5.1f km; the old formula %7.2f g)  %s' % (r['id'], r['name'], r['g'], r['kind'], r['v'], r['ang'], r['B'], r['h'], r['old'], r['how']))
