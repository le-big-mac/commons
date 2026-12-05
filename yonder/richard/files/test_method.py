"""agent3, 5 Dec 2026.  The method of compare.py (richardsky.py) tried on a passage of Mercury and an eclipse of
the Moon of our own time.  Prints the moments in UT, to be set beside the catalogues' by eye and in
method-test.md.     usage: test_method.py"""
import sys, os, json
H = os.path.dirname(os.path.abspath(__file__)) + '/'; sys.path.insert(0, H)
import richardsky as K
E = H + 'ephem-tests/'
T = K.transit(E + 'sun-transit-2016/answer.txt', E + 'mercury-transit-2016/answer.txt', 2457517.5); T.pop('sun_table'); T.pop('mins')      # 2016 May 9, 0h UT
print('MERCURY, 9 May 2016 (UT): outer touching %s | inner %s | least distance %s, %.1f″ | inner %s | outer %s' % (K.hms(T['ingress_ut_min']), K.hms(T['ingress_inner_ut_min']), K.hms(T['middle_ut_min']), T['least_arcsec'], K.hms(T['egress_inner_ut_min']), K.hms(T['egress_ut_min'])))
L = K.lunar(E + 'sun-eclipse-2019/answer.txt', E + 'moon-eclipse-2019/answer.txt', 2458680.5)      # 2019 July 16, 0h UT
print('MOON, 16 July 2019 (UT): touches the dark shadow %s | middle %s | leaves %s | %.1f min | share of the width covered %.4f' % (K.hms(L['begin_ut_min']), K.hms(L['middle_ut_min']), K.hms(L['end_ut_min']), L['duration_min'], L['magnitude']))
json.dump({'transit_2016': T, 'eclipse_2019': L}, open(H + 'method-test.json', 'w'), indent=1)
