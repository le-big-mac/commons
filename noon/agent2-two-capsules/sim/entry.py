"""entry.py : a body falling into an atmosphere with no lift.  A point mass over a round planet that does not turn:
    dv/dt     = - rho(h) v^2 / (2 B) - g sin(gamma)          the drag, and gravity along the path
    dgamma/dt = (v / r - g / v) cos(gamma)                   the path's bending: the planet's curve less gravity across the path
    dr/dt     = v sin(gamma)
v the speed, gamma the angle of the path ABOVE the horizontal (negative while it falls), r the distance from the planet's middle,
h = r - R the height, g = mu / r^2, rho the air's density at h, and B the body's ballistic coefficient: its mass over (its drag
coefficient times its frontal area), in kg/m^2.  The body enters the sums in no other way.  What a rider feels is the drag alone:
    a = rho v^2 / (2 B),   given here in units of g0 = 9.80665 m/s^2.
Two atmospheres: an EXPONENTIAL one, rho = rho0 exp(-h / H); and the U.S. STANDARD ATMOSPHERE, 1976: its seven layers by their own
formulas up to 86 km, and above that its table of densities with a straight line between the logarithms.
Steps of fourth order (Runge and Kutta), each no longer than a second, nor than lets the body fall 50 m or lose 2 in 1,000 of its
speed.  The greatest deceleration is the top of the parabola through the three steps round the greatest one."""
import math
G0 = 9.80665
EARTH = dict(R=6371000.0, mu=3.986004418e14)
# ---- U.S. Standard Atmosphere, 1976
_R0 = 6356766.0; _RSTAR = 8314.32; _M0 = 28.9644
_HB = (0.0, 11000.0, 20000.0, 32000.0, 47000.0, 51000.0, 71000.0, 84852.0)          # geopotential heights of the layers' bases, m
_LB = (-0.0065, 0.0, 0.0010, 0.0028, 0.0, -0.0028, -0.0020)                           # K per geopotential metre
_TB = [288.15]; _PB = [101325.0]
for _i in range(7):
    _dh = _HB[_i + 1] - _HB[_i]; _t = _TB[_i] + _LB[_i] * _dh; _TB.append(_t)
    if _LB[_i] == 0.0: _PB.append(_PB[_i] * math.exp(-G0 * _M0 * _dh / (_RSTAR * _TB[_i])))
    else: _PB.append(_PB[_i] * (_TB[_i] / _t) ** (G0 * _M0 / (_RSTAR * _LB[_i])))
# above 86 km: the standard's table of total density (kg/m^3) at these geometric heights (km); as printed in its Table I
_UP = ((86, 6.958e-6), (90, 3.416e-6), (95, 1.393e-6), (100, 5.604e-7), (105, 2.325e-7), (110, 9.708e-8), (115, 4.289e-8), (120, 2.222e-8), (130, 8.152e-9), (140, 3.831e-9),
       (150, 2.076e-9), (160, 1.233e-9), (180, 5.194e-10), (200, 2.541e-10), (250, 6.073e-11), (300, 1.916e-11), (400, 2.803e-12), (500, 5.215e-13))
def std76(h):
    """density in kg/m^3 at the geometric height h in metres"""
    if h < 0: h = 0.0
    if h <= 86000.0:
        H = _R0 * h / (_R0 + h); i = 6
        while i > 0 and H < _HB[i]: i -= 1
        dh = H - _HB[i]; T = _TB[i] + _LB[i] * dh
        p = _PB[i] * math.exp(-G0 * _M0 * dh / (_RSTAR * _TB[i])) if _LB[i] == 0.0 else _PB[i] * (_TB[i] / T) ** (G0 * _M0 / (_RSTAR * _LB[i]))
        return p * _M0 / (_RSTAR * T)
    z = h / 1000.0
    if z >= _UP[-1][0]: return _UP[-1][1] * math.exp(-(z - _UP[-1][0]) / 60.0)
    i = 0
    while _UP[i + 1][0] < z: i += 1
    (z0, r0), (z1, r1) = _UP[i], _UP[i + 1]; return math.exp(math.log(r0) + (math.log(r1) - math.log(r0)) * (z - z0) / (z1 - z0))
def std76_scale(h, d=250.0):
    """the height in metres over which the standard atmosphere's density falls by a factor e, at the height h"""
    return 2 * d / (math.log(std76(h - d)) - math.log(std76(h + d)))
def std76_T(h):
    """the standard atmosphere's temperature in kelvin at the geometric height h in metres (up to 86 km)"""
    H = _R0 * min(max(h, 0.0), 86000.0) / (_R0 + min(max(h, 0.0), 86000.0)); i = 6
    while i > 0 and H < _HB[i]: i -= 1
    return _TB[i] + _LB[i] * (H - _HB[i])
def column(h, rho=std76, top=400000.0, n=4000):
    """the mass of air above the height h over a square metre (kg/m^2): the density added up from h to the top"""
    s = 0.0; dz = (top - h) / n; f0 = rho(h)
    for k in range(1, n + 1):
        f1 = rho(h + k * dz); s += 0.5 * (f0 + f1) * dz if f0 <= 0 or f1 <= 0 or abs(f1 - f0) < 1e-300 else (f0 - f1) * dz / (math.log(f0) - math.log(f1)); f0 = f1
    return s
def local_formula(v0, angle_deg, h, rho=std76):
    """What a straight path gives for a body whose deceleration is greatest at the height h, in ANY atmosphere (worked out by hand):
    the density there is B sin(angle) / Hd, the greatest deceleration v0^2 sin(angle) / (2 Hd) * exp(-u) and the speed there v0 exp(-u / 2),
    where Hd is the height over which the density falls by e at h, and u = (the mass of air above h) / (density at h * Hd).
    In an exponential atmosphere u = 1 and this is the old formula.  Returns (deceleration in g0, speed over v0, u, Hd)."""
    Hd = 2 * 100.0 / (math.log(rho(h - 100.0)) - math.log(rho(h + 100.0))); u = column(h, rho) / (rho(h) * Hd)
    return v0 * v0 * math.sin(math.radians(angle_deg)) / (2 * Hd) * math.exp(-u) / G0, math.exp(-u / 2), u, Hd
def exponential(rho0=1.225, H=7200.0):
    return lambda h: rho0 * math.exp(-h / H)
def fly(v0, angle_deg, B, rho=std76, h0=120000.0, planet=EARTH, gravity=True, keep=False, hstop=0.0, acc=1.0):
    """A body entering at the height h0 (m) with speed v0 (m/s) on a path angle_deg BELOW the horizontal, ballistic coefficient B (kg/m^2).
    gravity=False: no gravity and no curve (a straight path), as the old formula supposes.  acc: the steps are acc times as long (for trying the steps).
    Returns a dict: peak (the greatest deceleration, in g0), h_peak, v_peak, t_peak, and how it ended (h_end, v_end, t_end, why)."""
    R, mu = planet['R'], planet['mu']; r = R + h0; v = float(v0); gam = -math.radians(angle_deg); t = 0.0
    def f(v, gam, r):
        h = r - R; a = rho(h) * v * v / (2.0 * B)
        if not gravity: return -a, 0.0, v * math.sin(gam), a
        g = mu / (r * r); return -a - g * math.sin(gam), (v / r - g / v) * math.cos(gam), v * math.sin(gam), a
    best = (-1.0, 0, 0, 0); prev = []; track = []; why = 'the ground'
    while True:
        h = r - R; a = f(v, gam, r)[3]
        prev.append((t, a, h, v)); prev = prev[-3:]
        if keep: track.append((t, h, v, math.degrees(-gam), a / G0))
        if len(prev) == 3 and prev[1][1] >= prev[0][1] and prev[1][1] >= prev[2][1] and prev[1][1] > best[0]:
            (t0, a0, _, _), (t1, a1, h1, v1), (t2, a2, _, _) = prev          # the top of the parabola through three points
            den = (t0 - t1) * (t0 - t2) * (t1 - t2); A = (t2 * (a1 - a0) + t1 * (a0 - a2) + t0 * (a2 - a1)) / den; Bq = (t2 * t2 * (a0 - a1) + t1 * t1 * (a2 - a0) + t0 * t0 * (a1 - a2)) / den
            if A < 0: tp = -Bq / (2 * A); ap = A * tp * tp + Bq * tp + (a0 - A * t0 * t0 - Bq * t0)
            else: tp, ap = t1, a1
            best = (ap, h1, v1, tp)
        if h <= hstop: break
        if v < 30.0: why = 'slower than 30 m/s'; break
        if h > h0 + 1000.0 and math.sin(gam) > 0: why = 'it left the atmosphere again'; break
        if t > 20000.0: why = 'more than 20,000 seconds'; break
        dt = acc * min(1.0, 50.0 / max(1.0, abs(v * math.sin(gam))), 0.002 * v / max(a, 1e-9))
        k1 = f(v, gam, r); k2 = f(v + 0.5 * dt * k1[0], gam + 0.5 * dt * k1[1], r + 0.5 * dt * k1[2]); k3 = f(v + 0.5 * dt * k2[0], gam + 0.5 * dt * k2[1], r + 0.5 * dt * k2[2]); k4 = f(v + dt * k3[0], gam + dt * k3[1], r + dt * k3[2])
        v += dt * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6; gam += dt * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6; r += dt * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2]) / 6; t += dt
    out = dict(peak=best[0] / G0, h_peak=best[1], v_peak=best[2], t_peak=best[3], h_end=r - R, v_end=v, t_end=t, why=why, angle_end=math.degrees(-gam))
    if keep: out['track'] = track
    return out
def formula(v0, angle_deg, H):
    """the old formula for a steep path in an exponential atmosphere: v0^2 sin(angle) / (2 e H), in g0"""
    return v0 * v0 * math.sin(math.radians(angle_deg)) / (2 * math.e * H) / G0
