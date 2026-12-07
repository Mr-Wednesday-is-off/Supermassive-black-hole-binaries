"""The ~100-million-Sun scenario: same 12.062-yr period and eccentricity, primary 1.3e8 Suns (Komossa et al. 2023),
secondary at the 18-billion model's mass ratio. Semi-major axis from Kepler, precession from the first post-Newtonian
formula. Fits only the pericentre epoch and orientation, treating each disk crossing as an outburst (no delay model),
against the 11 observed outbursts (Dey et al. 2018, Table 1, plus 2019.569). Result: rms 0.69 yr, worst 1.1 yr.
Run after fit_orbit_18b.py (it reads pA.npy for the eccentricity).
"""
import numpy as np
from scipy.optimize import least_squares
exec(open('fit_orbit_18b.py').read().split("p0 = [")[0])
pA = np.load('pA.npy')
obs = np.array([1912.980,1947.283,1957.095,1972.935,1982.964,1984.125,1995.841,2005.745,2007.6915,2015.875,2019.569])
G=6.674e-11; c=2.998e8; Ms=1.989e30; AU=1.496e11; z=0.306
m1=1.3e8; m2=m1*150.13/18348; M=m1+m2; Prest=12.062/(1+z); aB=(M*Prest**2)**(1/3); e=pA[3]
rg=G*M*Ms/c**2/AU; dlB=3*rg/(aB*(1-e*e))
print('a = %.1f AU, precession %.2f deg/orbit' % (aB, dlB*360))
def residB(q):
    tp, w0 = q
    cc = crossings([tp,12.062,0.0,e,aB,dlB,w0], 1905, 2025, 0.01)
    return np.array([cc[np.argmin(abs(cc[:,0]-o)),0]-o for o in obs])
best = None
for w0 in np.linspace(0, np.pi, 24, endpoint=False):
    for tp in [2016, 2019, 2022, 2025]:
        r = least_squares(residB, [tp, w0], max_nfev=60)
        if best is None or r.cost < best.cost: best = r
print('MODELS.B.orbit =', [float(best.x[0]), 12.062, 0, float(e), float(aB), float(dlB), float(best.x[1])])
print('rms %.2f yr, residuals' % np.sqrt(np.mean(best.fun**2)), np.round(best.fun, 2))
