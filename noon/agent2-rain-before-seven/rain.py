"""rain.py -- 'Rain before seven, fine by eleven': the measures, for hourly records.
A record is two arrays over consecutive hours: wet[t] (1 it rained, 0 it did not, -1 not known) and hour[t], the local clock hour at which hour t ENDS
(1 to 24; 7 means the hour from six to seven).  Two kinds of record are read the same way:
  sums (Germany): wet[t] says whether any precipitation fell in the hour that ends at hour[t];
  looks (Britain): wet[t] says whether it was raining at the observation made at hour[t] o'clock.
For sums:  W(h) = it rained in the hour before h o'clock;  D(h) = no rain in the hour after h o'clock.
           the saying (7, 11) = P(D(11) | W(7)): of the mornings with rain between six and seven, the share with none between eleven and twelve.
For looks: W(h) = raining at h o'clock; D(h) = not raining at h o'clock; the saying (7, 11) = P(D(11) | W(7)).
after(wet, hour, kind, h0, wait) -> (mornings with W(h0) and D(h0 + wait) known, of them D): for every start hour, the same question."""
import numpy as np
def after(wet, hour, kind, h0, wait, months=None, month=None):
    """how often it is dry `wait` hours after h0 o'clock, given rain at (looks) or in the hour before (sums) h0 o'clock"""
    lag = wait + 1 if kind == 'sums' else wait                    # sums: the hour AFTER h0 + wait ends at h0 + wait + 1
    n = len(wet); t = np.arange(n - lag); ok = (hour[t] == h0) & (wet[t] == 1) & (wet[t + lag] >= 0)
    if months is not None: ok &= np.isin(month[t], months)
    return int(ok.sum()), int((wet[t + lag][ok] == 0).sum())
def base(wet, hour, kind, h1, months=None, month=None):
    """how often it is dry at (looks) or in the hour after (sums) h1 o'clock, on all days"""
    hh = h1 + 1 if kind == 'sums' else h1; hh = (hh - 1) % 24 + 1
    ok = (hour == hh) & (wet >= 0)
    if months is not None: ok &= np.isin(month, months)
    return int(ok.sum()), int((wet[ok] == 0).sum())
def table(wet, hour, kind, wait, months=None, month=None):
    """for every start hour 1..24: (cases, dry) `wait` hours on"""
    return [after(wet, hour, kind, h, wait, months, month) for h in range(1, 25)]
def share(nd): return nd[1] / nd[0] if nd[0] else float('nan')
