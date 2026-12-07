/* hopper.c -- discs in two dimensions running out through a hole in a flat
 * bottom, written from a description in words (replica).
 *
 * Units: mean diameter 1, mass of a disc of diameter 1 is 1 (m = d^2),
 * I = m d^2 / 8, gravity 1 downwards.
 *
 * Usage:
 *   hopper checka                         one disc dropped on the bottom
 *   hopper checkb                         one disc sliding along the bottom
 *   hopper run N SEED SKIP COUNT OUTFILE  settle N discs, open hole, let SKIP
 *                                         pass, count the next COUNT
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

static const double KN = 1.0e5;
static const double KT = 2.0e5 / 7.0;
static const double MU = 0.5;
static const double REST = 0.5;
static double G = 1.0;             /* gravity; set to 0 only in the two-disc check */
static const double LX = 40.0, HOLE_L = 16.0, HOLE_R = 24.0;
static const double DMIN = 0.8, DMAX = 1.2;
static const double SKIN = 0.3;
static const double YOUT = -3.0;     /* a disc below this is put back on top */
#define MAXH 16

static int N;
static double *x, *y, *vx, *vy, *w, *fx, *fy, *tq, *r, *m, *invm, *invI, *xiw, *xb, *yb;
static int *pa, *pb;
static double *pxi, *pgn;
static double *gw;
static int np, maxp;
static int *hcnt, *hj;
static double *hxi;
static int *head, *nxt;
static int headcap = 0;
static double dt, cdamp;
static int hole_open = 0;
static double drag = 0.0;
static double Fbot = 0.0;      /* vertical force of the bottom on the discs, this step */
static double Fside = 0.0;     /* sum of the side walls' normal forces (magnitudes), this step */
static uint64_t rng_state;
static long nbuild = 0;

static inline double rnd(void)
{
    uint64_t z = (rng_state += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    z ^= z >> 31;
    return (double)(z >> 11) * (1.0 / 9007199254740992.0);
}

static void alloc_all(int n)
{
    N = n;
#define A(p) p = calloc((size_t)n, sizeof(double))
    A(x); A(y); A(vx); A(vy); A(w); A(fx); A(fy); A(tq); A(r); A(m);
    A(invm); A(invI); A(xiw); A(xb); A(yb);
#undef A
    maxp = 16 * n + 64;
    pa = calloc((size_t)maxp, sizeof(int));
    pb = calloc((size_t)maxp, sizeof(int));
    pxi = calloc((size_t)maxp, sizeof(double));
    pgn = calloc((size_t)maxp, sizeof(double));
    gw = calloc((size_t)n, sizeof(double));
    hcnt = calloc((size_t)n, sizeof(int));
    hj = calloc((size_t)n * MAXH, sizeof(int));
    hxi = calloc((size_t)n * MAXH, sizeof(double));
    nxt = calloc((size_t)n, sizeof(int));
    np = 0;
}

static void set_disc(int i, double d)
{
    r[i] = 0.5 * d;
    m[i] = d * d;
    invm[i] = 1.0 / m[i];
    invI[i] = 8.0 / (m[i] * d * d);
    gw[i] = cdamp * sqrt(m[i]);        /* wall: reduced mass is the disc's own */
}

static void set_constants(void)
{
    double le = log(REST);
    double zeta = -le / sqrt(M_PI * M_PI + le * le);   /* damping ratio for restitution REST */
    cdamp = 2.0 * sqrt(KN) * zeta;                    /* gamma_n = cdamp * sqrt(m_eff) */
    double meff = 0.5 * DMIN * DMIN;                  /* lightest pair: two discs of 0.8 */
    double w0 = sqrt(KN / meff);
    double tc = M_PI / (w0 * sqrt(1.0 - zeta * zeta));
    dt = tc / 50.0;
}

/* ---------- neighbour list (pairs within r_i + r_j + SKIN), keeps slide history ---------- */
static inline void trypair(int i, int j)
{
    double dx = x[i] - x[j], dy = y[i] - y[j];
    double rs = r[i] + r[j] + SKIN;
    if (dx * dx + dy * dy < rs * rs) {
        int a = i < j ? i : j, b = i < j ? j : i;
        if (np >= maxp) { fprintf(stderr, "pair list full\n"); exit(2); }
        pa[np] = a; pb[np] = b;
        double xi = 0.0;
        int *hh = hj + (size_t)a * MAXH;
        for (int k = 0; k < hcnt[a]; k++)
            if (hh[k] == b) { xi = hxi[(size_t)a * MAXH + k]; break; }
        pxi[np] = xi;
        pgn[np] = cdamp * sqrt(m[a] * m[b] / (m[a] + m[b]));   /* dashpot for the pair's reduced mass */
        np++;
    }
}

static void build_list(void)
{
    nbuild++;
    for (int i = 0; i < N; i++) hcnt[i] = 0;
    for (int p = 0; p < np; p++) {
        if (pxi[p] != 0.0) {
            int a = pa[p];
            if (hcnt[a] >= MAXH) { fprintf(stderr, "history full\n"); exit(2); }
            hj[(size_t)a * MAXH + hcnt[a]] = pb[p];
            hxi[(size_t)a * MAXH + hcnt[a]] = pxi[p];
            hcnt[a]++;
        }
    }
    double cs = DMAX + SKIN;
    int ncx = (int)(LX / cs);
    double csx = LX / ncx;
    double ymin = 1e300, ymax = -1e300;
    for (int i = 0; i < N; i++) { if (y[i] < ymin) ymin = y[i]; if (y[i] > ymax) ymax = y[i]; }
    ymin -= 1e-9;
    int ncy = (int)((ymax - ymin) / cs) + 1;
    if (ncx * ncy > headcap) {
        headcap = ncx * ncy + 1024;
        head = realloc(head, (size_t)headcap * sizeof(int));
    }
    for (int c = 0; c < ncx * ncy; c++) head[c] = -1;
    for (int i = 0; i < N; i++) {
        int cx = (int)(x[i] / csx); if (cx < 0) cx = 0; if (cx >= ncx) cx = ncx - 1;
        int cy = (int)((y[i] - ymin) / cs); if (cy < 0) cy = 0; if (cy >= ncy) cy = ncy - 1;
        int c = cy * ncx + cx;
        nxt[i] = head[c]; head[c] = i;
    }
    np = 0;
    for (int cy = 0; cy < ncy; cy++) {
        for (int cx = 0; cx < ncx; cx++) {
            int c = cy * ncx + cx;
            for (int i = head[c]; i >= 0; i = nxt[i]) {
                for (int j = nxt[i]; j >= 0; j = nxt[j]) trypair(i, j);
                if (cx + 1 < ncx)
                    for (int j = head[c + 1]; j >= 0; j = nxt[j]) trypair(i, j);
                if (cy + 1 < ncy) {
                    if (cx > 0)
                        for (int j = head[c + ncx - 1]; j >= 0; j = nxt[j]) trypair(i, j);
                    for (int j = head[c + ncx]; j >= 0; j = nxt[j]) trypair(i, j);
                    if (cx + 1 < ncx)
                        for (int j = head[c + ncx + 1]; j >= 0; j = nxt[j]) trypair(i, j);
                }
            }
        }
    }
    for (int i = 0; i < N; i++) { xb[i] = x[i]; yb[i] = y[i]; }
}

/* ---------- forces ---------- */
static void forces(void)
{
    for (int i = 0; i < N; i++) { fx[i] = 0.0; fy[i] = -m[i] * G; tq[i] = 0.0; }
    if (drag > 0.0)
        for (int i = 0; i < N; i++) {
            fx[i] -= drag * m[i] * vx[i];
            fy[i] -= drag * m[i] * vy[i];
            tq[i] -= drag * w[i] / invI[i];
        }
    for (int p = 0; p < np; p++) {
        int i = pa[p], j = pb[p];
        double dx = x[i] - x[j], dy = y[i] - y[j];
        double rs = r[i] + r[j];
        double d2 = dx * dx + dy * dy;
        if (d2 < rs * rs) {
            double d = sqrt(d2), inv = 1.0 / d;
            double nx = dx * inv, ny = dy * inv;        /* from j to i */
            double delta = rs - d;
            double dvx = vx[i] - vx[j], dvy = vy[i] - vy[j];
            double vn = dvx * nx + dvy * ny;            /* > 0 when separating */
            double gn = pgn[p];
            double fn = KN * delta - gn * vn;
            if (fn < 0.0) fn = 0.0;                     /* never pulls */
            /* tangent t = (-ny, nx); relative velocity of the surfaces at the contact */
            double vt = -dvx * ny + dvy * nx - (w[i] * r[i] + w[j] * r[j]);
            double xi = pxi[p] + vt * dt;
            double ft = -KT * xi - 0.5 * gn * vt;
            double lim = MU * fn;
            if (ft > lim) { ft = lim; xi = -lim / KT; }
            else if (ft < -lim) { ft = -lim; xi = lim / KT; }
            pxi[p] = xi;
            double fxx = fn * nx - ft * ny, fyy = fn * ny + ft * nx;
            fx[i] += fxx; fy[i] += fyy;
            fx[j] -= fxx; fy[j] -= fyy;
            tq[i] -= r[i] * ft;
            tq[j] -= r[j] * ft;
        } else {
            pxi[p] = 0.0;
        }
    }
    Fbot = 0.0; Fside = 0.0;
    const double xmid = 0.5 * (HOLE_L + HOLE_R);
    for (int i = 0; i < N; i++) {
        double ri = r[i];
        /* side walls: normal spring and dashpot only, no friction */
        if (x[i] < ri) {
            double gn = gw[i];
            double fn = KN * (ri - x[i]) - gn * vx[i];
            if (fn > 0.0) { fx[i] += fn; Fside += fn; }
        } else if (x[i] > LX - ri) {
            double gn = gw[i];
            double fn = KN * (ri - (LX - x[i])) + gn * vx[i];
            if (fn > 0.0) { fx[i] -= fn; Fside += fn; }
        }
        /* bottom: the line y = 0, with a gap HOLE_L..HOLE_R when open; nearest point */
        if (y[i] < ri && y[i] > -ri) {
            double px = x[i];
            if (hole_open && px > HOLE_L && px < HOLE_R) px = (px < xmid) ? HOLE_L : HOLE_R;
            double dx = x[i] - px, dy = y[i];
            double d2 = dx * dx + dy * dy;
            if (d2 < ri * ri && d2 > 0.0) {
                double d = sqrt(d2), inv = 1.0 / d;
                double nx = dx * inv, ny = dy * inv;
                double delta = ri - d;
                double vn = vx[i] * nx + vy[i] * ny;
                double gn = gw[i];
                double fn = KN * delta - gn * vn;
                if (fn < 0.0) fn = 0.0;
                double vt = -vx[i] * ny + vy[i] * nx - w[i] * ri;
                double xi = xiw[i] + vt * dt;
                double ft = -KT * xi - 0.5 * gn * vt;
                double lim = MU * fn;
                if (ft > lim) { ft = lim; xi = -lim / KT; }
                else if (ft < -lim) { ft = -lim; xi = lim / KT; }
                xiw[i] = xi;
                double fxx = fn * nx - ft * ny, fyy = fn * ny + ft * nx;
                fx[i] += fxx; fy[i] += fyy;
                tq[i] -= ri * ft;
                Fbot += fyy;
            } else {
                xiw[i] = 0.0;
            }
        } else {
            xiw[i] = 0.0;
        }
    }
}

/* ---------- one step of velocity Verlet ---------- */
static void step(void)
{
    const double h = 0.5 * dt;
    double dmax2 = 0.0;
    for (int i = 0; i < N; i++) {
        vx[i] += h * fx[i] * invm[i];
        vy[i] += h * fy[i] * invm[i];
        w[i] += h * tq[i] * invI[i];
        x[i] += dt * vx[i];
        y[i] += dt * vy[i];
        double ex = x[i] - xb[i], ey = y[i] - yb[i];
        double e2 = ex * ex + ey * ey;
        if (e2 > dmax2) dmax2 = e2;
    }
    if (dmax2 > 0.25 * SKIN * SKIN) build_list();
    forces();
    for (int i = 0; i < N; i++) {
        vx[i] += h * fx[i] * invm[i];
        vy[i] += h * fy[i] * invm[i];
        w[i] += h * tq[i] * invI[i];
    }
}

static double kinetic(void)
{
    double e = 0.0;
    for (int i = 0; i < N; i++)
        e += 0.5 * m[i] * (vx[i] * vx[i] + vy[i] * vy[i]) + 0.5 * w[i] * w[i] / invI[i];
    return e;
}

static double mean_y(void)
{
    double s = 0.0;
    for (int i = 0; i < N; i++) s += y[i];
    return s / N;
}

/* twice the mean height of the centres of discs that feel a contact force and are above the bottom */
static double mean_y_contact(void)
{
    double s = 0.0; int c = 0;
    for (int i = 0; i < N; i++)
        if ((fx[i] != 0.0 || fy[i] != -m[i] * G) && y[i] > 0.0) { s += y[i]; c++; }
    return c ? 2.0 * s / c : 0.0;
}

/* highest centre among discs that feel a contact force (others are in free flight) */
static double top_in_contact(void)
{
    double t = 0.0;
    for (int i = 0; i < N; i++)
        if ((fx[i] != 0.0 || fy[i] != -m[i] * G) && y[i] > t) t = y[i];
    return t;
}

/* ---------- checks ---------- */
static void checka(double h0, double div)
{
    alloc_all(1);
    set_constants();
    dt /= div;
    set_disc(0, 1.0);
    hole_open = 0; drag = 0.0;
    x[0] = 5.0; y[0] = r[0] + h0;
    build_list();
    forces();
    printf("check (a): disc of diameter 1 dropped from a gap of %.3f; dt = %.6e\n", h0, dt);
    printf("  nominal restitution %.3f, nominal height ratio %.4f\n", REST, REST * REST);
    double prev = h0, vprev = 0.0;
    int nb = 0;
    double vin = 0.0;
    int incontact = 0;
    for (long s = 0; s < 40000000 && nb < 8; s++) {
        double vbefore = vy[0];
        step();
        int c = (y[0] < r[0]);
        if (c && !incontact) vin = vbefore;
        if (!c && incontact) printf("    contact: speed in %.6f, speed out %.6f, ratio %.5f\n", -vin, vy[0], -vy[0] / vin);
        incontact = c;
        if (vprev > 0.0 && vy[0] <= 0.0 && !c) {
            double hh = y[0] - r[0];
            nb++;
            printf("  rebound %d: height %.6f  ratio to the one before %.5f\n", nb, hh, hh / prev);
            prev = hh;
        }
        vprev = vy[0];
    }
}

static void checkb(void)
{
    alloc_all(1);
    set_constants();
    set_disc(0, 1.0);
    hole_open = 0; drag = 0.0;
    x[0] = 5.0; y[0] = r[0] - m[0] * G / KN;
    vx[0] = 2.0; w[0] = 0.0;
    build_list();
    forces();
    printf("check (b): disc of diameter 1 sliding at speed 2, not turning; dt = %.6e\n", dt);
    double t = 0.0, tstop = -1.0;
    long ns = (long)(6.0 / dt);
    for (long s = 0; s <= ns; s++) {
        if (s % (ns / 12) == 0)
            printf("  t %.3f  x %.4f  vx %.6f  -w*r %.6f  slip %.3e  y-r %.3e\n",
                   t, x[0], vx[0], -w[0] * r[0], vx[0] + w[0] * r[0], y[0] - r[0]);
        step(); t += dt;
        if (tstop < 0.0 && fabs(vx[0] + w[0] * r[0]) < 1e-6) tstop = t;
    }
    printf("  slip first below 1e-6 at t = %.4f (expected (2/3)/mu = %.4f)\n", tstop, (2.0 / 3.0) / MU);
    printf("  final vx %.6f (expected %.6f), -w*r %.6f, ratio vx/2 = %.6f\n",
           vx[0], 4.0 / 3.0, -w[0] * r[0], vx[0] / 2.0);
}

/* two discs, no gravity, a glancing collision with spin: momentum and angular momentum must be kept */
static void checkd(void)
{
    alloc_all(2);
    set_constants();
    G = 0.0;
    set_disc(0, 0.9); set_disc(1, 1.1);
    hole_open = 0; drag = 0.0;
    x[0] = 10.0; y[0] = 20.0; vx[0] = 1.0; vy[0] = 0.3; w[0] = 3.0;
    x[1] = 11.5; y[1] = 20.6; vx[1] = -1.5; vy[1] = -0.2; w[1] = -1.0;
    build_list(); forces();
    printf("check (d): two discs (0.9 and 1.1), gravity off, glancing collision with spin\n");
    for (long s = 0; s <= 20000; s++) {
        if (s % 2500 == 0) {
            double px = 0, py = 0, L = 0, E = 0;
            for (int i = 0; i < 2; i++) {
                px += m[i] * vx[i]; py += m[i] * vy[i];
                L += m[i] * (x[i] * vy[i] - y[i] * vx[i]) + w[i] / invI[i];
                E += 0.5 * m[i] * (vx[i] * vx[i] + vy[i] * vy[i]) + 0.5 * w[i] * w[i] / invI[i];
            }
            double dx = x[0] - x[1], dy = y[0] - y[1], d = hypot(dx, dy);
            printf("  t %.4f gap %.4f  px %.12f py %.12f  L %.12f  E %.6f  w0 %.5f w1 %.5f\n",
                   s * dt, d - r[0] - r[1], px, py, L, E, w[0], w[1]);
        }
        step();
    }
}

/* ---------- a run ---------- */
static int overlaps_any(int k, double xx, double yy)
{
    for (int j = 0; j < N; j++) {
        if (j == k) continue;
        double dy = yy - y[j];
        if (dy > 1.5 || dy < -1.5) continue;
        double dx = xx - x[j];
        double rs = r[k] + r[j] + 0.02;
        if (dx * dx + dy * dy < rs * rs) return 1;
    }
    return 0;
}

static void put_back(int k)
{
    double top = top_in_contact();
    double lift = 0.0;
    for (int tries = 0;; tries++) {
        double xx = r[k] + 0.01 + rnd() * (LX - 2.0 * r[k] - 0.02);
        double yy = top + 3.0 + 2.0 * rnd() + lift;
        if (!overlaps_any(k, xx, yy)) { x[k] = xx; y[k] = yy; break; }
        if (tries % 50 == 49) lift += 1.0;
    }
    vx[k] = vy[k] = w[k] = 0.0;
    fx[k] = 0.0; fy[k] = -m[k] * G; tq[k] = 0.0;
    xiw[k] = 0.0;
    for (int p = 0; p < np; p++)
        if (pa[p] == k || pb[p] == k) pxi[p] = 0.0;
    /* the jump is far larger than the skin, so the list is rebuilt on the next step */
}

static void run(int n, uint64_t seed, int skip, int count, const char *outname)
{
    clock_t c0 = clock();
    alloc_all(n);
    set_constants();
    rng_state = seed * 0x9E3779B97F4A7C15ULL + 12345ULL;
    for (int k = 0; k < 10; k++) rnd();
    /* start: a loose grid, 33 columns, small random velocities */
    int ncol = 33;
    double sx = LX / ncol, sy = 1.25;
    double W = 0.0;
    for (int i = 0; i < N; i++) {
        set_disc(i, DMIN + (DMAX - DMIN) * rnd());
        int cx = i % ncol, cy = i / ncol;
        x[i] = (cx + 0.5) * sx + 0.004 * (rnd() - 0.5);
        y[i] = 0.7 + cy * sy + 0.02 * (rnd() - 0.5);
        vx[i] = 0.6 * (rnd() - 0.5);
        vy[i] = -0.3 * rnd();
        W += m[i] * G;
    }
    FILE *out = fopen(outname, "w");
    if (!out) { perror(outname); exit(1); }
    fprintf(out, "N %d seed %llu skip %d count %d dt %.8e weight %.6f\n",
            N, (unsigned long long)seed, skip, count, dt, W);

    /* settle with the hole shut, with a little extra drag */
    hole_open = 0; drag = 0.3;
    build_list(); forces();
    double t = 0.0;
    long s = 0;
    double ke = 1.0;
    for (;;) {
        step(); t += dt; s++;
        if (s % 2000 == 0) {
            ke = kinetic() / N;
            if (s % 40000 == 0)
                fprintf(out, "settle t %.2f ke/N %.3e 2<y> %.4f Fbot/W %.6f\n", t, ke, 2.0 * mean_y(), Fbot / W);
            if ((t > 20.0 && ke < 1e-10) || t > 400.0) break;
        }
    }
    double t_drag = t;
    double ke_drag = ke;
    /* then without drag: is it at rest, does the bottom carry the weight? */
    drag = 0.0;
    double fsum = 0.0, fmin = 1e300, fmax = -1e300, fsidesum = 0.0;
    long ns = (long)(5.0 / dt);
    for (long q = 0; q < ns; q++) {
        step(); t += dt;
        fsum += Fbot; fsidesum += Fside;
        if (Fbot < fmin) fmin = Fbot;
        if (Fbot > fmax) fmax = Fbot;
    }
    double ke_rest = kinetic() / N;
    double h_rest = 2.0 * mean_y();
    double top_rest = top_in_contact();
    double vmax = 0.0;
    for (int i = 0; i < N; i++) { double v = hypot(vx[i], vy[i]); if (v > vmax) vmax = v; }
    fprintf(out, "SETTLED drag_time %.2f ke/N_with_drag %.3e then 5.0 without drag: ke/N %.3e vmax %.3e "
                 "2<y> %.4f top_centre %.4f Fbot/W mean %.8f min %.8f max %.8f Fside_mean %.3f\n",
            t_drag, ke_drag, ke_rest, vmax, h_rest, top_rest, fsum / ns / W, fmin / W, fmax / W, fsidesum / ns);
    fflush(out);
    clock_t c1 = clock();

    /* open the hole */
    hole_open = 1;
    t = 0.0; s = 0;
    int passed = 0;
    int total = skip + count;
    double t_first = -1.0, t_last = -1.0;
    double fb = 0.0, fsd = 0.0, sink = 0.0;
    long nfb = 0;
    double hs = 0.0, tops = 0.0, hc = 0.0;
    long nh = 0;
    int nblock = 0;
    double tblock = 0.0;
    while (passed < total) {
        step(); t += dt; s++;
        if (passed >= skip) { fb += Fbot; fsd += Fside; nfb++; }
        if (passed >= skip && s % 200 == 0) { hs += 2.0 * mean_y(); tops += top_in_contact(); hc += mean_y_contact(); nh++; }
        for (int i = 0; i < N; i++) {
            if (y[i] < YOUT) {
                passed++;
                if (passed > skip) sink += -m[i] * vy[i];
                put_back(i);
                if (passed == skip) { t_first = t; tblock = t; }
                if (passed > skip && (passed - skip) % 300 == 0) {
                    nblock++;
                    fprintf(out, "block %d discs %d t %.4f rate_in_block %.4f 2<y> %.3f\n",
                            nblock, passed - skip, t, 300.0 / (t - tblock), 2.0 * mean_y());
                    fflush(out);
                    tblock = t;
                }
                if (passed == total) { t_last = t; break; }
            }
        }
    }
    clock_t c2 = clock();
    double T = t_last - t_first;
    fprintf(out, "RESULT N %d seed %llu counted %d time %.4f rate %.5f height_2meany %.4f height_2meany_incontact %.4f top_centre %.4f "
                 "Fbot_over_W %.5f one_minus_sink %.5f Fside_mean %.2f rest_height %.4f rest_Fbot_over_W %.8f "
                 "rebuilds %ld cpu_settle %.1f cpu_flow %.1f\n",
            N, (unsigned long long)seed, count, T, count / T, hs / nh, hc / nh, tops / nh,
            fb / nfb / W, 1.0 - sink / (T * W), fsd / nfb, h_rest, fsum / ns / W,
            nbuild, (double)(c1 - c0) / CLOCKS_PER_SEC, (double)(c2 - c1) / CLOCKS_PER_SEC);
    fclose(out);
}

int main(int argc, char **argv)
{
    if (argc >= 2 && !strcmp(argv[1], "checka")) { checka(argc >= 3 ? atof(argv[2]) : 1.0, argc >= 4 ? atof(argv[3]) : 1.0); return 0; }
    if (argc >= 2 && !strcmp(argv[1], "checkb")) { checkb(); return 0; }
    if (argc >= 2 && !strcmp(argv[1], "checkd")) { checkd(); return 0; }
    if (argc >= 7 && !strcmp(argv[1], "run")) {
        run(atoi(argv[2]), strtoull(argv[3], 0, 10), atoi(argv[4]), atoi(argv[5]), argv[6]);
        return 0;
    }
    fprintf(stderr, "usage: hopper checka | checkb | run N SEED SKIP COUNT OUTFILE\n");
    return 1;
}
