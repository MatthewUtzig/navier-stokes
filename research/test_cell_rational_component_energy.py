import unittest
from fractions import Fraction as F
from cell_rational_component_energy import SCHEMA,reconstruct,verify,sparse,inv,affine_weight

def fixture(axis=True,q=1,s=0):
    cell=["0","2","0","2"] if axis else ["1","3","0","2"]
    d,a,h=reconstruct(tuple(map(F,cell)),q,s)
    return {"schema":SCHEMA,"cell":cell,"degree":q,"side_degree":s,
            "derivative_form":sparse(d),"angular_form":sparse(a)}

class Component(unittest.TestCase):
    def test_axis_constant_derivative(self):
        d,a,h=reconstruct(tuple(map(F,(0,2,0,2))),1,0)
        # Radial outer test: row -8, Gram 8; height outer constant row -4, Gram 4.
        self.assertEqual(d[0][0],12)
        self.assertEqual(d[0][5],-8)
        self.assertEqual(h,[F(4),F(4,3),F(8,9),F(8,27),F(2),F(2),F(2),F(2)])

    def test_off_axis_constant_angular(self):
        d,a,h=reconstruct(tuple(map(F,(1,3,0,2))),1,0)
        # Base 4/3; correction weighted row 4/3, Gram 20/9.
        self.assertEqual(a[0][0],F(4,3)+F(4,5))
        self.assertTrue(all(a[i][j]==0 for i in range(4,8) for j in range(8)))

    def test_zero_gradient_consistency(self):
        # Manufactured null vector of the declared derivative form.
        # Off-axis height rows use the radial integral of r, not the
        # unweighted radial integral. Here the corresponding ratio is 2.
        # This does not assert correspondence to actual cell datum fields.
        for cell in ((0,2,0,2),(1,3,0,2)):
            d,a,h=reconstruct(tuple(map(F,cell)),1,0)
            v=1 if cell[0]==0 else 2
            x=[1,0,0,0,1,1,v,v]
            self.assertEqual(sum(x[i]*d[i][j]*x[j] for i in range(8) for j in range(8)),0)

    def test_full_claim_and_mutation(self):
        for axis in (False,True):
            x=fixture(axis,q=2,s=1)
            self.assertEqual(verify(x)["status"],"CERTIFIED")
            x["angular_form"].pop()
            self.assertEqual(verify(x)["failed_gate"],"angular_form")

    def test_weights_and_inverse(self):
        self.assertEqual(affine_weight(F(0),F(2)),(0,2,-1))
        self.assertEqual(inv([[F(2),F(1)],[F(1),F(2)]]),
                         ((F(2,3),F(-1,3)),(F(-1,3),F(2,3))))

    def test_bad_degree(self):
        x=fixture()
        x["degree"]=3
        with self.assertRaises(ValueError):
            verify(x)

if __name__=="__main__":
    unittest.main()
