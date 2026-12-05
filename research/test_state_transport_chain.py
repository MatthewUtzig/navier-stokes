"""Exact state transport, correlated state images, and terminal binding."""
from fractions import Fraction as F
from random import Random
import copy
import unittest
from check_state_transport_chain import (
    verify_chain, verify_quadratic_initial, verify_chain_to_tree, pullback,
)
from check_real_interval_signed_tree import matrix
from test_mixed_interval_signed_tree import tree,diag
from test_complex_node_weighted_realification import ri


def initial(a,b,M,L):
    return {"slaved":a,"free":b,"form":M,"L":L}


def step(a,b,M,L,A,B,C):
    return dict(initial(a,b,M,L),state_map=A,
                free_from_initial=B,free_from_new=C)


class TransportTests(unittest.TestCase):
    def test_lower_restrict_change(self):
        data={"initial":initial(1,0,[[ri(2)]],[[]]),
              "steps":[step(1,1,diag(2,-1),[[0]],[[1]],[],[]),
                       step(1,0,[[ri(2)]],[[]],[[1]],[[0]],[[]]),
                       step(1,0,[[ri("1/2")]],[[]],[[2]],[],[])]}
        r=verify_chain(data)
        self.assertEqual(r["state_map"],[[2]])
        self.assertEqual(len(r["step_receipts"]),3)
        self.assertTrue(r["initial_IsState_assumed"])

    def test_initial_dependent_free_lift(self):
        data={"initial":initial(1,1,diag(1,-2),[[1]]),
              "steps":[step(1,0,[[ri(2)]],[[]],[[1]],[[1]],[[]])]}
        self.assertTrue(verify_quadratic_initial(data["initial"],[[ri(2)]])
                        ["finite_dimensional_initial_IsState_verified"])
        r=verify_chain(data)
        self.assertEqual(r["state_map"],[[1]])
        bad=copy.deepcopy(data)
        bad["steps"][0]["free_from_initial"]=[[0]]
        with self.assertRaisesRegex(ValueError,"PSD comparison"):
            verify_chain(bad)
        with self.assertRaisesRegex(ValueError,"initial state inequality"):
            verify_quadratic_initial(data["initial"],[[ri(1)]])

    def test_reachable_state_constraints(self):
        data={"initial":initial(1,0,[[ri(4)]],[[]]),
              "steps":[step(2,0,diag(2,2),[[],[]],[[1],[1]],[],[]),
                       step(1,0,[[ri(100)]],[[]],[[1,-1]],[],[])]}
        r=verify_chain(data)
        self.assertEqual(r["state_map"],[[0]])

    def test_outward_interval(self):
        data={"initial":initial(1,0,[[[2,3]]],[[]]),
              "steps":[step(1,0,[[[1,"3/2"]]],[[]],[[1]],[],[])]}
        self.assertTrue(verify_chain(data)["step_receipts"][0]["comparison_psd"])
        data["steps"][0]["form"]=[[[1,4]]]
        with self.assertRaisesRegex(ValueError,"PSD comparison"):
            verify_chain(data)

    def test_terminal_binding(self):
        data={"initial":initial(1,0,[[ri(3)]],[[]]),
              "steps":[step(2,0,diag("3/2","3/2"),[[],[]],[[1],[1]],[],[])]}
        r=verify_chain_to_tree(data,tree(),F(1,2),model_Q=[[ri(3)]])
        self.assertEqual(r["status"],"reference-only-verified")
        self.assertTrue(r["finite_dimensional_initial_IsState_verified"])
        self.assertFalse(r["actual_PDE_IsState_verified"])
        self.assertEqual(r["initial_Q_lower_metric"],[[2]])
        self.assertTrue(r["strict_if_nonzero_retained_final_state"])
        bad={"initial":initial(2,0,diag(1,1),[[],[]]),"steps":[]}
        with self.assertRaisesRegex(ValueError,"state-to-tree"):
            verify_chain_to_tree(bad,tree(),F(1,2))

    def test_pullback_independent_point(self):
        rng=Random(629)
        for _ in range(64):
            n,k=3,4
            A=[[F(0)]*n for _ in range(n)]
            for i in range(n):
                for j in range(i,n):
                    A[i][j]=A[j][i]=F(rng.randint(-5,5),3)
            P=[[F(rng.randint(-3,3),2) for j in range(k)] for i in range(n)]
            M=matrix([[ri(x) for x in row] for row in A],n)
            R=pullback(M,P)
            y=[F(rng.randint(-4,4),3) for j in range(k)]
            x=[sum(P[i][j]*y[j] for j in range(k)) for i in range(n)]
            self.assertEqual(sum(x[i]*A[i][j]*x[j] for i in range(n) for j in range(n)),
                             sum(y[i]*R[i][j][0]*y[j] for i in range(k) for j in range(k)))
            self.assertTrue(all(a==b for row in R for a,b in row))

    def test_reject_bad_map(self):
        data={"initial":initial(1,0,[[ri(1)]],[[]]),
              "steps":[step(1,0,[[ri(1)]],[[]],[[True]],[],[])]}
        with self.assertRaises(ValueError):
            verify_chain(data)
        data["steps"][0]["state_map"]=[[1,2]]
        with self.assertRaises(ValueError):
            verify_chain(data)

if __name__=="__main__":
    unittest.main()
