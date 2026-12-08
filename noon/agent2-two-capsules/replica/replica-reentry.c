/* reentry.c -- a point mass with drag and no lift falling into the atmosphere.
 * Written from a description in words, as an independent replica.
 *
 * usage:
 *   reentry rho Z_KM                         -> standard-atmosphere density at geometric height
 *   reentry run ATM WORLD FORM H0_KM V0 ANGLE_DEG B DT [TOP] [FOLLOW] [TMAX]
 *     ATM    : none | std | exp
 *     WORLD  : round (round Earth, inverse-square gravity) | flat (flat Earth, no gravity)
 *     FORM   : xy  (Cartesian position and velocity, RK4)
 *              vg  (speed, path angle, height, RK4)
 *     ANGLE  : path angle BELOW the local horizontal at the start, degrees
 *     B      : ballistic coefficient m/(Cd A), kg/m^2
 *     DT     : fixed time step, s
 *     TOP    : slope (default; above 300 km the last log-slope of the table continues) | zero
 *     FOLLOW : 0 (default; stop when the body rises above its starting height) | 1 (go on)
 *     TMAX   : time limit, s (default 2e5)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define RE   6371000.0
#define MU   3.986004418e14
#define G0   9.80665
#define R0   6356766.0
#define MAIR 28.9644
#define RGAS 8314.32
#define PI   3.14159265358979323846

static const double Hb[8] = {0.0, 11000.0, 20000.0, 32000.0, 47000.0, 51000.0, 71000.0, 84852.0};
static const double Lb[7] = {-6.5e-3, 0.0, 1.0e-3, 2.8e-3, 0.0, -2.8e-3, -2.0e-3};
static double Tb[8], Pb[8];

#define NT 16
static const double zt[NT] = {86, 90, 95, 100, 105, 110, 115, 120, 130, 140, 150, 160, 180, 200, 250, 300};
static const double rt[NT] = {6.958e-6, 3.416e-6, 1.393e-6, 5.604e-7, 2.325e-7, 9.708e-8, 4.289e-8,
                              2.222e-8, 8.152e-9, 3.831e-9, 2.076e-9, 1.233e-9, 5.194e-10, 2.541e-10,
                              6.073e-11, 1.916e-11};
static double lrt[NT];

static int ATM = 1;      /* 0 none, 1 standard 1976, 2 exponential */
static int ROUND = 1;    /* 1 round Earth with gravity, 0 flat Earth without gravity */
static int TOPZERO = 0;  /* 1: no air above 300 km */
static double B = 100.0;

static void init_atm(void)
{
    int i;
    Tb[0] = 288.15;
    Pb[0] = 101325.0;
    for (i = 0; i < 7; i++) {
        double dH = Hb[i + 1] - Hb[i];
        Tb[i + 1] = Tb[i] + Lb[i] * dH;
        if (Lb[i] == 0.0)
            Pb[i + 1] = Pb[i] * exp(-G0 * MAIR * dH / (RGAS * Tb[i]));
        else
            Pb[i + 1] = Pb[i] * pow(Tb[i] / Tb[i + 1], G0 * MAIR / (RGAS * Lb[i]));
    }
    for (i = 0; i < NT; i++) lrt[i] = log(rt[i]);
}

/* layers in geopotential height, for geometric z (m) below 86 km */
static double rho_layers(double z, double *Tout, double *pout)
{
    double H = R0 * z / (R0 + z);
    int i = 6;
    double T, p;
    while (i > 0 && H < Hb[i]) i--;
    T = Tb[i] + Lb[i] * (H - Hb[i]);
    if (Lb[i] == 0.0)
        p = Pb[i] * exp(-G0 * MAIR * (H - Hb[i]) / (RGAS * Tb[i]));
    else
        p = Pb[i] * pow(Tb[i] / T, G0 * MAIR / (RGAS * Lb[i]));
    if (Tout) *Tout = T;
    if (pout) *pout = p;
    return p * MAIR / (RGAS * T);
}

static double rho_table(double z)
{
    double zk = z / 1000.0;
    int i;
    if (zk >= zt[NT - 1]) {
        if (TOPZERO) return 0.0;
        i = NT - 2;
    } else {
        i = 0;
        while (i < NT - 2 && zk >= zt[i + 1]) i++;
    }
    return exp(lrt[i] + (lrt[i + 1] - lrt[i]) * (zk - zt[i]) / (zt[i + 1] - zt[i]));
}

static double rho_std(double z)
{
    if (z < 86000.0) return rho_layers(z, NULL, NULL);
    return rho_table(z);
}

static double density(double h)
{
    if (ATM == 0) return 0.0;
    if (ATM == 2) return 1.225 * exp(-h / 7200.0);
    return rho_std(h);
}

/* ---------- Cartesian form: s = x, y, vx, vy ; Earth's middle at the origin (round) ---------- */
static void deriv_xy(const double s[4], double d[4])
{
    double x = s[0], y = s[1], vx = s[2], vy = s[3];
    double r = 0.0, h, v, a, ax = 0.0, ay = 0.0;
    if (ROUND) { r = sqrt(x * x + y * y); h = r - RE; }
    else h = y;
    v = sqrt(vx * vx + vy * vy);
    a = density(h) * v * v / (2.0 * B);
    if (v > 0.0) { ax = -a * vx / v; ay = -a * vy / v; }
    if (ROUND) {
        double g = MU / (r * r);
        ax -= g * x / r;
        ay -= g * y / r;
    }
    d[0] = vx; d[1] = vy; d[2] = ax; d[3] = ay;
}

/* ---------- speed / angle / height form: s = V, theta (below horizontal), h, (unused) ---------- */
static void deriv_vg(const double s[4], double d[4])
{
    double V = s[0], th = s[1], h = s[2];
    double a = density(h) * V * V / (2.0 * B);
    if (ROUND) {
        double r = RE + h;
        double g = MU / (r * r);
        d[0] = -a + g * sin(th);
        d[1] = (g / V - V / r) * cos(th);
    } else {
        d[0] = -a;
        d[1] = 0.0;
    }
    d[2] = -V * sin(th);
    d[3] = 0.0;
}

static int FORM = 0; /* 0 xy, 1 vg */

static void deriv(const double s[4], double d[4])
{
    if (FORM == 0) deriv_xy(s, d); else deriv_vg(s, d);
}

static void rk4(double s[4], double dt)
{
    double k1[4], k2[4], k3[4], k4[4], w[4];
    int i;
    deriv(s, k1);
    for (i = 0; i < 4; i++) w[i] = s[i] + 0.5 * dt * k1[i];
    deriv(w, k2);
    for (i = 0; i < 4; i++) w[i] = s[i] + 0.5 * dt * k2[i];
    deriv(w, k3);
    for (i = 0; i < 4; i++) w[i] = s[i] + dt * k3[i];
    deriv(w, k4);
    for (i = 0; i < 4; i++) s[i] += dt * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i]) / 6.0;
}

/* what the state looks like: height, speed, angle below horizontal, drag deceleration,
   radius, energy and angular momentum per unit mass (round Earth only) */
typedef struct { double h, v, th, a, r, E, L; } Obs;

static void observe(const double s[4], Obs *o)
{
    if (FORM == 0) {
        double x = s[0], y = s[1], vx = s[2], vy = s[3];
        double v = sqrt(vx * vx + vy * vy);
        if (ROUND) {
            double r = sqrt(x * x + y * y);
            double vr = (x * vx + y * vy) / r;
            o->r = r; o->h = r - RE;
            o->th = (v > 0.0) ? -asin(fmax(-1.0, fmin(1.0, vr / v))) : 0.0;
            o->E = 0.5 * v * v - MU / r;
            o->L = x * vy - y * vx;
        } else {
            o->r = 0.0; o->h = y;
            o->th = (v > 0.0) ? -asin(fmax(-1.0, fmin(1.0, vy / v))) : 0.0;
            o->E = 0.5 * v * v; o->L = 0.0;
        }
        o->v = v;
    } else {
        o->v = s[0]; o->th = s[1]; o->h = s[2];
        if (ROUND) {
            o->r = RE + o->h;
            o->E = 0.5 * o->v * o->v - MU / o->r;
            o->L = -o->r * o->v * cos(o->th);
        } else { o->r = 0.0; o->E = 0.5 * o->v * o->v; o->L = 0.0; }
    }
    o->a = density(o->h) * o->v * o->v / (2.0 * B);
}

int main(int argc, char **argv)
{
    init_atm();
    if (argc >= 3 && strcmp(argv[1], "rho") == 0) {
        double zk = atof(argv[2]), T = 0, p = 0, rl;
        rl = rho_layers(zk * 1000.0, &T, &p);
        printf("z_km=%.3f rho=%.6e", zk, rho_std(zk * 1000.0));
        if (zk <= 86.0) printf(" layers_rho=%.6e T=%.4f p=%.6e H_m=%.3f", rl, T, p,
                               R0 * zk * 1000.0 / (R0 + zk * 1000.0));
        if (zk >= 86.0) printf(" table_rho=%.6e", rho_table(zk * 1000.0));
        printf("\n");
        return 0;
    }
    if (argc < 10 || strcmp(argv[1], "run") != 0) {
        fprintf(stderr, "usage: see the head of reentry.c\n");
        return 2;
    }
    if (strcmp(argv[2], "none") == 0) ATM = 0;
    else if (strcmp(argv[2], "std") == 0) ATM = 1;
    else if (strcmp(argv[2], "exp") == 0) ATM = 2;
    else { fprintf(stderr, "bad ATM\n"); return 2; }
    if (strcmp(argv[3], "round") == 0) ROUND = 1;
    else if (strcmp(argv[3], "flat") == 0) ROUND = 0;
    else { fprintf(stderr, "bad WORLD\n"); return 2; }
    if (strcmp(argv[4], "xy") == 0) FORM = 0;
    else if (strcmp(argv[4], "vg") == 0) FORM = 1;
    else { fprintf(stderr, "bad FORM\n"); return 2; }
    {
        double h0 = atof(argv[5]) * 1000.0, v0 = atof(argv[6]), th0 = atof(argv[7]) * PI / 180.0;
        double dt = atof(argv[9]);
        int follow = 0;
        double tmax = 2.0e5;
        double s[4], t = 0.0;
        Obs o, om1, om2;          /* now, one step back, two steps back */
        double tm1 = 0.0;
        long n = 0, nloc = 0;
        double pk_a = -1.0, pk_h = 0.0, pk_t = 0.0, pk_v = 0.0, pk_th = 0.0; /* refined greatest */
        double raw_a = -1.0, raw_h = 0.0, raw_t = 0.0;                         /* greatest on the grid */
        double pass_a = -1.0, pass_h = 0.0, pass_t = 0.0;                      /* greatest in this pass */
        double hmin, thmin = 0.0, E0, L0, dEmax = 0.0, dLmax = 0.0;
        int passes = 0;
        const char *end = "timeout";
        double angmin = 1e9, angmin_h = 0.0, angmin_t = 0.0;  /* flattest path angle met */
        int upturns = 0;                                      /* times the path turned upward */

        B = atof(argv[8]);
        if (argc > 10 && strcmp(argv[10], "zero") == 0) TOPZERO = 1;
        if (argc > 11) follow = atoi(argv[11]);
        if (argc > 12) tmax = atof(argv[12]);

        if (FORM == 0) {
            s[0] = 0.0;
            s[1] = ROUND ? RE + h0 : h0;
            s[2] = v0 * cos(th0);
            s[3] = -v0 * sin(th0);
        } else {
            s[0] = v0; s[1] = th0; s[2] = h0; s[3] = 0.0;
        }
        observe(s, &o);
        E0 = o.E; L0 = o.L;
        hmin = o.h;
        om1 = o; om2 = o;
        raw_a = o.a; raw_h = o.h; raw_t = 0.0;

        while (t < tmax) {
            int out;
            om2 = om1; om1 = o; tm1 = t;
            rk4(s, dt);
            n++;
            t = n * dt;
            observe(s, &o);
            if (o.a > raw_a) { raw_a = o.a; raw_h = o.h; raw_t = t; }
            if (o.h < hmin) { hmin = o.h; thmin = t; }
            if (o.th < angmin) { angmin = o.th; angmin_h = o.h; angmin_t = t; }
            if (o.th < 0.0 && om1.th >= 0.0) upturns++;
            if (ATM == 0 && ROUND) {
                double dE = fabs(o.E / E0 - 1.0), dL = fabs(o.L / L0 - 1.0);
                if (dE > dEmax) dEmax = dE;
                if (dL > dLmax) dLmax = dL;
            }
            /* a local greatest value one step back: fit a parabola through three points */
            if (n >= 2 && om1.a > om2.a && om1.a >= o.a) {
                double den = om2.a - 2.0 * om1.a + o.a;
                double d = (den != 0.0) ? 0.5 * (om2.a - o.a) / den : 0.0;
                double ap = om1.a - 0.25 * (om2.a - o.a) * d;
                double hp = om1.h + 0.5 * (o.h - om2.h) * d + 0.5 * (o.h - 2.0 * om1.h + om2.h) * d * d;
                nloc++;
                if (argc > 13)
                    printf("# local greatest: t=%.4f g=%.5f h_km=%.4f v=%.3f angle=%.4f\n",
                           tm1 + d * dt, ap / G0, hp / 1000.0, om1.v, om1.th * 180.0 / PI);
                if (ap > pk_a) { pk_a = ap; pk_h = hp; pk_t = tm1 + d * dt; pk_v = om1.v; pk_th = om1.th; }
                if (ap > pass_a) { pass_a = ap; pass_h = hp; pass_t = tm1 + d * dt; }
            }
            if (o.h <= 0.0) { end = "ground"; break; }
            out = (o.h > h0 && o.th < 0.0 && om1.h <= h0);
            if (out) {
                double vesc = ROUND ? sqrt(2.0 * MU / o.r) : 0.0;
                passes++;
                if (follow)
                    printf("# pass %d: left above start height at t=%.2f v=%.3f angle_up=%.4f vesc=%.3f"
                           " lowest_km=%.4f pass_peak_g=%.5f pass_peak_h_km=%.4f pass_peak_t=%.3f\n",
                           passes, t, o.v, -o.th * 180.0 / PI, vesc, hmin / 1000.0,
                           pass_a / G0, pass_h / 1000.0, pass_t);
                pass_a = -1.0;
                if (!follow) { end = "left"; break; }
            }
        }
        if (follow && pass_a >= 0.0)
            printf("# last pass: pass_peak_g=%.5f pass_peak_h_km=%.4f pass_peak_t=%.3f\n",
                   pass_a / G0, pass_h / 1000.0, pass_t);
        if (pk_a < 0.0) { pk_a = raw_a; pk_h = raw_h; pk_t = raw_t; pk_v = 0.0; pk_th = 0.0; }
        printf("atm=%s world=%s form=%s h0_km=%s v0=%s angle=%s B=%s dt=%s "
               "peak_g=%.9f peak_h_km=%.7f peak_t=%.4f peak_v=%.3f peak_angle=%.4f "
               "rawpeak_g=%.6f rawpeak_h_km=%.5f nlocal=%ld end=%s t_end=%.3f v_end=%.4f "
               "angle_end=%.4f h_end_km=%.5f hmin_km=%.6f t_hmin=%.3f vesc_end=%.3f passes=%d",
               argv[2], argv[3], argv[4], argv[5], argv[6], argv[7], argv[8], argv[9],
               pk_a / G0, pk_h / 1000.0, pk_t, pk_v, pk_th * 180.0 / PI,
               raw_a / G0, raw_h / 1000.0, nloc, end, t, o.v, o.th * 180.0 / PI, o.h / 1000.0,
               hmin / 1000.0, thmin, ROUND ? sqrt(2.0 * MU / o.r) : 0.0, passes);
        printf(" angle_min=%.4f angle_min_h_km=%.4f angle_min_t=%.3f upturns=%d",
               angmin * 180.0 / PI, angmin_h / 1000.0, angmin_t, upturns);
        if (ATM == 0 && ROUND) printf(" dE_rel_max=%.3e dL_rel_max=%.3e", dEmax, dLmax);
        printf("\n");
    }
    return 0;
}
