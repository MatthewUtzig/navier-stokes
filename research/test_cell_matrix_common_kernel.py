import unittest
from fractions import Fraction as F
from cell_matrix_curvature import SCHEMA as BASE, parse, evaluate, negative_minor
from cell_matrix_directional_curvature import SCHEMA as DIR, verify as directional
from cell_matrix_common_kernel import SCHEMA, shifted, row_basis, compress, verify

def data(terms,threshold="0",dimension=2,depth=0,cap=256):
    return dict(schema=SCHEMA,dimension=dimension,terms=terms,threshold=threshold,
                max_depth=depth,max_cells=cap)

class CommonKernelTest(unittest.TestCase):
    def rotated(self):
        # I + f(x) J, where f is strictly positive with variable curvature.
        return data([[r,s,i,0,c] for r,s in [(0,0),(0,1),(1,1)]
                    for i,c in [(0,"5/16" if r!=s else "21/16"),
                                (1,"-1"),(2,"1"),(3,"1/64")]],"1")

    def test_variable_curvature_common_kernel(self):
        p=self.rotated()
        self.assertEqual(directional(dict(p,schema=DIR))["status"],"INCONCLUSIVE")
        r=verify(p)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["compressed_dimension"],1)

    def test_identically_shifted_zero(self):
        r=verify(data([[0,0,0,0,"3/2"],[1,1,0,0,"3/2"]],"3/2"))
        self.assertEqual((r["status"],r["compressed_dimension"]),("CERTIFIED",0))

    def test_joint_not_single_kernel(self):
        p=data([[0,0,1,0,"1"],[1,1,0,1,"1"]])
        r=verify(p)
        self.assertEqual(r["compressed_dimension"],2)
        self.assertEqual(r["status"],"CERTIFIED")

    def test_negative_compressed_minor(self):
        p=data([[r,s,0,0,"-1"] for r,s in [(0,0),(0,1),(1,1)]])
        r=verify(p)
        self.assertEqual(r["status"],"COUNTEREXAMPLE")
        self.assertEqual(r["minor_space"],"compressed_congruence")
        basis=[[F(x) for x in v] for v in r["basis_rows"]]
        self.assertEqual(r["determinant"],"-4")
        d,P,t,*_=parse(dict(p,schema=BASE))
        M=evaluate(compress(shifted(P,d,t),basis),1,F(0),F(0))
        self.assertEqual(negative_minor(M,F(0))[1],F(-4))

    def test_rank_basis_dependent_and_out_of_order(self):
        z=F(0)
        mats={(0,0):[[z,z,F(1)],[z,z,F(2)],[z,z,F(3)]],
              (1,0):[[F(1),z,F(1)],[F(2),z,F(2)],[z,z,z]]}
        self.assertEqual(len(row_basis(mats,3)),2)

    def test_budget_and_schema(self):
        p=data([[0,0,0,0,"5/64"],[0,0,1,0,"-1/2"],[0,0,2,0,"1"]],depth=4,cap=1)
        self.assertEqual(verify(p)["status"],"INCONCLUSIVE")
        with self.assertRaises(ValueError):
            verify(dict(p,schema=DIR))

if __name__=="__main__":
    unittest.main()
