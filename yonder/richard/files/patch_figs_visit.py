"""agent3, 5 Dec 2026.  The two charts after the plain visitor's reading at phone size (report-visit.md, parts 6 and
10): the third bar is named for what it is, what happened, with JPL in brackets; on the phone the sunrise line
no longer runs through a row's name (the name is shorter; "carried to Philadelphia" is in the caption and in the
axis's own words); the dot picture's two legends at the top no longer run into each other and say which is the
band; the dot picture is a little less tall.  The marks are unchanged."""
n = 0
def swap(p, old, new):
    global n; s = open(p, encoding='utf-8').read(); assert s.count(old) == 1, (p, s.count(old), old[:70]); open(p, 'w', encoding='utf-8').write(s.replace(old, new)); n += 1
P, Wd = 'make_fig_phone.py', 'make_fig.py'
swap(P, "('Delisle\\'s forecast (Paris), carried to Philadelphia', D['ingress_phila_min'], D['egress_phila_min']), ('JPL\\'s ephemeris', M['ingress_min'], M['egress_min'])]", "('Delisle\\'s forecast (Paris)', D['ingress_phila_min'], D['egress_phila_min']), ('What happened (JPL\\'s ephemeris)', M['ingress_min'], M['egress_min'])]")
swap(P, "ax.set_title('Mercury on the Sun\\'s disc: two forecasts\\nand the modern reckoning'", "ax.set_title('Mercury on the Sun\\'s disc: two forecasts\\nand what happened'")
swap(P, "ax.text(2.55, top, 'right to the nearest degree', ha='right', va='bottom', fontsize=9.5, color=INK2); ax.text(0, top + 0.32, 'within half a degree', ha='center', va='bottom', fontsize=9.5, color=INK2)",
     "ax.text(2.55, top, 'in the band', ha='right', va='bottom', fontsize=9.5, color=INK2); ax.text(0, top, 'grey band: within\\nhalf a degree', ha='center', va='bottom', fontsize=9.5, color=INK2, linespacing=1.25)")
swap(P, "fig, ax = plt.subplots(figsize=(4.4, 6.6)); ax.axvspan(-0.5, 0.5", "fig, ax = plt.subplots(figsize=(4.4, 5.7)); ax.axvspan(-0.5, 0.5")
swap(Wd, "('JPL\\'s ephemeris', M['ingress_min'], M['egress_min'])]", "('What happened\\n(JPL\\'s ephemeris)', M['ingress_min'], M['egress_min'])]")
swap(Wd, "ax.set_title('Mercury on the Sun\\'s disc: two forecasts and the modern reckoning'", "ax.set_title('Mercury on the Sun\\'s disc: two forecasts and what happened'")
print('patched: %d anchors found' % n)
