import unittest
from fractions import Fraction as F
from cell_elimination_residual import verify,SCHEMA,kernel,inverse,mm,identity,ZERO
from test_cell_gram_integrals import case,fields,const

def simple():
    return {"schema":SCHEMA,"local_gram":case(),"dimension":1,"constraints":[],
            "left_residual":[[0,0,"1","0"]],"potential_kept":[[0,0,"0","0"]],
            "pairing_kept":[[0,0,"0","0"]],"top":[[0,0,"0","0"]],
            "row_map":[[["7","0"]]],"band_fields":[]}

def band_case():
    x=simple()
    l=x["local_gram"]
    l["band"]=[{"label":[i,0],"weights":["1"]*12,"fields":[fields(12)]}
               for i in [-1,1]]
    x["band_fields"]=[{"label":[i,0],"potential_source":[fields(12,0)],
        "pairing_source":[fields(12)],"band_map":[fields(12,0)]} for i in [-1,1]]
    return x

class Residual(unittest.TestCase):
    def test_row_inverse(self):
        x=simple()
        r=verify(x)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["residual_margin_upper_triangle"],[[0,0,"6","0"]])
        x["left_residual"][0][2]="8"
        r=verify(x)
        self.assertEqual(r["failed_gate"],"residual_value_le")
        self.assertEqual(r["quadratic_value"],"-1")

    def test_zero_slack(self):
        x=band_case()
        x["potential_kept"][0][2]="2"
        r=verify(x)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["residual_margin_upper_triangle"],[[0,0,"0","0"]])
        x["band_fields"][0]["potential_source"][0][0]=const("2")
        self.assertEqual(verify(x)["failed_gate"],"slack_zero")

    def test_positive_slack(self):
        x=band_case()
        x["local_gram"]["band_slack"]="1/2"
        x["band_fields"][0]["potential_source"][0][0]=const("2")
        # First band: 4 - 16 - 8 = -20. Second: -4. Row term: +7.
        x["potential_kept"][0][2]="18"
        self.assertEqual(verify(x)["residual_margin_upper_triangle"],[[0,0,"0","0"]])
        x["potential_kept"][0][2]="17"
        self.assertEqual(verify(x)["failed_gate"],"residual_value_le")

    def test_complex_kernel_restriction(self):
        x=simple()
        x["dimension"]=2
        x["constraints"]=[[["1","0"],["0","1"]]]
        x["row_map"]=[[["0","0"],["0","0"]]]
        x["left_residual"]=[[0,0,"0","0"],[0,1,"0","0"],[1,1,"0","0"]]
        x["potential_kept"]=[[0,0,"-1","0"],[0,1,"0","0"],[1,1,"2","0"]]
        x["pairing_kept"]=x["top"]=x["left_residual"]
        r=verify(x)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["residual_margin_upper_triangle"],[[0,0,"1","0"]])
        x["potential_kept"][2][2]="0"
        r=verify(x)
        self.assertEqual(r["failed_gate"],"residual_value_le")
        self.assertEqual(r["witness"],[["0","-1"],["1","0"]])

    def test_trivial_kernel(self):
        x=band_case()
        x["constraints"]=[[["1","0"]]]
        r=verify(x)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertTrue(r["vacuous_residual"])

    def test_cross_row_band(self):
        x=band_case()
        l=x["local_gram"]
        l["band"][0]["fields"]=[fields(12,0)]
        l["row_full"]=[[0,0,"11","0"]]
        # Band correction changes row map from 7 to 3, inverse contribution 9/11.
        x["left_residual"][0][2]="0"
        x["potential_kept"][0][2]="8"
        self.assertEqual(verify(x)["residual_margin_upper_triangle"],[[0,0,"9/11","0"]])

    def test_complex_inverse(self):
        a=(((F(2),F(0)),(F(0),F(1))),((F(0),F(-1)),(F(2),F(0))))
        self.assertEqual(mm(a,inverse(a)),identity(2))

    def test_local_failure_and_missing_source(self):
        x=simple()
        x["local_gram"]["row_weight"][0][2]="6"
        self.assertEqual(verify(x)["failed_gate"],"local_gram")
        x=band_case()
        x["band_fields"].pop()
        with self.assertRaises(ValueError):
            verify(x)

if __name__=="__main__":
    unittest.main()
