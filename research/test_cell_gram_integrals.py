import unittest
import copy
from fractions import Fraction as F
from cell_gram_integrals import verify,turned,mul,plus
from row_gram_rank import SCHEMA as RANK
from cell_gram_integrals import SCHEMA

def const(x="1",y="0"):
    return [[0,0,x,y]]

def fields(k,*nonzero):
    p=[[] for _ in range(k)]
    for i in nonzero:
        p[i]=const()
    return p

def case(axis=True):
    return {"schema":SCHEMA,"azimuth_order":2,
        "row_gram":{"schema":RANK,"cell":["0","2","0","2"] if axis else ["1","3","0","2"],
            "tested_labels":[[0,0]],"blocks":[{"label":[0,0],"test_count":1,
                "tests":[[const(),[],[]]]}],"rows":[[0,0,0]]},
        "row_weights":[{"label":[0,0],"test_weight":"2","leak_weight":"2"}],
        "resolved":[{"label":[0,0],"strain_cost":"2","vel_cost":"4",
                     "fields":[fields(12,0,9)]}],
        "band":[],"row_weight":[[0,0,"7" if axis else "11","0"]],
        "row_full":[[0,0,"7" if axis else "11","0"]],"band_slack":"0"}

class Gram(unittest.TestCase):
    def test_axis(self):
        r=verify(case())
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["normalized_cell_gram"],[[0,0,"4","0"]])
        self.assertEqual(r["required_row_weight"],[[0,0,"7","0"]])

    def test_off_axis_tail(self):
        r=verify(case(False))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["required_row_weight"],[[0,0,"11","0"]])

    def test_turned_band(self):
        x=case(False)
        x["band"]=[{"label":[i,0],"weights":["1"]*12,"fields":[fields(12,11)]}
                   for i in [-1,1]]
        x["row_full"]=[[0,0,"51","0"]]
        x["band_slack"]="1/2"
        r=verify(x)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["band_gram"],[[0,0,"20","0"]])
        x["row_full"]=[[0,0,"50","0"]]
        self.assertEqual(verify(x)["failed_gate"],"row_full_dominates")

    def test_complex_turn_inverse(self):
        # At r=1, input velocity basis 0 contributes conjugate inverse (0,0) and (0,1).
        row=[{} for _ in range(12)]
        row[9][0,0]=(F(1),F(0))
        t=turned(row,2,(F(0),F(2),F(0),F(2)))
        self.assertEqual(t[1][0,0],(F(0),F(2,3)))
        self.assertEqual(t[4][0,0],(F(-1,3),F(0)))
        self.assertEqual(t[1][1,0],t[1][0,0])

    def test_complex_offdiag(self):
        x=case()
        x["row_gram"]["blocks"][0]["test_count"]=2
        x["row_gram"]["blocks"][0]["tests"].append([const("0","1"),const(),[]])
        x["row_gram"]["rows"].append([0,0,1])
        x["resolved"][0]["fields"]=[fields(12),fields(12)]
        x["row_weight"]=[[0,0,"4","0"],[0,1,"0","4"],[1,1,"8","0"]]
        x["row_full"]=copy.deepcopy(x["row_weight"])
        r=verify(x)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["normalized_cell_gram"],x["row_weight"])
        x["row_weight"][1][3]="-4"
        self.assertEqual(verify(x)["failed_gate"],"weight_dominates")

    def test_negative_weight(self):
        x=case()
        x["row_weight"][0][2]="6"
        r=verify(x)
        self.assertEqual(r["failed_gate"],"weight_dominates")
        self.assertLess(F(r["quadratic_value"]),0)

    def test_singular(self):
        x=case()
        x["row_gram"]["blocks"][0]["tests"][0]=[[],[],[]]
        self.assertEqual(verify(x)["failed_gate"],"gram_pos")

    def test_rejects_missing_channel_and_neg_label(self):
        x=case()
        x["resolved"][0]["fields"][0].pop()
        with self.assertRaises(ValueError):
            verify(x)
        x=case()
        x["band"]=[{"label":[1,0],"weights":["1"]*12,"fields":[fields(12)]}]
        with self.assertRaises(ValueError):
            verify(x)

    def test_rejects_singular_turn_and_denominator(self):
        x=case()
        x["azimuth_order"]=1
        x["band"]=[{"label":[i,0],"weights":["1"]*12,"fields":[fields(12)]}
                   for i in [-1,1]]
        with self.assertRaises(ValueError):
            verify(x)
        x=case()
        x["row_weights"][0]["test_weight"]="0"
        with self.assertRaises(ValueError):
            verify(x)

if __name__=="__main__":
    unittest.main()
