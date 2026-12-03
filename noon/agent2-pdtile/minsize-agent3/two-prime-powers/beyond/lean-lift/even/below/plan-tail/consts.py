# consts.py : the small arithmetic of the text, by program (floating point; binomial ratios through lgamma).
from math import sqrt, pi, lgamma, log, exp


def lc(r):
    return lgamma(r + 1) - lgamma(r // 2 + 1) - lgamma(r - r // 2 + 1) - r * log(2)


def R(m, t):
    return exp(lc(m - t) - lc(m))


print('(1+U)*sqrt(2/pi): U = 0.2531: %.5f; U = 1/4: %.5f' % (1.2531 * sqrt(2 / pi), 1.25 * sqrt(2 / pi)))
print('sqrt(pi/2) - 1 = %.6f; room at 402: %.5f, at 602: %.5f, at 3800: %.5f' % (
    sqrt(pi / 2) - 1, exp(-lc(402)) / sqrt(402) - 1, exp(-lc(602)) / sqrt(602) - 1, exp(-lc(3800)) / sqrt(3800) - 1))
a, beta = 94136 / 2 ** 22, 344 * 344 / 2 ** 22
print('family (11,11): PP/2^22 = %.7f, b(11)^2/2^22 = %.7f, 1 - that = %.7f' % (a, beta, 1 - beta))
uinf = 0.190109116
for (m, nu, U, u) in ((402, 0.032801, 0.2531, 0.19224), (602, 0.02, 0.25, 0.190110 + 0.85 / 591), (602, 0.032801, 0.2531, 0.190110 + 0.85 / 591),
                      (3800, 0.03281, 0.2531, 0.190110 + 0.85 / 3789), (3800, 0.031934, 0.2531, 0.190110 + 0.85 / 3789),
                      (12000, 0.031934, 0.2531, 0.190110 + 0.85 / 11989)):
    cap = nu + u * R(m, 11) + (a + beta * U) * R(m, 22)
    print('cap of (11,11) at m = %d with nu = %s, U = %s, u = %.5f: %.5f (R(m,11) = %.5f, R(m,22) = %.5f)' % (m, nu, U, u, cap, R(m, 11), R(m, 22)))
print('fixed point of (11,11) at nu = 0.03281, u = 0.18: %.4f' % ((0.03281 + 0.18 + a) / (1 - beta)))
e0 = (184756 - 252 * 252) / 2 ** 20
print('(10,10): e0 = %.5f; e0*R(400,20) = %.5f (the table has E = 0.11740 at 400)' % (e0, e0 * R(400, 20)))
for r, u in ((201, 0.1941878), (401, 0.1921198), (1001, 0.1909068), (4001, 0.1903077), (10001, 0.1901885)):
    print('(U(r)/M(r) - u_inf)*r at r = %d: %.3f' % (r, (u - uinf) * r))
print('nu at which the excess at 3800 meets the room 0.25340, between the runs (0.03281: 0.25305) and (0.0336: 0.25386): %.5f' % (
    0.03281 + (0.25340 - 0.25305) / (0.25386 - 0.25305) * (0.0336 - 0.03281)))
print('differences: 0.24002 - 0.24 = %.5f; 0.2531 - 0.25305 = %.5f; 0.2531 - 0.25217 = %.5f; 0.25340 - 0.25305 = %.5f; 0.25340 - 0.25215 = %.5f; 0.253314 - 0.2531 = %.5f' % (
    0.24002 - 0.24, 0.2531 - 0.25305, 0.2531 - 0.25217, 0.25340 - 0.25305, 0.25340 - 0.25215, 0.253314 - 0.2531))
W, V, U = 0.75, 0.55, 0.2531
print('(W^2 + 2WV - V^2)/2 + U*W^2 = %.4f' % ((W * W + 2 * W * V - V * V) / 2 + U * W * W))
