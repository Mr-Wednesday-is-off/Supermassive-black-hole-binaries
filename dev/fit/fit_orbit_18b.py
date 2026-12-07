"""Fit the lab's precessing-ellipse orbit to Dey et al. 2018, Table 3 (the 18-billion-Sun model).

Impact time = outburst start - delay + advance. Fits pericentre epoch, period, period decay,
eccentricity, semi-major axis, precession and the pericentre's angle from the node line, to the
impact times and impact distances. Result used in the lab: rms 0.026 yr, 4% in distance.
Run: python3 fit_orbit_18b.py   (numpy, scipy)
"""
import numpy as np
from scipy.optimize import least_squares
T3 = np.array([
[1886.623,0.018,0.0,3837],[1896.668,1.350,0.0,15242],[1898.610,0.013,0.0,3412],[1906.196,2.882,0.198,18384],
[1910.592,0.014,0.0,3528],[1912.978,0.478,0.104,11498],[1922.529,0.026,0.0,4267],[1923.725,0.089,0.052,6589],
[1934.335,0.072,0.0,6127],[1935.398,0.028,0.034,4431],[1945.818,0.346,0.0,10421],[1947.282,0.014,0.027,3540],
[1957.083,2.254,0.066,17313],[1959.212,0.012,0.026,3313],[1964.231,1.552,0.060,15786],[1971.126,0.015,0.028,3613],
[1972.928,0.222,0.0,8967],[1982.964,0.032,0.037,4633],[1984.119,0.049,0.0,5387],[1994.594,0.110,0.058,7079],
[1995.841,0.018,0.0,3855],[2005.743,0.631,0.130,12427],[2007.693,0.011,0.0,3259],[2015.868,2.392,0.205,17566],
[2019.569,0.011,0.0,3218],[2022.548,0.624,0.131,12386],[2031.412,0.016,0.0,3708],[2032.732,0.103,0.059,6911],
[2043.149,0.041,0.0,5051],[2044.196,0.027,0.036,4409],[2054.591,0.170,0.0,8197],[2055.945,0.012,0.028,3352]])
tout,tdel,tadv,R = T3.T
timp = tout - tdel + tadv
T0 = 2000.0
def kepE(M,e):
    E = M + e*np.sin(M)
    for _ in range(60): E = E - (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    return E
def state(t, p):
    tp, P0, Pd, e, a0, dl, w0 = p
    P = P0 + Pd*(t - T0)
    # cycles since pericentre tp: integral dt/P
    Ptp = P0 + Pd*(tp - T0)
    ncyc = np.log(P/Ptp)/Pd if abs(Pd)>1e-9 else (t-tp)/P0
    N = np.floor(ncyc); M = 2*np.pi*(ncyc - N)
    E = kepE(M, e); f = 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2), np.sqrt(1-e)*np.cos(E/2))
    F = f + 2*np.pi*N
    theta = w0 + f + dl*F
    a = a0*(P/P0)**(2/3)
    r = a*(1-e*np.cos(E))
    return theta, r, F
def crossings(p, t1=1880, t2=2060, dt=0.0005):
    t = np.arange(t1, t2, dt)
    th, r, F = state(t, p)
    s = np.sin(th)
    idx = np.where(np.sign(s[:-1]) != np.sign(s[1:]))[0]
    out=[]
    for i in idx:
        # refine linear
        x = t[i] - s[i]*(t[i+1]-t[i])/(s[i+1]-s[i])
        thx, rx, _ = state(np.array([x]), p)
        out.append((x, rx[0]))
    return np.array(out)
def resid(p):
    c = crossings(p, 1880, 2060, 0.002)
    res=[]
    for ti, Ri in zip(timp, R):
        j = np.argmin(abs(c[:,0]-ti))
        res.append((c[j,0]-ti)/0.02)
        res.append((c[j,1]-Ri)/Ri/0.02)
    return np.array(res)
p0 = [2019.5, 12.062, -0.00099, 0.70, 10800, 38.62/360, 0.0]
best=None
for w0 in np.linspace(0, 2*np.pi, 24, endpoint=False):
    for tp in [2019.0, 2019.5, 2020.0]:
        p0[0]=tp; p0[6]=w0
        try:
            r = least_squares(resid, p0, x_scale=[0.5,0.05,0.0005,0.05,500,0.01,0.3], max_nfev=200)
        except Exception as ex:
            continue
        if best is None or r.cost < best.cost: best=r
p=best.x
print('params', list(p))
c = crossings(p, 1880, 2060, 0.0005)
dts=[];dRs=[]
for ti, Ri, to in zip(timp, R, tout):
    j = np.argmin(abs(c[:,0]-ti)); dts.append(c[j,0]-ti); dRs.append(c[j,1]/Ri-1)
    print(f'{to:9.3f} imp {ti:9.3f} model {c[j,0]:9.3f} dt {c[j,0]-ti:+.3f}  R {Ri:6.0f} model {c[j,1]:6.0f}')
print('rms dt', np.sqrt(np.mean(np.square(dts))), 'max', np.max(np.abs(dts)), 'rms dR', np.sqrt(np.mean(np.square(dRs))))
np.save('pA.npy', p)
print('MODELS.A.orbit =', [float(v) for v in p])
