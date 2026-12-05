from fractions import Fraction as F
from itertools import product
from random import Random
import unittest
from check_b41_full_metric import (metric_ldl,lower_inverse,transform_boxes,
                                   full_metric_slack,full_terminal_metric)
from check_b41_basis_free_terminal_metric import terminal_metric
from check_b41_automatic_terminal_slack import inverse_spd
from check_b39_b40_b41_interval_tree import verify_tree,psd,interval_lower_form
from test_b39_b40_b41_interval_tree import node,diag,neg


def run(f,retain):
    return verify_tree(f,expected_leaf_ids=["leaf"],
                       expected_negative_ids=["a","b","c"],selected=[2],
                       retain_gains=retain)


def fixture(root,positive=None):
    h=[row[:] for row in root] if positive is None else diag([1,1,0])
    nd=node("r",None,[0,1,2],h,root,root,[1]*3,[0]*3,[1]*3)
    if positive is not None:
        nd["positive_columns"]=positive
    return {"n":3,"bad_dimension":1,"nodes":[nd],
            "leaves":[{"id":"leaf","node":"r","form":h}],
            "negative_columns":[neg("a","r",[[1,0,0]]),
                                neg("b","r",[[0,1,0]]),
                                neg("c","r",[[0,0,1]])]}


class Tests(unittest.TestCase):
    def test_strict_root_gain_improvement(self):
        root=[[2,1,0],[1,2,0],[0,0,0]]
        f=fixture(root)
        self.assertFalse(run(f,False)["positive_index_certified"])
        r=run(f,True)
        self.assertTrue(r["positive_index_certified"])
        self.assertEqual(r["G"],[[3,1,0],[1,3,0],[0,0,1]])
        self.assertEqual(r["metric_kind"],"full_spd")
        mu=r["metric_margin_lower"]
        self.assertTrue(0<mu<=F(1,2)<=r["fixed_majorant_margin_upper"])
        self.assertTrue(psd([[root[i][j]-mu*r["G"][i][j] for j in range(2)]
                             for i in range(2)]))
        C=full_terminal_metric(r["G"],[[0],[0]],[],mu)
        self.assertEqual(C,[[3*mu,mu],[mu,3*mu]])

    def test_positive_complex_gram_gain(self):
        f=fixture(diag([0]*3),[{"kind":"complex","parts":[[1,0,0],[0,1,0]]}])
        self.assertFalse(run(f,False)["positive_index_certified"])
        r=run(f,True)
        self.assertTrue(r["positive_index_certified"])
        self.assertEqual(r["G"],diag([2,2,1]))
        self.assertEqual(r["retained_gram_nodes"],["r"])
        self.assertEqual(r["metric_margin_lower"],F(1,2))

    def test_non_psd_gram_lower_form_is_safely_dropped(self):
        f=fixture(diag([0]*3),[{"kind":"real","parts":[[1,[0,"1/10"],0]]}])
        h=diag([1,0,0])
        f["nodes"][0]["approx_input"]=h
        f["leaves"][0]["form"]=h
        f["nodes"][0]["radius"]=["1/5"]*3
        f["nodes"][0]["slack"]=["4/5"]*3
        r=run(f,True)
        self.assertTrue(r["local_bounds_verified"])
        self.assertFalse(r["positive_index_certified"])
        self.assertEqual(r["retained_gram_nodes"],[])
        self.assertEqual(r["G"],diag([F(4,5)]*3))

    def test_rank_case_with_retained_metric(self):
        f=fixture([[2,1,0],[1,2,0],[0,0,0]])
        # Remove columns a and b and update actual input to maintain B40.
        f["negative_columns"]=f["negative_columns"][2:]
        h=[[3,1,0],[1,3,0],[0,0,0]]
        f["nodes"][0]["approx_input"]=h
        f["leaves"][0]["form"]=h
        r=verify_tree(f,expected_leaf_ids=["leaf"],expected_negative_ids=["c"],
                      retain_gains=True)
        self.assertEqual(r["method"],"column_count")
        self.assertEqual(r["metric_margin_lower"],1)
        self.assertEqual(r["G"],[[3,1,0],[1,3,0],[0,0,1]])

    def test_transform_interval_vertices(self):
        G=[[4,1,2],[1,3,0],[2,0,5]]
        L,d=metric_ldl(G)
        T=lower_inverse(L)
        lo=[[F(-1,3),0],[0,-2],[1,0]]
        hi=[[F(1,3),1],[1,-1],[2,3]]
        a,b=transform_boxes(T,lo,hi)
        for j in range(2):
            for y in product(*[(lo[i][j],hi[i][j]) for i in range(3)]):
                v=[sum(T[i][k]*y[k] for k in range(3)) for i in range(3)]
                for i in range(3):
                    self.assertLessEqual(a[i][j],v[i])
                    self.assertLessEqual(v[i],b[i][j])
        self.assertEqual(sum(T[2][k]*L[k][0] for k in range(3)),0)
        self.assertTrue(all(x>0 for x in d))

    def test_interval_lower_form_psd_vertices(self):
        a=[[(F(2),F(3)),(F(1,4),F(1,2))],
           [(F(1,4),F(1,2)),(F(2),F(3))]]
        low=interval_lower_form(a,[(F(1),F(1)),(F(2),F(2))])
        self.assertTrue(psd(low))
        for x,y,z in product(a[0][0],a[0][1],a[1][1]):
            M=[[x,y],[y,z]]
            self.assertTrue(psd([[M[i][j]-low[i][j] for j in range(2)]
                                 for i in range(2)]))

    def test_terminal_diagonal_compatibility(self):
        d=[2,5,3]; L=[[F(1,3)],[F(-2,5)]]; mu=F(2,7)
        for gauge in ([],[1],[0,1]):
            self.assertEqual(full_terminal_metric(diag(d),L,gauge,mu),
                             terminal_metric(d,L,gauge,mu))

    def test_exact_full_metric_minimizer(self):
        rng=Random(21281205)
        for _ in range(40):
            G0=[[F(rng.randint(-2,2),3) for j in range(4)] for i in range(4)]
            G=[[F(i==j)+sum(G0[i][k]*G0[j][k] for k in range(4))
                for j in range(4)] for i in range(4)]
            L=[[F(rng.randint(-2,2),4) for j in range(2)] for i in range(2)]
            J=[[F(i==j) for j in range(2)]+[-x for x in L[i]] for i in range(2)]
            z=[F(rng.randint(-3,3),5) for i in range(2)]
            C=full_terminal_metric(G,L,[],1)
            inv=inverse_spd(G)
            y=[sum(row[j]*z[j] for j in range(2)) for row in C]
            q=[sum(J[i][j]*y[i] for i in range(2)) for j in range(4)]
            x=[sum(row[j]*q[j] for j in range(4)) for row in inv]
            self.assertEqual([sum(row[j]*x[j] for j in range(4)) for row in J],z)
            self.assertEqual(sum(x[i]*G[i][j]*x[j] for i in range(4) for j in range(4)),
                             sum(z[i]*y[i] for i in range(2)))

    def test_reject_invalid(self):
        for G in ([[0]],[[1,2],[0,1]],[[1,2],[2,1]],[[1.0]]):
            with self.assertRaises(ValueError):
                metric_ldl(G)
        with self.assertRaises(ValueError):
            full_metric_slack([[1]],[[2]],[[1]],[])
        with self.assertRaises(ValueError):
            full_terminal_metric([[1]],[[]],[True],1)


if __name__=="__main__":
    unittest.main()
