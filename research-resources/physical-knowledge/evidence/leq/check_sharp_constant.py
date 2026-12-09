"""Evaluate the asymptotically optimal two-mode construction for the critical
limiting relative unitary; this is not a full finite-epsilon evolution simulation."""
import json, math
from pathlib import Path
from scipy.optimize import brentq
P=Path(__file__).parent
out=[]
for m in range(4):
    alpha=1/(m+1); u=brentq(lambda u:u/math.tan(u/2)-alpha,.0001,math.pi)
    # lambda_n=n^2, C=2, maximal absolute a_p=1, E0=1.
    M=(1-math.cos(u))/u**alpha
    rows=[]
    for power in range(4,33,4):
        s=10.**(-power); n=max(2,round((u/s+1)**(1/(2*m+2)))); w=1/(n*n-1)
        dist_sq=4*w*(1-w)*math.sin(s*(n**(2*m+2)-1)/2)**2
        ratio=dist_sq/(2*M*s**alpha)
        rows.append(dict(s=s,n=n,weight=w,ratio=ratio))
    assert abs(rows[-1]['ratio']-1)<.001
    out.append(dict(m=m,alpha=alpha,u_star=u,M=M,squared_coefficient=2*M,checks=rows))
    print(m,u,M,rows[-1]['ratio'])
(P/'sharp_constant.json').write_text(json.dumps(out,indent=2)); print('ALL CONSTANT CHECKS PASSED')
