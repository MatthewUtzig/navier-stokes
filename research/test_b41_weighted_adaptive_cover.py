"""Synthetic weighted interval index and checked-tree regressions."""
from fractions import Fraction as F
from itertools import product
from random import Random
import unittest

from b41_adaptive_index_cover import inertia
from b41_lifted_index_bound import _dense_lift
from b41_weighted_adaptive_cover import (
    normalize_weighted, weighted_lower_matrix, weighted_lift_factors,
    certify_weighted_adaptive, verify_weighted_cover,
)
from b41_weighted_gram_inertia import certify_weighted
from b41_interval_schur_inertia import certify
from b41_weighted_terminal_metric import weighted_terminal_certificate
from b41_basis_free_terminal_metric import terminal_certificate
from check_real_interval_signed_tree import verify_interval_tree
from check_mixed_interval_signed_tree import verify_mixed_tree


def fixture():
    return [1,1],[[("1/2","3/2"),(1,1)],[(1,1),(1,1)]]


def ri(x):
    return [x,x]


def matrix(x):
    return [[ri(v) for v in row] for row in x]


def tree_inputs():
    Z=matrix([[0,0],[0,0]])
    A=matrix([["1/4",-2],[-2,"-1/2"]])
    columns=[[["1/2","3/2"],ri(1)],[ri(1),ri(1)]]
    local={"input":A,"base":Z,"pivots":[0,1],
           "pivot_value":[ri("5/2"),ri("3/2")],
           "weight":[ri(1),ri(1)],"radius":[ri("3/2"),ri("1/2")],
           "positive_columns":[]}
    real={"n":2,"bad_dimension":1,
          "nodes":[dict(local,id="r",parent=None,front=Z,slack=[ri(1),ri(1)])],
          "leaves":[{"node":"r","form":A}],
          "negative_columns":[{"node":"r","vector":c} for c in columns]}
    mixed={"n":2,"bad_dimension":1,
           "nodes":[{"id":"r","parent":None,"kind":"real","front":Z,
                     "local":dict(local,negative_columns=columns)}],
           "leaves":[{"id":"leaf","node":"r","form":A}]}
    return real,mixed


class WeightedAdaptiveTests(unittest.TestCase):
    def test_strict_weighted_gain(self):
        d,y=fixture()
        w=[(1,2),("1/4","1/2")]
        self.assertFalse(certify_weighted(d,y,w,1,"1/2")["pass"])
        r=certify_weighted_adaptive(d,y,w,1,"1/2")
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertTrue(verify_weighted_cover(d,y,w,1,"1/2",r["leaves"]))
        self.assertFalse(verify_weighted_cover(d,y,w,1,"1/2",r["leaves"][:-1]))
        self.assertFalse(verify_weighted_cover(d,y,w,1,"1/2",r["leaves"]*2))
        term=weighted_terminal_certificate(d,y,w,"1/2",[[0]])
        self.assertTrue(term["pass_certificate"])
        self.assertEqual(term["Q_lower_metric"],[[F(1,2)]])
        self.assertEqual(term["adaptive_index_cover"]["leaves"],r["leaves"])
        print("weighted strict separation nodes:",r["nodes"])

    def test_checked_tree_chain(self):
        d,y=fixture()
        self.assertFalse(certify(d,y,1,"1/2")["pass"])
        term=terminal_certificate(d,y,"1/2",[[0]])
        self.assertTrue(term["pass_certificate"])
        self.assertEqual(term["Q_lower_metric"],[[F(1,2)]])
        real,mixed=tree_inputs()
        a=verify_interval_tree(real,"1/2",[[0]])
        b=verify_mixed_tree(mixed,"1/2",[[0]])
        self.assertEqual(a["status"],"reference-only-verified")
        self.assertEqual(b["status"],"reference-only-verified")
        self.assertEqual(a["Q_lower_metric"],[["1/2"]])
        self.assertEqual(b["Q_lower_metric"],[[F(1,2)]])
        self.assertEqual(a["adaptive_index_cover"],b["adaptive_index_cover"])
        self.assertFalse(a["actual_IsState_verified"])
        self.assertFalse(b["upstream_mapping_verified"])

    def test_weight_zero_and_equality(self):
        self.assertEqual(certify_weighted_adaptive([1],[[("1/2","1/2")]],
                         [(4,4)],0,1)["status"],"INCONCLUSIVE")
        self.assertFalse(verify_weighted_cover([1],[[("1/2","1/2")]],
                         [(4,4)],0,1,[""]))
        self.assertEqual(certify_weighted_adaptive([1],[[(-999,999)]],
                         [(0,0)],0,1)["status"],"CERTIFIED")
        for y,w in [([[(2,1)]],[(0,0)]),([[(1,1)]],[(-1,0)]),
                    ([[(1,1)]],[(0,0.5)]),([[(1,1)]],[])]:
            with self.assertRaises(ValueError):
                certify_weighted_adaptive([1],y,w,0,1)

    def test_weighted_exact_loewner(self):
        rng=Random(6062026)
        checks=0
        for case in range(48):
            d=[F(rng.randint(1,5),2) for _ in range(2)]
            box=[]
            for i in range(2):
                row=[]
                for j in range(2):
                    c=F(0) if case%3==0 and j==0 else F(rng.randint(-4,4),4)
                    r=F(rng.randint(0,3),8)
                    row.append((c-r,c+r))
                box.append(row)
            w=[(F(0),F(rng.randint(0,6),3)) for _ in range(2)]
            tau=F(rng.randint(1,4),4)
            d,y,u,b,tau=normalize_weighted(d,box,w,1,tau)
            M=weighted_lower_matrix(d,y,u,tau)
            L=_dense_lift(*weighted_lift_factors(d,y,u,tau))
            for v in product(*(tuple(dict.fromkeys(x)) for row in y for x in row),
                             *(tuple(dict.fromkeys(x)) for x in w)):
                Y=[v[:2],v[2:4]]
                W=v[4:]
                H=[[(tau*d[i] if i==j else F(0))-
                    sum(W[k]*Y[i][k]*Y[j][k] for k in range(2))
                    for j in range(2)] for i in range(2)]
                for lower in (M,L):
                    self.assertEqual(inertia([[H[i][j]-lower[i][j]
                                     for j in range(2)] for i in range(2)])[1],0)
                    checks+=1
        self.assertGreater(checks,1000)
        print("weighted exact PSD comparisons:",checks)


if __name__=="__main__":
    unittest.main()
