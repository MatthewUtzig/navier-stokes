"""Conditional DSS Gaussian core absorption and exterior-tail rejection gate."""
from fractions import Fraction as F
from math import factorial
from dss_forward_ode_box import rat, iv, outward, matrix3, require
from dss_forward_monodromy_gramian import _matrix, _psd, _pd
from dss_center_jet_boxes import enclose_jet
from dss_periodic_covariance_barriers import SCHEMA as PHASE_SCHEMA, verify_period

SCHEMA="navier_stokes.dss_gaussian_core_tail_gate.v1"
ZERO=F(0)
PI_UP=F(22,7)
EXP_ORDER=16


def exp_minus_upper(z):
    """Valid for every z>=0, without a finite exponential argument cap."""
    require(z>=0,"negative_gaussian_exponent")
    return 1/sum((z**k/factorial(k) for k in range(EXP_ORDER+1)),ZERO)


def radial_tail_upper(gamma,R):
    """Bounds on I_n=integral_R^infty r^n exp(-gamma*r^2) dr, n=0..4."""
    require(gamma>0 and R>0,"nonpositive_tail_parameter")
    e=exp_minus_upper(gamma*R**2)
    D=2*gamma
    a=[e/(D*R),e/D]
    for n in range(2,5):
        a.append(e*R**(n-1)/D+(n-1)*a[n-2]/D)
    return a


def gradient_norm_upper(B):
    """max(row-sum, column-sum) upper bound on ||B-I/2||_2."""
    a=[[max(abs(x-(F(1,2) if i==j else ZERO)) for x in B[i][j])
        for j in range(3)] for i in range(3)]
    return max(max(map(sum,a)),max(sum(a[i][j] for i in range(3)) for j in range(3)))


def exterior_debt_upper(theta,amin,amax,R,M,G,V,V2):
    """Upper bound on theta integral_{|r|>R} rho |Vorticity|^2 |r^T A N|."""
    I0,_,_,I3,I4=radial_tail_upper(theta*amin,R)
    cap=V**2*(G*I4+2*M*I3)
    if V2 is not None:
        cap=min(cap,V2**2*(G+2*M/R)*I0)
    return 4*PI_UP*theta*amax*cap


def metric_eigen_bounds(P,lo,hi):
    a=tuple(tuple(P[i][j]-(lo if i==j else ZERO) for j in range(3)) for i in range(3))
    b=tuple(tuple((hi if i==j else ZERO)-P[i][j] for j in range(3)) for i in range(3))
    return _pd(P) and _psd(a) and _psd(b)


def parse_spatial(x):
    keys=("radius","hessian_upper","velocity_upper","vorticity_upper",
          "vorticity_decay_upper","energy_lower","strain_upper","residual_ratio_upper")
    require(type(x) is dict and set(x)==set(keys),"invalid_spatial_cell")
    v=[None if k=="vorticity_decay_upper" and x[k] is None else rat(x[k]) for k in keys]
    require(v[0]>0 and v[5]>0 and all(a is None or a>=0 for a in v),
            "invalid_spatial_bound")
    return v


def ser(x):
    s=str(x)
    require(len(s)<=128,"output_rational_string_budget")
    return s


def gate(data):
    result={"status":"REJECTED","source_jet_verified":False,"spatial_bounds_verified":False,
            "full_pde_certificate_verified":False,"dispatch_authorized":False}
    try:
        require(type(data) is dict and set(data)=={
            "schema","jet","metric","q","r","m","c","noise","drift_rate_bounds",
            "metric_eigen_bounds","theta","spatial_bounds"} and data["schema"]==SCHEMA,
            "invalid_schema")
        theta=rat(data["theta"])
        require(0<theta<1,"invalid_theta")
        pmin,pmax=iv(data["metric_eigen_bounds"])
        require(pmin>0,"nonpositive_metric_lower_bound")
        P=_matrix(data["metric"],rat)
        if not metric_eigen_bounds(P,pmin,pmax):
            result.update(status="INCONCLUSIVE",reason="metric_eigen_bounds_not_certified")
            return result
        jet=enclose_jet(data["jet"])
        if jet["status"]!="ENCLOSED_CONDITIONAL_ON_JET_ERRORS":
            result.update(status=jet["status"],reason="jet_not_certified",
                          detail=jet.get("reason"))
            return result
        inp=jet["ode_input"]
        phase=verify_period({"schema":PHASE_SCHEMA,"ode_input":inp,
                             **{k:data[k] for k in ("metric","q","r","m","c","noise","drift_rate_bounds")}})
        if phase["status"]!="ENCLOSED_CONDITIONAL_ON_PERIODIC_B_CELLS":
            result.update(status=phase["status"],reason="phase_not_certified",
                          detail=phase.get("reason"))
            return result
        spatial=data["spatial_bounds"]
        require(type(spatial) is list and len(spatial)==len(inp["cells"]),
                "invalid_spatial_cell_count")
        spatial=list(map(parse_spatial,spatial))
        nu=rat(inp["nu"])
        bits=inp["round_bits"]
        up=lambda x:outward((x,x),bits)[1]
        L=rat(jet["period"])
        H=rat(jet["center_defect_mean_square_upper"])
        tail_mean=strain_mean=residual_mean=center_cell=ZERO
        margin_min=None
        summaries=[]
        for i,(cell,box,bound,hbox) in enumerate(zip(inp["cells"],phase["cells"],
                                                     spatial,jet["center_defect_boxes"])):
            R,J,M,V,V2,E,sigma,residual=bound
            h=rat(cell["dt"])
            amin=rat(box["width_lower_scale"])/pmax
            amax=rat(box["width_upper_scale"])/pmin
            G=gradient_norm_upper(matrix3(cell["B"]))
            eta=J*R/(2*amin)
            margin=2*nu*(1-theta)-eta
            if margin<=0:
                result.update(status="INCONCLUSIVE",reason="core_absorption_margin_not_positive",
                              cell_index=i)
                return result
            margin_min=margin if margin_min is None else min(margin_min,margin)
            debt=up(exterior_debt_upper(theta,amin,amax,R,M,G,V,V2)/E)
            tail_mean+=h/L*debt
            strain_mean+=h/L*sigma
            residual_mean+=h/L*residual
            hc2=sum(max(abs(a),abs(b))**2 for a,b in map(iv,hbox))
            center_cell+=h/L*theta*hc2/(4*margin)
            summaries.append({"cell_index":i,"core_margin":ser(margin),
                              "tail_over_energy_upper":ser(debt)})
        center=up(min(center_cell,theta*H/(4*margin_min)))
        tail_mean=up(tail_mean)
        # tr(B)=3/2 for actual incompressible center jet; nu*mean tr(A)=3/4.
        required=F(1,4)+3*theta/4
        lhs=up(strain_mean+residual_mean+tail_mean+center)
        gap=required-lhs
        result.update(status="CONDITIONAL_CONTRADICTION" if gap>0 else "NO_CONTRADICTION_FROM_GATE",
                      necessary_lower=ser(required),debt_and_strain_upper=ser(lhs),
                      contradiction_gap_lower=ser(gap),center_debt_upper=ser(center),
                      tail_over_energy_mean_upper=ser(tail_mean),cells=summaries)
        return result
    except (ValueError,ZeroDivisionError) as exc:
        result["reason"]=str(exc)
        return result
