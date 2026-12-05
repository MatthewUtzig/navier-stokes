"""Whole-period conditional covariance barriers in a fixed rational metric."""
from fractions import Fraction as F
from math import factorial
from dss_forward_ode_box import enclose, rat, iv, matrix3, outward, require
from dss_forward_monodromy_gramian import (
    SCHEMA as GRAMIAN_SCHEMA, verify, robust_psd, _psd, _pd,
    _iadd, _iscale, _affine_box, _matrix,
)

SCHEMA="navier_stokes.dss_periodic_covariance_barriers.v1"
N=3
ZERO=F(0)
MAX_EXP_ARGUMENT=F(16)
EXP_ORDER=24


def exp_box(x):
    """Rational enclosure of exp(x), via positive series and reciprocal."""
    require(abs(x)<=MAX_EXP_ARGUMENT,"exponential_argument_budget")
    z=abs(x)
    p=EXP_ORDER
    s=sum((z**k/factorial(k) for k in range(p+1)),ZERO)
    tail=z**(p+1)/factorial(p+1)/(1-z/(p+2))
    return (1/(s+tail),1/s) if x<0 else (s,s+tail)


def step(x,b,f,h):
    """Enclose x'= -b*x+f over one positive backward-time step."""
    require(x>0 and f>0 and h>0,"nonpositive_scalar_barrier")
    if b==0:
        y=x+f*h
        return y,y
    e=exp_box(-b*h)
    shift=f/b
    lo,hi=_iadd((shift,shift),_iscale(x-shift,e))
    # The variation-of-constants forcing integral is nonnegative.
    return max(lo,x*e[0]),hi


def sym_drift_box(B,P):
    """Symmetric interval box enclosing B P + P B^T."""
    S=[[None]*N for _ in range(N)]
    for i in range(N):
        for j in range(i,N):
            a=(ZERO,ZERO)
            for k in range(N):
                a=_iadd(a,_iscale(P[k][j],B[i][k]))
                a=_iadd(a,_iscale(P[i][k],B[j][k]))
            S[i][j]=S[j][i]=a
    return tuple(tuple(row) for row in S)


def noise_bounds(P,nu,flo,fhi):
    a=tuple(tuple((4*nu if i==j else ZERO)-flo*P[i][j]
                  for j in range(N)) for i in range(N))
    b=tuple(tuple(fhi*P[i][j]-(4*nu if i==j else ZERO)
                  for j in range(N)) for i in range(N))
    return _psd(a) and _psd(b)


def ser(x):
    s=str(x)
    require(len(s)<=128,"downstream_rational_string_budget")
    return s


def bounds_json(l,u):
    return {"covariance_lower_scale":ser(l),"covariance_upper_scale":ser(u),
            "width_lower_scale":ser(1/u),"width_upper_scale":ser(1/l)}


def verify_period(data):
    """Recompute one-phase certificate and verify barriers on every cell."""
    result={"status":"REJECTED","source_drift_verified":False,
            "full_pde_certificate_verified":False,"dispatch_authorized":False}
    try:
        require(type(data) is dict and set(data)=={
            "schema","ode_input","metric","q","r","m","c","noise",
            "drift_rate_bounds"} and data["schema"]==SCHEMA,"invalid_schema")
        P=_matrix(data["metric"],rat)
        require(_pd(P),"metric_not_positive_definite")
        flo,fhi=iv(data["noise"])
        require(flo>0,"nonpositive_noise_lower_bound")
        ode=enclose(data["ode_input"])
        if ode["status"]!="ENCLOSED_CONDITIONAL_ON_B_CELLS":
            result.update(status=ode["status"],reason="ode_enclosure_not_certified",
                          ode_reason=ode.get("reason"))
            return result
        inp=data["ode_input"]
        nu=rat(inp["nu"])
        if not noise_bounds(P,nu,flo,fhi):
            result.update(status="INCONCLUSIVE",reason="noise_metric_not_certified")
            return result
        rates=data["drift_rate_bounds"]
        cells=inp["cells"]
        require(type(rates) is list and len(rates)==len(cells),"invalid_rate_count")
        rates=list(map(iv,rates))
        for i,(cell,(bmin,bmax)) in enumerate(zip(cells,rates)):
            S=sym_drift_box(matrix3(cell["B"]),P)
            if not (robust_psd(_affine_box(S,1,P,-bmin))
                    and robust_psd(_affine_box(S,-1,P,bmax))):
                result.update(status="INCONCLUSIVE",reason="drift_metric_not_certified",
                              cell_index=i)
                return result
        cert=verify({"schema":GRAMIAN_SCHEMA,"monodromy":ode["monodromy"],
                     "forward_gramian":ode["forward_gramian"],"metric":data["metric"],
                     **{key:data[key] for key in ("q","r","m","c")}})
        if cert["status"]!="CERTIFIED":
            result.update(status=cert["status"],reason="basepoint_not_certified",
                          basepoint_reason=cert.get("reason"))
            return result
        l,u=rat(cert["covariance_lower_scale"]),rat(cert["covariance_upper_scale"])
        l0,u0=l,u
        bounds=[]
        bits=inp["round_bits"]
        for i in range(len(cells)-1,-1,-1):
            h=rat(cells[i]["dt"])
            bmin,bmax=rates[i]
            a=outward(step(l,bmax,flo,h),bits)[0]
            b=outward(step(u,bmin,fhi,h),bits)[1]
            if not (0<a<=b):
                result.update(status="INCONCLUSIVE",reason="nonpositive_or_empty_barrier",
                              cell_index=i)
                return result
            # Both scalar comparator curves are monotone on a constant-rate cell.
            cell_lo,cell_hi=min(l,a),max(u,b)
            bounds.append({"cell_index":i,**bounds_json(cell_lo,cell_hi)})
            l,u=a,b
        # C(0)=C(L): intersect the two independent endpoint bounds.
        l,u=max(l,l0),min(u,u0)
        require(0<l<=u,"inconsistent_periodic_endpoint")
        bounds.reverse()
        gl=min(rat(cell["covariance_lower_scale"]) for cell in bounds)
        gu=max(rat(cell["covariance_upper_scale"]) for cell in bounds)
        result.update(status="ENCLOSED_CONDITIONAL_ON_PERIODIC_B_CELLS",
                      period=ode["period"],basepoint=bounds_json(l,u),
                      whole_period=bounds_json(gl,gu),cells=bounds)
        return result
    except (ValueError,ZeroDivisionError) as exc:
        result["reason"]=str(exc)
        return result
