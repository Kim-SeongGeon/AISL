"""Offline prototype: uncertainty-normalized relation gate. NOT SlideSLAM integration."""
from dataclasses import dataclass
from math import sqrt, isfinite

@dataclass(frozen=True)
class Obj:
    xyz: tuple
    cov: tuple | None = None
    cls: str | None = None

def _length(v):
    return sqrt(sum(x*x for x in v))

def _sub(a, b):
    return tuple(x-y for x,y in zip(a,b))

def _quadratic(cov, unit):
    return sum(unit[i] * cov[i][j] * unit[j] for i in range(3) for j in range(3))

def _check(o):
    if len(o.xyz) != 3 or not all(isfinite(x) for x in o.xyz):
        raise ValueError("xyz must be a finite 3-vector")
    if o.cov is not None:
        c=o.cov
        if len(c)!=3 or any(len(row)!=3 for row in c) or any(not isfinite(x) for row in c for x in row):
            raise ValueError("covariance must be a finite 3x3 matrix")
        if any(abs(c[i][j]-c[j][i])>1e-9 for i in range(3) for j in range(3)):
            raise ValueError("covariance must be symmetric")
        if any(c[i][i]<0 for i in range(3)):
            raise ValueError("covariance diagonal must be nonnegative")
        for i,j in ((0,1),(0,2),(1,2)):
            if c[i][i]*c[j][j]-c[i][j]*c[j][i]<-1e-9:
                raise ValueError("covariance must be PSD")
        det=(c[0][0]*(c[1][1]*c[2][2]-c[1][2]*c[2][1])
             -c[0][1]*(c[1][0]*c[2][2]-c[1][2]*c[2][0])
             +c[0][2]*(c[1][0]*c[2][1]-c[1][1]*c[2][0]))
        if det<-1e-9:
            raise ValueError("covariance must be PSD")

def relation_gate(a1,a2,b1,b2,*,z_threshold=2.5,sigma_floor=0.10,fixed_tolerance=0.4):
    """Check candidate (a1->b1, a2->b2), assuming independent center errors.

    Returns: accepted, abs_distance_residual_m, standardized_residual_or_None, mode.
    If covariance is missing or degenerate, use baseline absolute tolerance.
    """
    if not (isfinite(z_threshold) and z_threshold>0
            and isfinite(sigma_floor) and sigma_floor>=0
            and isfinite(fixed_tolerance) and fixed_tolerance>=0):
        raise ValueError("invalid threshold or sigma")
    for o in (a1,a2,b1,b2):
        _check(o)
    if any(x.cls is not None and y.cls is not None and x.cls!=y.cls
           for x,y in ((a1,b1),(a2,b2))):
        return False,float('nan'),None,"class_mismatch"
    da=_sub(a1.xyz,a2.xyz)
    db=_sub(b1.xyz,b2.xyz)
    la,lb=_length(da),_length(db)
    r=abs(la-lb)
    if min(la,lb)<1e-9:
        return r<=fixed_tolerance,r,None,"degenerate_fallback"
    if any(o.cov is None for o in (a1,a2,b1,b2)):
        return r<=fixed_tolerance,r,None,"fixed_fallback"
    ua=tuple(x/la for x in da)
    ub=tuple(x/lb for x in db)
    v=(sum(_quadratic(o.cov,ua) for o in (a1,a2))
       +sum(_quadratic(o.cov,ub) for o in (b1,b2))
       +sigma_floor**2)
    if v<=0:
        return r<=fixed_tolerance,r,None,"zero_variance_fallback"
    z=r/sqrt(max(0,v))
    return z<=z_threshold,r,z,"normalized"
