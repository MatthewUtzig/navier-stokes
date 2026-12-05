"""Divergence-free Gaussian transport blend: conditional exact verifier."""
from fractions import Fraction as F
from dss_forward_ode_box import rat, iv, outward, matrix3, require
from dss_forward_monodromy_gramian import _matrix
from dss_center_jet_boxes import enclose_jet
from dss_periodic_covariance_barriers import SCHEMA as PHASE_SCHEMA, verify_period
from dss_gaussian_core_tail_gate import (
    ZERO, PI_UP, radial_tail_upper, gradient_norm_upper, exterior_debt_upper,
    metric_eigen_bounds, parse_spatial, ser,
)

SCHEMA="navier_stokes.dss_gaussian_solenoidal_blend_gate.v1"


def choose_blend(theta,nu,lam,g):
    """Minimize the core coefficient only; not the total exterior debt."""
    return ZERO if g==0 else min(F(1),2*lam*nu*theta/g)


def core_cost(theta,nu,lam,g,w):
    return (1-w)*theta*g+w*w*g*g/(4*lam*nu)


def squared_tail(theta,amin,R,M,G,V,V2):
    I0,_,I2,I3,I4=radial_tail_upper(theta*amin,R)
    cap=V**2*(G*G*I4+4*M*G*I3+4*M*M*I2)
    if V2 is not None:
        cap=min(cap,V2**2*(G+2*M/R)**2*I0)
    return 4*PI_UP*cap


def blended_tail(theta,nu,lam,w,amin,amax,R,M,G,V,V2):
    return ((1-w)*exterior_debt_upper(theta,amin,amax,R,M,G,V,V2)
            +w*w*squared_tail(theta,amin,R,M,G,V,V2)/(4*lam*nu))


def gate(data):
    result={"status":"REJECTED","source_jet_verified":False,"spatial_bounds_verified":False,
            "full_pde_certificate_verified":False,"dispatch_authorized":False}
    try:
        require(type(data) is dict and set(data)=={
            "schema","jet","metric","q","r","m","c","noise","drift_rate_bounds",
            "metric_eigen_bounds","theta","spatial_bounds","dissipation_fraction",
            "blend_weights"} and data["schema"]==SCHEMA,"invalid_schema")
        theta,lam=rat(data["theta"]),rat(data["dissipation_fraction"])
        require(0<theta<1 and 0<lam<=1,"invalid_theta_or_dissipation_fraction")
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
        spatial,weights=data["spatial_bounds"],data["blend_weights"]
        require(type(spatial) is list and len(spatial)==len(inp["cells"]),
                "invalid_spatial_cell_count")
        spatial=list(map(parse_spatial,spatial))
        require(type(weights) is list and len(weights)==len(spatial),"invalid_blend_count")
        weights=[None if w is None else rat(w) for w in weights]
        require(all(w is None or 0<=w<=1 for w in weights),"invalid_blend_weight")
        nu=rat(inp["nu"])
        bits=inp["round_bits"]
        up=lambda x:outward((x,x),bits)[1]
        L=rat(jet["period"])
        H=rat(jet["center_defect_mean_square_upper"])
        tail_mean=strain_mean=residual_mean=center_cell=ZERO
        margin_min=None
        summaries=[]
        for i,(cell,box,bound,hbox,w) in enumerate(zip(inp["cells"],phase["cells"],
                                                      spatial,jet["center_defect_boxes"],weights)):
            R,J,M,V,V2,E,sigma,residual=bound
            h=rat(cell["dt"])
            amin=rat(box["width_lower_scale"])/pmax
            amax=rat(box["width_upper_scale"])/pmin
            G=gradient_norm_upper(matrix3(cell["B"]))
            g=J*R/(2*amin)
            if w is None:
                w=choose_blend(theta,nu,lam,g)
            cost=core_cost(theta,nu,lam,g,w)
            margin=2*nu*theta*(1-theta)-cost
            if margin<=0:
                result.update(status="INCONCLUSIVE",reason="core_absorption_margin_not_positive",
                              cell_index=i)
                return result
            margin_min=margin if margin_min is None else min(margin_min,margin)
            debt=up(blended_tail(theta,nu,lam,w,amin,amax,R,M,G,V,V2)/E)
            tail_mean+=h/L*debt
            strain_mean+=h/L*sigma
            residual_mean+=h/L*residual
            hc2=sum(max(abs(a),abs(b))**2 for a,b in map(iv,hbox))
            center_cell+=h/L*theta**2*hc2/(4*margin)
            summaries.append({"cell_index":i,"core_margin":ser(margin),
                              "blend_weight":ser(w),"tail_over_energy_upper":ser(debt)})
        center=up(min(center_cell,theta**2*H/(4*margin_min)))
        tail_mean=up(tail_mean)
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
