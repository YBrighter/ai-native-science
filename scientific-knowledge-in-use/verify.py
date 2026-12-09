#!/usr/bin/env python3
"""Exact, offline check of the selected scientific evidence. No solver or original code execution."""
from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict, deque
import hashlib, json, zipfile

ROOT=Path(__file__).resolve().parent
N=62; W={i:(-31 if i<30 else 30) for i in range(61)}

def need(ok, msg):
    if not ok: raise ValueError(msg)

def data(z,n): return json.loads(z.read(n))
def dot(a,x): return sum((v*x[i] for i,v in a.items()),F(0))
def val(x): return dot(W,x)/93000, sum((abs(x[i+1]-x[i]) for i in range(61)),F(0))/100

def reconstruct(z):
    b=z.read('daily-observations.tsv')
    need(hashlib.sha256(b).hexdigest()=='f76fdad07dcb5059697642f4327ffb7dc9139f1702f6a03b4ad1c3dd05b71b47','public data digest')
    rows=[r.split() for r in b.decode().splitlines() if r and not r.startswith('#')]
    a={i:100*F(v)-42400 for i,(d,v,sd,n,q) in enumerate(rows) if q=='...' and F(v)>0 and int(n)>0}
    need(len(rows)==62 and len(a)==39 and min(a.values())==-84 and max(a.values())==206,'anchors')
    floor=sum(abs(a[j]-a[i]) for i,j in zip(a,list(a)[1:]))
    need(floor==1465,'floor');return a,floor

def seq(x,a,L,box,mono=False):
    need(len(x)>=62 and all(x[i]==v for i,v in a.items()),'sequence anchors')
    need(all(abs(x[i+1]-x[i])<=L for i in range(61)),'slope')
    if box:need(all(-84<=v<=206 for v in x[:62]),'box')
    if mono:need(all(x[i]<=x[i+1] for i in range(25,37)),'monotone')

def dp(a,L,box,sgn):
    # Independently compute exact integer optimum; the common-rounding proof in B-proved-baseline.md transfers it to real values.
    bounds=[]
    for i in range(N):
        lo=max(v-L*abs(i-j) for j,v in a.items()); hi=min(v+L*abs(i-j) for j,v in a.items())
        if box:lo=max(lo,-84);hi=min(hi,206)
        bounds.append((int(lo),int(hi)))
    lo,hi=bounds[0]; prev={v:sgn*W[0]*v for v in range(lo,hi+1)}
    for i,(lo,hi) in enumerate(bounds[1:],1):
        keys=sorted(prev); q=deque(); j=0; nxt={}
        for v in range(lo,hi+1):
            while j<len(keys) and keys[j]<=v+L:
                k=keys[j];j+=1
                while q and prev[q[-1]]>=prev[k]:q.pop()
                q.append(k)
            while q and q[0]<v-L:q.popleft()
            if q:nxt[v]=prev[q[0]]+sgn*W.get(i,0)*v
        prev=nxt
    return sgn*F(min(prev.values()),93000)

def check_lp(x,ineq,eq,c,dual,edual,obj,label):
    need(all(dot(a,x)<=b for a,b in ineq.values()),label+' primal inequalities')
    need(all(dot(a,x)==b for a,b in eq.values()),label+' equalities')
    acc=defaultdict(F); bd=F(0)
    for table,lam,isineq in [(ineq,dual,True),(eq,edual,False)]:
        for k,v in lam.items():
            v=F(v);need(not isineq or v<=0,label+' multiplier sign');a,b=table[k];bd+=v*b
            for i,w in a.items():acc[i]+=v*w
    need(all(acc[i]==c.get(i,0) for i in range(len(x))),label+' stationarity')
    need(dot(c,x)==bd==F(obj),label+' objective gap')

def constraints(a,L,box,mono,budget,crit,tvars):
    u={};e={}; n=123 if tvars else 62
    for i,v in a.items():e[f'anchor_{i}']=({i:1},v)
    for i in range(61):
        for s,sg in [(1,'+'),(-1,'-')]:
            u[f'slope{sg}_{i}']=({i:-s,i+1:s},L)
            if tvars:u[f't{sg}_{i}']=({i:-s,i+1:s,N+i:-1},0)
    if box:
        for i in range(N):u[f'upper_{i}']=({i:1},206);u[f'lower_{i}']=({i:-1},84)
    if mono:
        for i in range(25,37):u[f'monotone_{i}']=({i:1,i+1:-1},0)
    if budget is not None:u['TVbudget']=({i:1 for i in range(N,n)},F(budget))
    if crit:u['K_nonpositive']=(W,0)
    return u,e

def ku02(a,r,label):
    p=r['parameters']; L=p['l_cents'];box=p['box'];mono=p['mono'];budget=p['budget_cents'];crit=p['nonpositive'];mode=p['objective']; tvars=budget is not None or mode=='minTV';n=123 if tvars else 62
    u,e=constraints(a,L,box,mono,budget,crit,tvars)
    x=list(map(F,r['primal_shifted_cents_and_t']));need(len(x)==n,label+' length')
    c={i:1 for i in range(62,n)} if mode=='minTV' else {i:(1 if mode=='minD' else -1)*w for i,w in W.items()}
    check_lp(x,u,e,c,r['dual_inequality_nonzero'],r['dual_equality_nonzero'],r['objective_value'],label)
    d,t=val(x);need(d==F(r['D_ppm']) and t==F(r['TV_ppm']),label+' stated values');seq(x,a,L,box,mono)
    if crit:need(d==0 and t==F(r['objective_value'])/100,label+' threshold')
    return d,t,x

def ku01(a,p,r,label):
    L=p['L'];box=p['box'];mono=p['mono'];budget=p['T'];crit=p['mode']=='threshold';mode=p['mode']
    u={};x=list(map(F,r['z']));need(len(x)==123,label+' length')
    for i in range(61):
        for s in (1,-1):
            u[f'slope:{i}:{s}']=({i:-s,i+1:s},L);u[f'tv_epi:{i}:{s}']=({i:-s,i+1:s,62+i:-1},0)
        if mono and 25<=i<37:u[f'mono:{i}']=({i:1,i+1:-1},0)
    if budget is not None:u['TV_budget']=({i:1 for i in range(62,123)},F(budget))
    if crit:u['nonpositive_D']=(W,0)
    for i in range(62):
        if i in a:lo=hi=a[i]
        elif box:lo,hi=-84,206
        else:continue
        u[f'upper:{i}']=({i:1},hi);u[f'lower:{i}']=({i:-1},-lo)
    c={i:1 for i in range(62,123)} if crit else {i:(-1 if mode=='max' else 1)*w for i,w in W.items()}
    check_lp(x,u,{},c,r['dual'],{},r['objective'],label)
    d,t=val(x);seq(x,a,L,box,mono);need(d==F(r['D_ppm']) and t==F(r['TV_ppm']),label+' stated values')
    if crit:need(d==0 and t==F(r['objective'])/100,label+' threshold')
    return d,t,x

def hist(a,floor,r,label):
    L=r['L_cents'];box=r['box'];task=r['task'];crit=task=='critical';x=list(map(F,r['primal']));need(len(x)==123,label+' length')
    u={};du={};bds=[(a[i],a[i]) if i in a else ((-84,206) if box else (None,None)) for i in range(62)]+[(0,L)]*61
    j=0
    for i in range(61):
        for s in [-1,1]:
            k=f'diff:{i}:{s}';u[k]=({i:-s,i+1:s,62+i:-1},0);du[k]=r['ineq_dual'][j];j+=1
    k='final';u[k]=(W,0) if crit else ({i:1 for i in range(62,123)},floor);du[k]=r['ineq_dual'][j]
    need(len(r['ineq_dual'])==j+1 and len(r['lower_dual'])==len(r['upper_dual'])==123,label+' dual lengths')
    for i,(lo,hi) in enumerate(bds):
        v=F(r['lower_dual'][i]);w=F(r['upper_dual'][i]);need(v>=0 and w<=0,label+' bound signs')
        if lo is not None:u[f'lo{i}']=({i:-1},-lo);du[f'lo{i}']=-v
        else:need(v==0,label+' absent lower')
        if hi is not None:u[f'hi{i}']=({i:1},hi);du[f'hi{i}']=w
        else:need(w==0,label+' absent upper')
    c={i:1 for i in range(62,123)} if crit else {i:(-1 if task=='floor-max' else 1)*w for i,w in W.items()}
    check_lp(x,u,{},c,du,{},r['optimum'],label);d,t=val(x);seq(x,a,L,box)
    need((d==0 and t==F(r['optimum'])/100) if crit else t==floor/100,label+' stated conditions')
    return d,t,x

def main():
    with zipfile.ZipFile(ROOT/'starting-materials.zip') as zi,zipfile.ZipFile(ROOT/'observed-results.zip') as zo:
        for z in (zi,zo):need(z.testzip() is None,'CRC')
        a,floor=reconstruct(zi);b=data(zi,'B-extrema.json'); base={}
        for box in (False,True):
            br=b[f'142-{box}'];
            for side,sgn in [('min',1),('max',-1)]:
                x=[F(v)-42400 for v in br[side+'_cents']];seq(x,a,142,box);d,t=val(x);need(d==F(br[side])==dp(a,142,box,sgn),'B optimum');base[box,side]=x
        C={};K1={};K2={}
        for label,r in data(zo,'C-selected-certificates.json').items(): C[label]=hist(a,floor,r,'C:'+label)
        for label,r in data(zo,'KU01-selected-certificates.json').items(): K1[label]=ku01(a,r['scenario'],r['certificate'],'KU01:'+label)
        for label,r in data(zo,'KU02-selected-certificates.json').items(): K2[label]=ku02(a,r,'KU02:'+label)
        need(len(C)==6 and len(K1)==len(K2)==10,'selected counts')
        for k in C:need(C[k][:2]==K1[k][:2]==K2[k][:2],'historical common optimum '+k)
        for k in K1:
            # Free monotone optimization may return different witnesses/TV, so only compare objective there.
            need(K1[k][0]==K2[k][0] and (k.endswith('mono-min') or K1[k][1]==K2[k][1]),'KU common objective '+k)
        splices={}
        for box in (False,True):
            prefix='box' if box else 'no-box';old=base[box,'min'][:];old[26:37]=C[prefix+'-floor-min'][2][26:37];seq(old,a,142,box,True);d,t=val(old);need(d==K1[prefix+'-mono-min'][0]==K2[prefix+'-mono-min'][0],'C splice objective');splices[prefix]={'D_ppm':str(d),'TV_ppm':str(t)}
        expected={'no-box-threshold':'2259/125','box-threshold':'22048/1175','no-box-joint-threshold':'4487/150','box-joint-threshold':'44939/1500'}
        for k,v in expected.items():need(K1[k][1]==K2[k][1]==F(v),'threshold '+k)
        print(json.dumps({'anchors':len(a),'B_exact_extrema_checked':4,'C_certificates':len(C),'KU01_certificates':len(K1),'KU02_certificates':len(K2),'historical_shared_optima':len(C),'KU_common_optima':len(K1),'splices':splices,'thresholds_ppm':expected},indent=2))

if __name__=='__main__':main()
