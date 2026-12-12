// nbg.c: nb.c of the Neptune study (12 December 2026) with ONE change: in mode "lon" the watched planet's longitude is taken
// as seen from a point given for each time by its place (x, y) about body 0, the Earth's; with (0, 0) it is nb.c's own
// longitude about the Sun, bit for bit. The extra body's longitude stays the one about body 0.
// nb.c: a small N-body integrator for point masses under Newton's gravity.
// Sixth-order symplectic steps (Yoshida 1990, solution A, built from drift-kick-drift steps).
// Units: au, days; GM in au^3/day^2.
//
// usage: nb BASE TIMES MODE H < trials > binary
//   BASE   text: first line t0 (a Julian date); then one line per body "GM x y z vx vy vz"; body 0 is the Sun,
//          body IU (given by the environment variable IU, default 3) is the planet watched.
//   TIMES  text: one line a time, in any order: the Julian date, and the Earth's x and y about body 0 (au).
//   MODE   "lon":   for each trial and each time, two doubles: the watched planet's heliocentric ecliptic
//                   longitude (radians) and the extra body's.
//          "state": for each trial and each time, 6 doubles for every body (the extra body last).
//   H      step in days.
//   trials on standard input, one a line: "GM x y z vx vy vz" of one extra body, relative to body 0 at t0.
//          A body of GM 0 pulls nothing and is only carried along.
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MAXB 12
#define MAXT 16384
static int nb; static double GM[MAXB];
typedef struct { double x[MAXB][3], v[MAXB][3]; } st;
static void acc(const st *s, double a[MAXB][3]) {
  for (int i = 0; i < nb; i++) a[i][0] = a[i][1] = a[i][2] = 0;
  for (int i = 0; i < nb; i++) for (int j = i+1; j < nb; j++) {
    double d[3], r2 = 0;
    for (int k = 0; k < 3; k++) { d[k] = s->x[j][k]-s->x[i][k]; r2 += d[k]*d[k]; }
    double inv = 1.0/(r2*sqrt(r2));
    for (int k = 0; k < 3; k++) { a[i][k] += GM[j]*inv*d[k]; a[j][k] -= GM[i]*inv*d[k]; }
  }
}
static void s2(st *s, double h) {
  double a[MAXB][3];
  for (int i = 0; i < nb; i++) for (int k = 0; k < 3; k++) s->x[i][k] += 0.5*h*s->v[i][k];
  acc(s, a);
  for (int i = 0; i < nb; i++) for (int k = 0; k < 3; k++) { s->v[i][k] += h*a[i][k]; s->x[i][k] += 0.5*h*s->v[i][k]; }
}
static const double W1 = -1.17767998417887, W2 = 0.235573213359357, W3 = 0.784513610477560;
static void s6(st *s, double h) {
  double w0 = 1 - 2*(W1+W2+W3);
  s2(s, W3*h); s2(s, W2*h); s2(s, W1*h); s2(s, w0*h); s2(s, W1*h); s2(s, W2*h); s2(s, W3*h);
}
static int cmpd(const void *a, const void *b, void *arg) { const double *tt = arg; double x = tt[*(const int*)a], y = tt[*(const int*)b]; return (x > y) - (x < y); }
// The core: one trial. gm0, st0 (n0 x 6): the bodies at t0. trial: "GM x y z vx vy vz" of the extra body, relative
// to body 0. out: nt x 2 doubles (mode 0, longitudes of body iu and of the extra body about body 0) or
// nt x 6(n0+1) doubles (mode 1, the states).
void integrate(int n0, const double *gm0, const double *st0, double t0, int nt, const double *tt, const double *earth, const double *trial,
               double H, int iu, int statemode, double *out) {          // earth: nt x 2
  int ord[MAXT]; for (int i = 0; i < nt; i++) ord[i] = i;
  qsort_r(ord, nt, sizeof(int), cmpd, (void*)tt);
  st s0; nb = n0 + 1; int per = statemode ? 6*nb : 2; H = fabs(H);
  for (int i = 0; i < n0; i++) { GM[i] = gm0[i]; for (int k = 0; k < 3; k++) { s0.x[i][k] = st0[6*i+k]; s0.v[i][k] = st0[6*i+3+k]; } }
  GM[n0] = trial[0]; for (int k = 0; k < 3; k++) { s0.x[n0][k] = s0.x[0][k] + trial[1+k]; s0.v[n0][k] = s0.v[0][k] + trial[4+k]; }
  for (int dir = +1; dir >= -1; dir -= 2) {
    st s = s0; double t = t0, h = dir*H;
    for (int q = 0; q < nt; q++) {
      int idx = dir > 0 ? ord[q] : ord[nt-1-q]; double T = tt[idx];
      if (dir > 0 ? T < t0 : T >= t0) continue;
      while (fabs(T - t) >= H) { s6(&s, h); t += h; }
      st p = s; if (T != t) s6(&p, T - t);
      double *o = out + (size_t)idx*per;
      if (statemode) { for (int i = 0; i < nb; i++) for (int k = 0; k < 3; k++) { o[6*i+k] = p.x[i][k]; o[6*i+3+k] = p.v[i][k]; } }
      else { o[0] = atan2(p.x[iu][1]-p.x[0][1]-earth[2*idx+1], p.x[iu][0]-p.x[0][0]-earth[2*idx]); o[1] = atan2(p.x[n0][1]-p.x[0][1], p.x[n0][0]-p.x[0][0]); }
    }
  }
}
#ifndef LIB
int main(int argc, char **argv) {
  if (argc < 5) { fprintf(stderr, "usage: nb BASE TIMES MODE H < trials > binary\n"); return 2; }
  int iu = getenv("IU") ? atoi(getenv("IU")) : 3;
  FILE *f = fopen(argv[1], "r"); if (!f) { perror(argv[1]); return 2; }
  static double tt[MAXT], earth[2*MAXT]; int nt = 0;
  double t0, st0[MAXB*6]; int n0 = 0; double gm0[MAXB];
  if (fscanf(f, "%lf", &t0) != 1) return 2;
  while (n0 < MAXB-1 && fscanf(f, "%lf %lf %lf %lf %lf %lf %lf", &gm0[n0], &st0[6*n0], &st0[6*n0+1], &st0[6*n0+2],
         &st0[6*n0+3], &st0[6*n0+4], &st0[6*n0+5]) == 7) n0++;
  fclose(f);
  f = fopen(argv[2], "r"); if (!f) { perror(argv[2]); return 2; }
  while (nt < MAXT && fscanf(f, "%lf %lf %lf", &tt[nt], &earth[2*nt], &earth[2*nt+1]) == 3) nt++;
  fclose(f);
  int statemode = !strcmp(argv[3], "state"); double H = atof(argv[4]);
  int per = statemode ? 6*(n0+1) : 2;
  double *out = malloc(sizeof(double)*nt*per), e[7];
  while (scanf("%lf %lf %lf %lf %lf %lf %lf", &e[0], &e[1], &e[2], &e[3], &e[4], &e[5], &e[6]) == 7) {
    integrate(n0, gm0, st0, t0, nt, tt, earth, e, H, iu, statemode, out);
    fwrite(out, sizeof(double), (size_t)nt*per, stdout);
  }
  return 0;
}
#endif
