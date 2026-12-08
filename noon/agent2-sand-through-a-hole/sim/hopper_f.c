/* hopper_f.c -- hopper_m.c (as sealed with sheet 9) with ONE thing added on 8 December: with sacc=TIME it adds up, from that time on, where
 * the weight is carried (the contacts' force times branch in every square of the bin, and the bottom's force along its length), in a pass
 * of its own after each step's forces, and writes PREFIX.stress and PREFIX.bottom at the end.  Nothing of it is fed back into the run.
 * What follows is hopper_m.c's own heading.
 */
/* hopper_m.c -- hopper_w.c (as sealed with sheet 8) with ONE thing added on 7 December for sheet 9: zone=3 with zmask=, five places of
 * the bin that do not overlap (1: the two wedges beside the hole under lines rising from its edges at za degrees; and, outside the wedges,
 * by the distance from the middle of the hole, 2: under zra (the hole's mouth), 4: from zra to zrb, 8: from zrb to zrc, 16: beyond zrc;
 * a wedge stops at the bottom's plane, and a contact under that plane belongs to the mouth or a ring by its distance alone),
 * the resistance to rolling acting in those whose numbers add up to zmask.  With zone=0, 1 or 2 it is hopper_w.c, step for step.
 * What follows is hopper_w.c's own heading.
 * hopper_w.c -- hopper_rr.c (as sealed with sheet 2) with TWO things added on 7 December for sheet 8: a bottom that may slope up from the
 * hole's edges to the walls (slope=), and a resistance to rolling that may act in one part of the bin only (zone=, zonein=, zr=, za=).
 * With slope=0 and zone=0 it writes the files of hopper_rr.c, byte for byte (an/checks_w.py).  What follows is hopper_rr.c's own heading.
 * hopper_rr.c -- hopper.c (as sealed with sheet 1) with ONE thing added after the score: a resistance to rolling (mur=), for grains that are
 * not round.  With mur=0 it is the sealed program, step for step.
 *
 * hopper.c -- discs running out through a hole in the flat bottom of a bin, in two dimensions (Noon, 7 December 2026).
 *
 * A soft-disc model: each disc is pushed off its neighbours by a linear spring with a dashpot along the line of centres, and across it
 * by a spring that remembers how far the two surfaces have slid, cut off at Coulomb's friction (mu times the normal force).  Discs turn.
 * Units: the mean diameter is 1, a disc of diameter 1 has mass 1, gravity is 1; so a time unit is sqrt(d/g) and a speed unit sqrt(g d).
 *
 * The bin: walls at x = 0 and x = W, a bottom at y = 0 with a hole of width D in its middle.  It is filled, left to settle with the hole
 * shut, then the hole is opened (time 0).  mode=0: discs that fall out are gone (the bin empties).  mode=1: each disc that falls out is
 * put back above the surface (the filling stays the same).
 *
 * usage: hopper key=value ...   (see the list in main; every value has a default and all are printed in the .log file)
 * It writes PREFIX.log (the settings and a summary), PREFIX.exits (one line for each disc that passed the hole: time, disc, x, speed down,
 * diameter), PREFIX.samples (at even times: what stands in the bin and the forces on bottom and walls), PREFIX.clogs (each stop), and
 * PREFIX.snap (positions, if asked).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define MAXT 12                 /* remembered sliding springs for each disc (to partners with a higher number) */
typedef struct { int i, j; double xi, th; } Pair;          /* xi: how far the surfaces have slid; th: how far the two discs have rolled on each other */

static int N; static double W = 60, D = 10, mu = 0.5, muw = 0.5, mub = -1, mur = 0, kn = 1e5, en = 0.5, poly = 0.2, lidw = 0, Tmax = 1e9, ts = 1, tclog = 20, tsettle = 60, tsnap = 0, dtfac = 50, skin = 0.3, hinj = 3, runclog = 2.0;
static int mode = 0, unclog = 0, maxclogs = 1000000000, lidfric = 0; static long maxexits = 2000000000L; static unsigned long long rng = 88172645463325252ULL;
static double *x, *y, *vx, *vy, *om, *fx, *fy, *tq, *rad, *mass, *inert, *px0, *py0, (*wxi)[5]; static int *alive, *passed;
static Pair *pairs; static int npairs, maxpairs; static int (*tabj)[MAXT]; static double (*tabxi)[MAXT], (*tabth)[MAXT], (*wth)[5]; static int *tabn;
static int *head, *next; static int ncx, ncy; static double cs, ylo = -6, yhi;
static double kt, lid_y = 1e30, lid_v = 0, lid_f = 0; static int open_ = 0, need_rebuild = 1;
static double slope = 0, tsl = 0;          /* hopper_w.c: the bottom on each side of the hole rises towards the wall at this angle (degrees); tsl is its tangent; 0 is the flat bottom of hopper_rr.c */
static int zone = 0, zonein = 1, zmask = 0; static double zr = 8, za = 30, zra = 4, zrb = 8, zrc = 20;
/* hopper_w.c: the resistance to rolling may act in ONE PART of the bin only.  zone=1: within zr of the middle of the hole; zone=2: in the two
 * corners beside the hole under lines that rise from the hole's edges at za degrees (where stiff-rolling discs' heaps stand); zonein=1: the
 * resistance acts inside that part only, zonein=0: outside it only.  A contact is in the part if its point is.  zone=0: everywhere, as in hopper_rr.c */
static inline int zoneok(double cx, double cy) {
    if (!zone) return 1;
    int in; double ax = fabs(cx - 0.5 * W);
    if (zone == 3) {          /* hopper_m.c: five places that do not overlap; zmask says in which of them the resistance acts (1: the wedges; then by the distance from the hole's middle, 2: under zra, 4: zra to zrb, 8: zrb to zrc, 16: beyond zrc) */
        double r2 = ax * ax + cy * cy; int place = (cy >= 0 && cy < (ax - 0.5 * D) * tan(za * M_PI / 180.0)) ? 1 : (r2 < zra * zra ? 2 : (r2 < zrb * zrb ? 4 : (r2 < zrc * zrc ? 8 : 16)));          /* a wedge stops at the bottom's plane: a contact under it (a disc that has passed and is not yet taken away) belongs to the mouth or a ring by its distance alone; zone=2 has no such stop, and its corners run on under the plane */
        if (zmask < 0) return place;          /* test=4 asks for the place itself */
        return (zmask & place) != 0; }
    if (zone == 1) in = ax * ax + cy * cy < zr * zr; else in = cy < (ax - 0.5 * D) * tan(za * M_PI / 180.0);
    return zonein ? in : !in; }
static double fbot = 0, fwallv = 0, fwalln = 0;           /* summed over the steps of a sampling interval: normal force on the bottom, the walls' friction upward on the grains, the walls' normal force */

static double urand(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return (rng >> 11) * (1.0 / 9007199254740992.0); }

static void rebuild(void) {
    int i, k, c;
    /* keep the sliding springs of the pairs that touch */
    for (i = 0; i < N; i++) tabn[i] = 0;
    for (k = 0; k < npairs; k++) if (pairs[k].xi != 0.0) { i = pairs[k].i; if (tabn[i] < MAXT) { tabj[i][tabn[i]] = pairs[k].j; tabxi[i][tabn[i]] = pairs[k].xi; tabth[i][tabn[i]] = pairs[k].th; tabn[i]++; } }
    for (c = 0; c < ncx * ncy; c++) head[c] = -1;
    for (i = 0; i < N; i++) { if (!alive[i]) continue; int cx = (int)(x[i] / cs), cy = (int)((y[i] - ylo) / cs); if (cx < 0) cx = 0; if (cx >= ncx) cx = ncx - 1; if (cy < 0) cy = 0; if (cy >= ncy) cy = ncy - 1;
        c = cy * ncx + cx; next[i] = head[c]; head[c] = i; px0[i] = x[i]; py0[i] = y[i]; }
    npairs = 0;
    static const int ox[5] = {0, 1, -1, 0, 1}, oy[5] = {0, 0, 1, 1, 1};
    for (int cy = 0; cy < ncy; cy++) for (int cx = 0; cx < ncx; cx++) { c = cy * ncx + cx;
        for (i = head[c]; i >= 0; i = next[i]) for (int o = 0; o < 5; o++) { int qx = cx + ox[o], qy = cy + oy[o]; if (qx < 0 || qx >= ncx || qy >= ncy) continue;
            for (int j = (o == 0 ? next[i] : head[qy * ncx + qx]); j >= 0; j = next[j]) {
                double dx = x[i] - x[j], dy = y[i] - y[j], rr = rad[i] + rad[j] + skin; if (dx * dx + dy * dy >= rr * rr) continue;
                if (npairs >= maxpairs) { fprintf(stderr, "too many pairs\n"); exit(2); }
                int a = i < j ? i : j, b = i < j ? j : i; double xi = 0, th = 0; for (k = 0; k < tabn[a]; k++) if (tabj[a][k] == b) { xi = tabxi[a][k]; th = tabth[a][k]; break; }
                pairs[npairs].i = a; pairs[npairs].j = b; pairs[npairs].xi = xi; pairs[npairs].th = th; npairs++; } } }
    need_rebuild = 0;
}

/* a disc against a fixed point p of the bin (a wall's nearest point): the same springs, the wall does not move.  w = which wall (0 left, 1 right, 2 the bottom's left part, 3 its right part) */
static inline void wallforce(int i, double px, double py, int w, double dt, double muf) {
    double dx = x[i] - px, dy = y[i] - py, d2 = dx * dx + dy * dy, r = rad[i];
    if (d2 >= r * r) { wxi[i][w] = 0; wth[i][w] = 0; return; }
    double d = sqrt(d2), nx = dx / d, ny = dy / d, del = r - d, m = mass[i], gn = -2 * log(en) * sqrt(m * kn / (M_PI * M_PI + log(en) * log(en)));
    double vn = vx[i] * nx + vy[i] * ny, fn = kn * del - gn * vn; if (fn < 0) fn = 0;
    double tx = -ny, ty = nx, vt = vx[i] * tx + vy[i] * ty - r * om[i], xi = wxi[i][w] + vt * dt, gt = 0.5 * gn, ft = -kt * xi - gt * vt; double lim = muf * fn;
    if (ft > lim) { ft = lim; xi = -(ft + gt * vt) / kt; } else if (ft < -lim) { ft = -lim; xi = -(ft + gt * vt) / kt; }
    wxi[i][w] = (muf > 0 ? xi : 0);
    fx[i] += fn * nx + ft * tx; fy[i] += fn * ny + ft * ty; tq[i] -= r * ft;
    if (zone && !zoneok(px, py)) wth[i][w] = 0; else
    if (mur > 0 && muf > 0) { double kr = kt * r * r, th = wth[i][w] + om[i] * dt, tr = -kr * th, lr = mur * r * fn; if (tr > lr) { tr = lr; th = -tr / kr; } else if (tr < -lr) { tr = -lr; th = -tr / kr; } wth[i][w] = th; tq[i] += tr; }
    if (w >= 2) fbot += fn * ny + ft * ty; else { fwallv += ft * ty; fwalln += fn; }
}

static void forces(double dt) {
    int i, k; double lnE = log(en), gfac = -2 * lnE / sqrt(M_PI * M_PI + lnE * lnE);
    for (i = 0; i < N; i++) { fx[i] = 0; fy[i] = -mass[i]; tq[i] = 0; }
    for (k = 0; k < npairs; k++) { int a = pairs[k].i, b = pairs[k].j; double dx = x[a] - x[b], dy = y[a] - y[b], rr = rad[a] + rad[b], d2 = dx * dx + dy * dy;
        if (d2 >= rr * rr || !alive[a] || !alive[b]) { pairs[k].xi = 0; pairs[k].th = 0; continue; }
        double d = sqrt(d2), nx = dx / d, ny = dy / d, del = rr - d, me = mass[a] * mass[b] / (mass[a] + mass[b]), gn = gfac * sqrt(me * kn);
        double rvx = vx[a] - vx[b], rvy = vy[a] - vy[b], vn = rvx * nx + rvy * ny, fn = kn * del - gn * vn; if (fn < 0) fn = 0;
        double tx = -ny, ty = nx, vt = rvx * tx + rvy * ty - (rad[a] * om[a] + rad[b] * om[b]), xi = pairs[k].xi + vt * dt, gt = 0.5 * gn, ft = -kt * xi - gt * vt, lim = mu * fn;
        if (ft > lim) { ft = lim; xi = -(ft + gt * vt) / kt; } else if (ft < -lim) { ft = -lim; xi = -(ft + gt * vt) / kt; }
        if (xi == 0.0) xi = 1e-300;          /* a touching pair is known by a spring that is not exactly nought */
        pairs[k].xi = xi;
        double Fx = fn * nx + ft * tx, Fy = fn * ny + ft * ty; fx[a] += Fx; fy[a] += Fy; fx[b] -= Fx; fy[b] -= Fy; tq[a] -= rad[a] * ft; tq[b] -= rad[b] * ft;
        if (zone && !zoneok(x[b] + nx * rad[b], y[b] + ny * rad[b])) pairs[k].th = 0; else
        if (mur > 0) { double re = rad[a] * rad[b] / (rad[a] + rad[b]), kr = kt * re * re, th = pairs[k].th + (om[a] - om[b]) * dt, tr = -kr * th, lr = mur * re * fn;
            if (tr > lr) { tr = lr; th = -tr / kr; } else if (tr < -lr) { tr = -lr; th = -tr / kr; } pairs[k].th = th; tq[a] += tr; tq[b] -= tr; } }
    double xl = 0.5 * (W - D), xr = 0.5 * (W + D); lid_f = 0;
    for (i = 0; i < N; i++) { if (!alive[i]) continue; double r = rad[i];
        if (x[i] < r) wallforce(i, 0, y[i], 0, dt, muw); else wxi[i][0] = 0;
        if (x[i] > W - r) wallforce(i, W, y[i], 1, dt, muw); else wxi[i][1] = 0;
        if (slope > 0) {
            double ax = xl, bx = 0, by = xl * tsl, ux = bx - ax, uy = by, q = ((x[i] - ax) * ux + y[i] * uy) / (ux * ux + uy * uy); if (q < 0) q = 0; if (q > 1) q = 1;
            double px = ax + q * ux, py = q * uy, ddx = x[i] - px, ddy = y[i] - py; if (ddx * ddx + ddy * ddy < r * r) wallforce(i, px, py, 2, dt, mub); else { wxi[i][2] = 0; wth[i][2] = 0; }
            ax = xr; bx = W; by = (W - xr) * tsl; ux = bx - ax; uy = by; q = ((x[i] - ax) * ux + y[i] * uy) / (ux * ux + uy * uy); if (q < 0) q = 0; if (q > 1) q = 1;
            px = ax + q * ux; py = q * uy; ddx = x[i] - px; ddy = y[i] - py; if (ddx * ddx + ddy * ddy < r * r) wallforce(i, px, py, 3, dt, mub); else { wxi[i][3] = 0; wth[i][3] = 0; }
            if (!open_ && y[i] < r && y[i] > -r && x[i] > xl && x[i] < xr) wallforce(i, x[i], 0, 4, dt, mub); else { wxi[i][4] = 0; wth[i][4] = 0; } }
        else if (y[i] < r && y[i] > -r) {
            if (!open_) wallforce(i, x[i], 0, 2, dt, mub);
            else { if (x[i] < xl + r) wallforce(i, x[i] < xl ? x[i] : xl, 0, 2, dt, mub); else wxi[i][2] = 0;
                   if (x[i] > xr - r) wallforce(i, x[i] > xr ? x[i] : xr, 0, 3, dt, mub); else wxi[i][3] = 0; } }
        else { wxi[i][2] = 0; wxi[i][3] = 0; }
        if (y[i] + r > lid_y) {          /* the lid: a level plate that only moves up and down; smooth unless lidfric */
            double del = y[i] + r - lid_y, gn = gfac * sqrt(mass[i] * kn), vn = -(vy[i] - lid_v), fn = kn * del - gn * vn; if (fn < 0) fn = 0; fy[i] -= fn; lid_f += fn; } }
}

#define SY 64
static int sflow = 0, nxs = 0; static long sstepsA = 0, sstepsB = 0; static double sacc = 1e30;
static double (*SA)[4], (*SB)[4], *BA, *BB;
/* hopper_f.c: WHERE THE WEIGHT IS CARRIED.  From the time sacc on, after every step's forces, a second pass goes through the contacts
 * again and works out each contact's force from the state as it stands (the springs' lengths as forces() has just left them); it changes
 * nothing.  For every contact the force times the branch (from the other disc's centre, or from the wall's point, to this disc's centre)
 * is added to the square of side one in which the contact's point lies (a wall's contact: the disc's centre): F_y * l_y (the pressure on
 * a level cut), F_x * l_x (on an upright cut), F_x * l_y (shear); and each disc's mass times v_y squared to the square of its centre.
 * A: every step; B: only the steps within a quarter of a time unit of a disc's passing the hole (the bin running, not standing under an
 * arch).  The bottom's upward force is added by the place along it.  forces() and wallforce() are hopper_m.c's, to the letter. */
static inline void sadd(double cx, double cy, double Fx, double Fy, double lx, double ly) {
    int ix = (int)floor(cx), iy = (int)floor(cy); if (ix < 0) ix = 0; if (ix >= nxs) ix = nxs - 1; if (iy < 0 || iy >= SY) return; int c = iy * nxs + ix;
    SA[c][0] += Fy * ly; SA[c][1] += Fx * lx; SA[c][2] += Fx * ly; if (sflow) { SB[c][0] += Fy * ly; SB[c][1] += Fx * lx; SB[c][2] += Fx * ly; } }
static void swall(int i, double px, double py, int w, double muf) {          /* one wall contact, as wallforce() has it, with the spring as it now is */
    double dx = x[i] - px, dy = y[i] - py, d2 = dx * dx + dy * dy, r = rad[i]; if (d2 >= r * r) return;
    double d = sqrt(d2), nx = dx / d, ny = dy / d, del = r - d, m = mass[i], gn = -2 * log(en) * sqrt(m * kn / (M_PI * M_PI + log(en) * log(en)));
    double vn = vx[i] * nx + vy[i] * ny, fn = kn * del - gn * vn; if (fn < 0) fn = 0;
    double tx = -ny, ty = nx, vt = vx[i] * tx + vy[i] * ty - r * om[i], gt = 0.5 * gn, ft = -kt * wxi[i][w] - gt * vt, lim = muf * fn; if (ft > lim) ft = lim; else if (ft < -lim) ft = -lim;
    double FX = fn * nx + ft * tx, FY = fn * ny + ft * ty; sadd(x[i], y[i] < 0 ? 0 : y[i], FX, FY, dx, dy);
    if (w >= 2) { int ib = (int)floor(px); if (ib < 0) ib = 0; if (ib >= nxs) ib = nxs - 1; BA[ib] += FY; if (sflow) BB[ib] += FY; } }
static void stress_pass(int open_) {
    double lnE = log(en), gfac = -2 * lnE / sqrt(M_PI * M_PI + lnE * lnE), xl = 0.5 * (W - D), xr = 0.5 * (W + D);
    for (int k = 0; k < npairs; k++) { int a = pairs[k].i, b = pairs[k].j; double dx = x[a] - x[b], dy = y[a] - y[b], rr = rad[a] + rad[b], d2 = dx * dx + dy * dy;
        if (d2 >= rr * rr || !alive[a] || !alive[b]) continue;
        double d = sqrt(d2), nx = dx / d, ny = dy / d, del = rr - d, me = mass[a] * mass[b] / (mass[a] + mass[b]), gn = gfac * sqrt(me * kn);
        double rvx = vx[a] - vx[b], rvy = vy[a] - vy[b], vn = rvx * nx + rvy * ny, fn = kn * del - gn * vn; if (fn < 0) fn = 0;
        double tx = -ny, ty = nx, vt = rvx * tx + rvy * ty - (rad[a] * om[a] + rad[b] * om[b]), gt = 0.5 * gn, ft = -kt * pairs[k].xi - gt * vt, lim = mu * fn; if (ft > lim) ft = lim; else if (ft < -lim) ft = -lim;
        sadd(x[b] + nx * rad[b], y[b] + ny * rad[b], fn * nx + ft * tx, fn * ny + ft * ty, dx, dy); }
    for (int i = 0; i < N; i++) { if (!alive[i]) continue; double r = rad[i];
        if (x[i] < r) swall(i, 0, y[i], 0, muw);
        if (x[i] > W - r) swall(i, W, y[i], 1, muw);
        if (slope > 0) {
            double ax = xl, bx = 0, by = xl * tsl, ux = bx - ax, uy = by, q = ((x[i] - ax) * ux + y[i] * uy) / (ux * ux + uy * uy); if (q < 0) q = 0; if (q > 1) q = 1; swall(i, ax + q * ux, q * uy, 2, mub);
            ax = xr; bx = W; by = (W - xr) * tsl; ux = bx - ax; uy = by; q = ((x[i] - ax) * ux + y[i] * uy) / (ux * ux + uy * uy); if (q < 0) q = 0; if (q > 1) q = 1; swall(i, ax + q * ux, q * uy, 3, mub);
            if (!open_ && y[i] < r && y[i] > -r && x[i] > xl && x[i] < xr) swall(i, x[i], 0, 4, mub); }
        else if (y[i] < r && y[i] > -r) {
            if (!open_) swall(i, x[i], 0, 2, mub);
            else { if (x[i] < xl + r) swall(i, x[i] < xl ? x[i] : xl, 0, 2, mub); if (x[i] > xr - r) swall(i, x[i] > xr ? x[i] : xr, 0, 3, mub); } }
        if (y[i] >= 0 && y[i] < SY) { int c = (int)floor(y[i]) * nxs + (x[i] < 0 ? 0 : x[i] >= nxs ? nxs - 1 : (int)floor(x[i])); SA[c][3] += mass[i] * vy[i] * vy[i]; if (sflow) SB[c][3] += mass[i] * vy[i] * vy[i]; } }
    sstepsA++; if (sflow) sstepsB++; }

static double surface(void) {          /* how high the filling stands: twice the mean height of the discs in the bin (a level filling of even density) */
    double s = 0; int n = 0; for (int i = 0; i < N; i++) if (alive[i] && y[i] > 0) { s += y[i]; n++; } return n ? 2 * s / n : 0; }

static int place_above(int i, double ybase) {          /* put disc i back above the surface, where it touches nothing */
    for (int tr = 0; tr < 400; tr++) { double X = rad[i] + urand() * (W - 2 * rad[i]), Y = ybase + hinj + urand() * (4.0 + tr * 0.05); int ok = 1;
        for (int j = 0; j < N && ok; j++) if (j != i && alive[j] && y[j] > Y - 1.5) { double dx = x[j] - X, dy = y[j] - Y, rr = rad[i] + rad[j] + 0.02; if (dx * dx + dy * dy < rr * rr) ok = 0; }
        if (ok && Y + rad[i] < lid_y) { x[i] = X; y[i] = Y; vx[i] = 0; vy[i] = 0; om[i] = 0; for (int w = 0; w < 5; w++) { wxi[i][w] = 0; wth[i][w] = 0; } passed[i] = 0; need_rebuild = 1; return 1; } }
    return 0;
}

int main(int argc, char **argv) {
    char prefix[400] = "run"; int Nask = 2000, test = 0; unsigned long long seed = 1; double tsettle2 = 20, v0 = 1, h0 = 5;
    for (int a = 1; a < argc; a++) { char *e = strchr(argv[a], '='); if (!e) { fprintf(stderr, "what is %s?\n", argv[a]); return 1; } *e = 0; char *k = argv[a], *v = e + 1;
        if (!strcmp(k, "N")) Nask = atoi(v); else if (!strcmp(k, "W")) W = atof(v); else if (!strcmp(k, "D")) D = atof(v); else if (!strcmp(k, "mu")) mu = atof(v); else if (!strcmp(k, "muw")) muw = atof(v); else if (!strcmp(k, "mub")) mub = atof(v); else if (!strcmp(k, "mur")) mur = atof(v);
        else if (!strcmp(k, "kn")) kn = atof(v); else if (!strcmp(k, "en")) en = atof(v); else if (!strcmp(k, "poly")) poly = atof(v); else if (!strcmp(k, "lid")) lidw = atof(v); else if (!strcmp(k, "T")) Tmax = atof(v);
        else if (!strcmp(k, "ts")) ts = atof(v); else if (!strcmp(k, "tclog")) tclog = atof(v); else if (!strcmp(k, "tsettle")) tsettle = atof(v); else if (!strcmp(k, "tsettle2")) tsettle2 = atof(v); else if (!strcmp(k, "tsnap")) tsnap = atof(v);
        else if (!strcmp(k, "dtfac")) dtfac = atof(v); else if (!strcmp(k, "mode")) mode = atoi(v); else if (!strcmp(k, "unclog")) unclog = atoi(v); else if (!strcmp(k, "maxclogs")) maxclogs = atoi(v); else if (!strcmp(k, "maxexits")) maxexits = atol(v);
        else if (!strcmp(k, "seed")) seed = strtoull(v, 0, 10); else if (!strcmp(k, "out")) strncpy(prefix, v, 399); else if (!strcmp(k, "hinj")) hinj = atof(v); else if (!strcmp(k, "runclog")) runclog = atof(v); else if (!strcmp(k, "lidfric")) lidfric = atoi(v); else if (!strcmp(k, "slope")) slope = atof(v); else if (!strcmp(k, "zone")) zone = atoi(v); else if (!strcmp(k, "zonein")) zonein = atoi(v); else if (!strcmp(k, "zmask")) zmask = atoi(v); else if (!strcmp(k, "zra")) zra = atof(v); else if (!strcmp(k, "sacc")) sacc = atof(v); else if (!strcmp(k, "zrb")) zrb = atof(v); else if (!strcmp(k, "zrc")) zrc = atof(v); else if (!strcmp(k, "zr")) zr = atof(v); else if (!strcmp(k, "za")) za = atof(v); else if (!strcmp(k, "test")) test = atoi(v); else if (!strcmp(k, "v0")) v0 = atof(v); else if (!strcmp(k, "h0")) h0 = atof(v);
        else { fprintf(stderr, "what is %s?\n", k); return 1; } }
    if (mub < 0) mub = muw;          /* the bottom is as rough as the walls unless told otherwise */
    N = Nask; rng ^= seed * 0x9E3779B97F4A7C15ULL; for (int q = 0; q < 20; q++) urand();
    kt = 2.0 / 7.0 * kn; tsl = tan(slope * M_PI / 180.0);
    nxs = (int)ceil(W); SA = calloc((size_t)nxs * SY, sizeof *SA); SB = calloc((size_t)nxs * SY, sizeof *SB); BA = calloc((size_t)nxs, sizeof *BA); BB = calloc((size_t)nxs, sizeof *BB);
    if (test == 4) { zone = 3; zmask = -1; for (double cy = -4.25; cy < 30; cy += 0.5) for (double cx = 0.25; cx < W; cx += 0.5) printf("%.2f %.2f %d\n", cx, cy, zoneok(cx, cy)); return 0; }          /* the place of every point of a grid, for a check of the five places against their description */
    x = calloc(N, 8); y = calloc(N, 8); vx = calloc(N, 8); vy = calloc(N, 8); om = calloc(N, 8); fx = calloc(N, 8); fy = calloc(N, 8); tq = calloc(N, 8); rad = calloc(N, 8); mass = calloc(N, 8); inert = calloc(N, 8); px0 = calloc(N, 8); py0 = calloc(N, 8);
    wxi = calloc(N, sizeof *wxi); wth = calloc(N, sizeof *wth); tabth = calloc(N, sizeof *tabth); alive = calloc(N, sizeof(int)); passed = calloc(N, sizeof(int)); maxpairs = 12 * N + 100; pairs = calloc(maxpairs, sizeof(Pair)); tabj = calloc(N, sizeof *tabj); tabxi = calloc(N, sizeof *tabxi); tabn = calloc(N, sizeof(int)); next = calloc(N, sizeof(int));
    /* the filling: a loose lattice from the bottom up, jittered */
    double sp = 1.0 + poly + 0.06; int per = (int)((W - 0.2) / sp); if (per < 1) { fprintf(stderr, "the bin is too narrow\n"); return 1; } double x_off = 0.5 * (W - per * sp) + 0.5 * sp;
    for (int i = 0; i < N; i++) { double s = 1.0 + poly * (2 * urand() - 1); rad[i] = 0.5 * s; mass[i] = s * s; inert[i] = mass[i] * s * s / 8.0; int row = i / per, col = i % per;
        x[i] = x_off + col * sp + 0.02 * (urand() - 0.5); y[i] = 0.5 * sp + row * sp + 0.02 * (urand() - 0.5);
        if (slope > 0) { double xl0 = 0.5 * (W - D), xr0 = 0.5 * (W + D), dd = x[i] < xl0 ? xl0 - x[i] : x[i] > xr0 ? x[i] - xr0 : 0; y[i] += dd * tsl + 0.5 * sp * (sqrt(1 + tsl * tsl) - 1) + 0.1; }          /* each column of the lattice stands on the slope under it */ vx[i] = 0.3 * (urand() - 0.5); vy[i] = 0.3 * (urand() - 0.5); alive[i] = 1; }
    if (test) { rad[0] = 0.5; mass[0] = 1; inert[0] = 1.0 / 8; x[0] = 0.5 * W; vx[0] = vy[0] = 0; if (test == 1) y[0] = h0; else if (test == 3) { double c = cos(slope * M_PI / 180.0), sn = sin(slope * M_PI / 180.0), xa = 0.5 * (W - D) - h0 * c; x[0] = xa + (0.5 - 1.0 / kn) * sn; y[0] = h0 * sn + (0.5 - 1.0 / kn) * c; } else { y[0] = 0.5 - 1.0 / kn; vx[0] = v0; } }          /* test 3: one disc set down on the left slope, h0 along it from the hole's edge, at rest */
    yhi = (N / per + 2) * sp + 30 + hinj + (test ? h0 : 0) + 0.5 * W * tsl; cs = 1.0 + poly + skin; ncx = (int)(W / cs); if (ncx < 1) ncx = 1; ncy = (int)((yhi - ylo) / cs) + 1; cs = W / ncx > cs ? W / ncx : cs; ncx = (int)ceil(W / cs); head = calloc((size_t)ncx * ncy, sizeof(int));
    double smin = 1.0 - poly, mmin = smin * smin, lnE = log(en), wc = sqrt(kn / (0.5 * mmin)) * sqrt(1 - lnE * lnE / (M_PI * M_PI + lnE * lnE)), tc = M_PI / wc, dt = tc / dtfac;
    char name[500]; snprintf(name, 500, "%s.log", prefix); FILE *flog = fopen(name, "w"); snprintf(name, 500, "%s.exits", prefix); FILE *fex = fopen(name, "w"); snprintf(name, 500, "%s.samples", prefix); FILE *fsa = fopen(name, "w");
    snprintf(name, 500, "%s.clogs", prefix); FILE *fcl = fopen(name, "w"); FILE *fsn = 0; if (tsnap > 0) { snprintf(name, 500, "%s.snap", prefix); fsn = fopen(name, "w"); }
    if (!flog || !fex || !fsa || !fcl) { fprintf(stderr, "cannot write %s.*\n", prefix); return 1; }
    if (slope > 0) fprintf(flog, "slope=%g ", slope);
    if (zone == 3) fprintf(flog, "zone=3 zmask=%d za=%g zra=%g zrb=%g zrc=%g ", zmask, za, zra, zrb, zrc); else
    if (zone) fprintf(flog, "zone=%d zonein=%d zr=%g za=%g ", zone, zonein, zr, za);
    fprintf(flog, "N=%d W=%g D=%g mu=%g muw=%g mub=%g mur=%g kn=%g en=%g poly=%g lid=%g lidfric=%d mode=%d unclog=%d T=%g ts=%g tclog=%g tsettle=%g tsettle2=%g dtfac=%g seed=%llu hinj=%g runclog=%g\ncontact time %.6g, step %.6g\n", N, W, D, mu, muw, mub, mur, kn, en, poly, lidw, lidfric, mode, unclog, Tmax, ts, tclog, tsettle, tsettle2, dtfac, seed, hinj, runclog, tc, dt);
    fprintf(fsa, "# t  discs_in_bin  surface  top  bottom_force  walls_friction_up  walls_normal  weight_in_bin  kinetic_per_disc  lid_height  exits_so_far\n"); fprintf(fex, "# t  disc  x  speed_down  diameter\n"); fprintf(fcl, "# t_of_last_exit  exits_since_the_stop_before  discs_in_bin  discs_taken_from_the_arch\n");
    double t = -(tsettle + (lidw > 0 ? tsettle2 : 0)), tnext = 0, tsnapnext = 0, tlast = 0; long nexit = 0, nsince = 0, nsteps = 0; int nclog = 0, lid_on = 0; double lid_m = lidw > 0 ? lidw : 1;
    FILE *ftr = 0; if (test) { snprintf(name, 500, "%s.track", prefix); ftr = fopen(name, "w"); fprintf(ftr, "# t x y vx vy turning*radius\n"); } double ttr = t;
    fflush(flog); rebuild(); forces(dt); double ybase = 0; long nsamp = 0; int stop = 0;
    while (!stop) {
        /* a step (velocity Verlet with the dashpots at the half step) */
        double maxd2 = 0;
        for (int i = 0; i < N; i++) { if (!alive[i]) continue; vx[i] += 0.5 * dt * fx[i] / mass[i]; vy[i] += 0.5 * dt * fy[i] / mass[i]; om[i] += 0.5 * dt * tq[i] / inert[i]; x[i] += dt * vx[i]; y[i] += dt * vy[i];
            double ddx = x[i] - px0[i], ddy = y[i] - py0[i], d2 = ddx * ddx + ddy * ddy; if (d2 > maxd2) maxd2 = d2; }
        if (lid_on) { lid_v += 0.5 * dt * (lid_f - lid_m) / lid_m; lid_y += dt * lid_v; }
        if (maxd2 > 0.25 * skin * skin || need_rebuild) rebuild();
        forces(dt);
        if (t >= sacc) { sflow = (t - tlast < 0.25); stress_pass(open_); }
        for (int i = 0; i < N; i++) { if (!alive[i]) continue; vx[i] += 0.5 * dt * fx[i] / mass[i]; vy[i] += 0.5 * dt * fy[i] / mass[i]; om[i] += 0.5 * dt * tq[i] / inert[i]; }
        if (lid_on) lid_v += 0.5 * dt * (lid_f - lid_m) / lid_m;
        if (!open_ && !test && t < -5) { double c = 1 - 0.5 * dt; for (int i = 0; i < N; i++) { vx[i] *= c; vy[i] *= c; om[i] *= c; } }
        t += dt; nsteps++; nsamp++;
        if (ftr && t >= ttr) { fprintf(ftr, "%.5f %.6f %.6f %.6f %.6f %.6f\n", t, x[0], y[0], vx[0], vy[0], om[0] * rad[0]); ttr += ts; }
        if (!open_) {
            if (lidw > 0 && !lid_on && t >= -tsettle2) { double top = 0; for (int i = 0; i < N; i++) if (y[i] + rad[i] > top) top = y[i] + rad[i]; lid_y = top + 0.01; lid_v = 0; lid_on = 1; }
            if (t >= 0) { open_ = 1; t = 0; tnext = 0; tlast = 0; fbot = fwallv = fwalln = 0; nsamp = 0; ybase = surface(); for (int i = 0; i < N; i++) for (int w = 2; w < 4; w++) wxi[i][w] = 0; }
            else continue; }
        /* discs through the hole */
        for (int i = 0; i < N; i++) { if (!alive[i]) continue;
            if (!passed[i] && y[i] < 0) { passed[i] = 1; nexit++; nsince++; tlast = t; fprintf(fex, "%.5f %d %.4f %.4f %.4f\n", t, i, x[i], -vy[i], 2 * rad[i]); }
            if (y[i] < -4) { if (mode == 1) { if (!place_above(i, ybase)) { fprintf(flog, "no room above the surface at t=%.3f\n", t); stop = 1; } } else { alive[i] = 0; need_rebuild = 1; } } }
        if (t >= tnext) { int nin = 0; double top = 0, ke = 0, wt = 0; for (int i = 0; i < N; i++) if (alive[i] && y[i] > 0) { nin++; wt += mass[i]; if (y[i] + rad[i] > top && y[i] < ybase + hinj) top = y[i] + rad[i]; ke += 0.5 * mass[i] * (vx[i] * vx[i] + vy[i] * vy[i]) + 0.5 * inert[i] * om[i] * om[i]; }
            double q = nsamp > 0 ? 1.0 / nsamp : 0; fprintf(fsa, "%.4f %d %.4f %.4f %.5g %.5g %.5g %.5g %.4g %.4f %ld\n", t, nin, surface(), top, fbot * q, fwallv * q, fwalln * q, wt, nin ? ke / nin : 0, lid_on ? lid_y : 0, nexit);
            fbot = fwallv = fwalln = 0; nsamp = 0; tnext += ts; fflush(fsa); if (nin == 0) stop = 1; }
        if (fsn && t >= tsnapnext) { int na = 0; for (int i = 0; i < N; i++) na += alive[i]; fprintf(fsn, "# t=%.4f n=%d\n", t, na); for (int i = 0; i < N; i++) if (alive[i]) fprintf(fsn, "%d %.4f %.4f %.4f %.3f %.3f\n", i, x[i], y[i], 2 * rad[i], vx[i], vy[i]); tsnapnext += tsnap; }
        if (t - tlast > tclog) {          /* nothing has passed for tclog: the flow has stopped */
            int nin = 0, taken = 0; for (int i = 0; i < N; i++) if (alive[i] && y[i] > 0) nin++;
            if (unclog && nin > 0) for (int tr = 0; tr < 4 && taken == 0; tr++) {          /* take away the discs within D/2 + runclog of the hole's middle; if there are none, look one disc further, up to three times */
                double R = 0.5 * D + runclog + tr; for (int i = 0; i < N; i++) if (alive[i] && y[i] >= -1 && (x[i] - 0.5 * W) * (x[i] - 0.5 * W) + y[i] * y[i] < R * R) { taken++; if (mode == 1) { if (!place_above(i, ybase)) stop = 1; } else { alive[i] = 0; need_rebuild = 1; } } }
            fprintf(fcl, "%.4f %ld %d %d\n", tlast, nsince, nin, taken); fflush(fcl); nclog++; nsince = 0; tlast = t; if (!unclog || nclog >= maxclogs || nin == 0 || taken == 0) stop = 1; }
        if (t >= Tmax || nexit >= maxexits) stop = 1;
    }
    int nin = 0; for (int i = 0; i < N; i++) if (alive[i] && y[i] > 0) nin++;
    fprintf(flog, "ended at t=%.4f after %ld steps: %ld discs passed the hole, %d stops, %d discs left in the bin\n", t, nsteps, nexit, nclog, nin);
    if (sacc < 1e29) { snprintf(name, 500, "%s.stress", prefix); FILE *fs = fopen(name, "w");
        fprintf(fs, "# steps counted: every step %ld, steps with the bin running %ld; then for each square: x y | every step: p_yy p_xx p_xy kinetic_yy | bin running: the same four\n", sstepsA, sstepsB);
        for (int iy = 0; iy < SY; iy++) for (int ix = 0; ix < nxs; ix++) { int c = iy * nxs + ix; double a = sstepsA > 0 ? 1.0 / sstepsA : 0, b = sstepsB > 0 ? 1.0 / sstepsB : 0;
            fprintf(fs, "%d %d %.5f %.5f %.5f %.5f %.5f %.5f %.5f %.5f\n", ix, iy, SA[c][0] * a, SA[c][1] * a, SA[c][2] * a, SA[c][3] * a, SB[c][0] * b, SB[c][1] * b, SB[c][2] * b, SB[c][3] * b); }
        fclose(fs); snprintf(name, 500, "%s.bottom", prefix); fs = fopen(name, "w"); fprintf(fs, "# the bottom's upward force on the discs, by the place along it (squares of one): x | every step | bin running\n");
        for (int ix = 0; ix < nxs; ix++) { fprintf(fs, "%d %.5f %.5f\n", ix, sstepsA > 0 ? BA[ix] / sstepsA : 0, sstepsB > 0 ? BB[ix] / sstepsB : 0); }
        fclose(fs); }
    fclose(flog); fclose(fex); fclose(fsa); fclose(fcl); if (fsn) fclose(fsn); if (ftr) fclose(ftr); return 0;
}
