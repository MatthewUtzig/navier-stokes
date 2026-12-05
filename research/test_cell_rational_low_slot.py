import unittest
from fractions import Fraction as F
from cell_rational_low_slot import SCHEMA,monic,slots,verify,pair

def fixture(axis=True):
    x={"schema":SCHEMA,"cell":["0","2","0","2"] if axis else ["1","3","0","2"],
       "degree":1,"local_matrix":[[0,0,[[0,0,"1","0"]]]],"scaled_form":[]}
    if axis:
        x["scaled_form"]=[[0,0,"4","0"],[1,1,"4/3","0"],
                          [2,2,"8/9","0"],[3,3,"8/27","0"]]
    else:
        x["scaled_form"]=[[0,0,"8","0"],[0,2,"4/3","0"],[1,1,"8/3","0"],
                          [1,3,"4/9","0"],[2,2,"8/3","0"],[3,3,"8/9","0"]]
    return x

class RationalSlot(unittest.TestCase):
    def test_axis_norms(self):
        r=verify(fixture())
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["mode_block_dimension"],39)
        self.assertEqual(r["slot_scale_squared"][:4],["4","4/3","8/9","8/27"])

    def test_off_axis_weight(self):
        self.assertEqual(verify(fixture(False))["status"],"CERTIFIED")

    def test_monic_positive(self):
        for w in (0,1):
            p,h=monic(F(0),F(2),4,w)
            self.assertEqual([v[-1] for v in p],[1]*5)
            for i,v in enumerate(p):
                for j,u in enumerate(p):
                    self.assertEqual(pair(F(0),F(2),v,u,w),h[i] if i==j else 0)

    def test_complex_cross_channel(self):
        x=fixture()
        x["local_matrix"]=[[0,9,[[0,0,"2","3"]]]]
        x["scaled_form"]=[[0,36,"8","12"]]
        self.assertEqual(verify(x)["status"],"CERTIFIED")

    def test_polynomial_channel(self):
        x=fixture()
        x["local_matrix"]=[[9,9,[[1,1,"1","0"]]]]
        x["scaled_form"]=[[36,36,"16/3","0"]]
        self.assertEqual(verify(x)["status"],"CERTIFIED")

    def test_missing_entry_fails(self):
        x=fixture()
        x["scaled_form"].pop()
        self.assertEqual(verify(x)["failed_gate"],"scaled_low_slot_form")

    def test_unexpected_entry_fails(self):
        x=fixture()
        x["scaled_form"].append([0,38,"1","0"])
        self.assertEqual(verify(x)["failed_gate"],"scaled_low_slot_form")

    def test_bad_matrix(self):
        x=fixture()
        x["local_matrix"][0][2][0][3]="1"
        with self.assertRaises(ValueError):
            verify(x)

    def test_full_inventory(self):
        self.assertEqual(len(slots(4)),273)
        self.assertEqual(len(set(slots(4))),273)

if __name__=="__main__":
    unittest.main()
