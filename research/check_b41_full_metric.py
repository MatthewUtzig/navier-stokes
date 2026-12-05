"""Exact rational full-metric reduction for conditional B.41 certificates."""
from fractions import Fraction as F
from check_b41_exterior_moment import rat
from check_b41_selected_column_signed_ldl import bounded, positive_ldl
from check_b41_automatic_terminal_slack import automatic_slack, inverse_spd


def metric_ldl(G):
    """Compute G=L diag(d) L^T and verify the factorization exactly."""
    n=len(G)
    if not 1<=n<=24 or any(len(row)!=n for row in G):
        raise ValueError("invalid full metric dimensions")
    G=[[rat(x) for x in row] for row in G]
    if any(G[i][j]!=G[j][i] for i in range(n) for j in range(n)):
        raise ValueError("asymmetric full metric")
    L=[[F(i==j) for j in range(n)] for i in range(n)]
    d=[]
    for j in range(n):
        p=bounded(G[j][j]-sum(L[j][k]**2*d[k] for k in range(j)))
        if p<=0:
            raise ValueError("nonpositive full metric")
        d.append(p)
        for i in range(j+1,n):
            L[i][j]=bounded((G[i][j]-sum(L[i][k]*L[j][k]*d[k] for k in range(j)))/p)
    for i in range(n):
        for j in range(n):
            if G[i][j]!=sum(L[i][k]*d[k]*L[j][k] for k in range(n)):
                raise ValueError("metric factorization residual")
    return L,d


def lower_inverse(L):
    n=len(L)
    T=[[F(i==j) for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(i):
            T[i][j]=bounded(-sum(L[i][k]*T[k][j] for k in range(j,i)))
    for i in range(n):
        for j in range(n):
            if sum(T[i][k]*L[k][j] for k in range(n))!=F(i==j):
                raise ValueError("metric inverse residual")
    return T


def transform_boxes(T,lo,hi):
    n=len(T)
    if len(lo)!=n or len(hi)!=n:
        raise ValueError("invalid column box rows")
    m=len(lo[0])
    if m>24 or any(len(row)!=m for row in (*lo,*hi)):
        raise ValueError("invalid column box dimensions")
    lo,hi=[[rat(x) for x in row] for row in lo],[[rat(x) for x in row] for row in hi]
    if any(lo[i][j]>hi[i][j] for i in range(n) for j in range(m)):
        raise ValueError("reversed column box")
    a,b=[],[]
    for i in range(n):
        ar,br=[],[]
        for j in range(m):
            l=h=F(0)
            for k in range(n):
                x,y=T[i][k]*lo[k][j],T[i][k]*hi[k][j]
                l,h=bounded(l+min(x,y)),bounded(h+max(x,y))
            ar.append(l); br.append(h)
        a.append(ar); b.append(br)
    return a,b


def full_metric_slack(G,lo,hi,selected,weights=None,steps=12):
    """From H>=G-YY^T, certify H>=mu G on a subspace of dim n-|selected|."""
    L,d=metric_ldl(G)
    a,b=transform_boxes(lower_inverse(L),lo,hi)
    return automatic_slack(d,a,b,selected,weights=weights,steps=steps)


def full_terminal_metric(G,free_graph,gauge,mu):
    """Conditional sharp quotient metric mu*(J G^-1 J^T)^-1."""
    n=len(G); a=len(free_graph)
    metric_ldl(G)
    if a>n or any(len(row)!=n-a for row in free_graph):
        raise ValueError("invalid free graph")
    L=[[rat(x) for x in row] for row in free_graph]
    gauge=tuple(gauge)
    if any(type(i) is not int or not 0<=i<a for i in gauge) or len(set(gauge))!=len(gauge):
        raise ValueError("invalid gauge coordinates")
    if type(mu) not in (int,F) or mu<=0:
        raise ValueError("nonpositive margin")
    mu=bounded(F(mu))
    keep=[i for i in range(a) if i not in gauge]
    if not keep:
        return []
    J=[[F(i==j) for j in range(a)]+[-x for x in L[i]] for i in keep]
    inv=inverse_spd([[rat(x) for x in row] for row in G])
    A=[[bounded(sum(row[k]*inv[k][j] for k in range(n)))
        for j in range(n)] for row in J]
    K=[[bounded(sum(x*y for x,y in zip(row,col))) for col in J] for row in A]
    C=[[bounded(mu*x) for x in row] for row in inverse_spd(K)]
    if not positive_ldl(C)[0]:
        raise ValueError("nonpositive terminal metric")
    for i in range(len(C)):
        for j in range(len(C)):
            if sum(K[i][k]*C[k][j] for k in range(len(C)))!=mu*F(i==j):
                raise ValueError("terminal inverse residual")
    return C
