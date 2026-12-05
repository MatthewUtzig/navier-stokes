import unittest
from fractions import Fraction as F
from cell_row_range import SCHEMA,build,verify,independent_columns
from cell_elimination_residual import verify as old_verify
from test_cell_elimination_residual import simple,band_case
from test_cell_gram_integrals import const

def zero():
    return [["0","0"]]

def wrap(el,coords,slaved=0,rows=None,gauge=None,heads=None):
    m=coords.count("accounted")
    return {"schema":SCHEMA,"elimination":el,"coordinates":coords,
            "slaved_count":slaved,"row_coefficients":rows if rows is not None else [[] for _ in range(m)],
            "gauge_dirs":gauge if gauge is not None else [],
            "head_dirs":heads if heads is not None else [
                {"label":[0,0],"entries":zero()*m}]}

def two():
    x=simple()
    x["dimension"]=2
    x["row_map"]=[[["0","0"],["0","0"]]]
    x["left_residual"]=[[0,0,"0","0"],[0,1,"0","0"],[1,1,"0","0"]]
    x["pairing_kept"]=x["top"]=x["left_residual"]
    x["potential_kept"]=[[0,0,"1","0"],[0,1,"0","2"],[1,1,"1","0"]]
    return x

class RowRange(unittest.TestCase):
    def test_real_not_complex(self):
        x=two()
        self.assertEqual(old_verify(x)["status"],"FAILED")
        r=verify(wrap(x,["kappa","zeta"]))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["real_range_dimension"],2)

    def test_real_negative(self):
        x=two()
        x["potential_kept"][0][2]="-1"
        r=verify(wrap(x,["kappa","zeta"]))
        self.assertEqual(r["failed_gate"],"residual_value_le")
        self.assertEqual(r["witness"],[["1","0"],["0","0"]])
        self.assertEqual(r["real_basis_coefficients"],["1","0"])

    def test_real_slaved_and_complex_gauge(self):
        x=two()
        d=wrap(x,["accounted","accounted"],1,rows=[[["1","0"]],[["0","1"]]])
        r=verify(d)
        self.assertEqual(r["real_range_dimension"],1)
        self.assertEqual(r["status"],"FAILED") # vector (1,i) has negative form
        d["gauge_dirs"]=[[["1","0"],["0","0"]]]
        self.assertEqual(verify(d)["real_range_dimension"],3)

    def test_unused_and_port(self):
        r=verify(wrap(two(),["unused","port"]))
        self.assertEqual(r["real_range_dimension"],4)
        self.assertEqual(r["status"],"FAILED")

    def test_head_two_real_generators(self):
        d=wrap(simple(),["accounted"],heads=[{"label":[0,0],"entries":[["1","1"]]}])
        el,b,names,piv=build(d)
        self.assertEqual(len(piv),2)
        self.assertEqual(b[0],((F(1),F(1)),(F(-1),F(1))))
        self.assertEqual(verify(d)["status"],"CERTIFIED")

    def test_slack_identity_on_real_range(self):
        x=band_case()
        x["band_fields"][0]["potential_source"][0][0]=const("2")
        # The declared range is {0}, so identity is vacuous there.
        r=verify(wrap(x,["accounted"]))
        self.assertEqual(r["real_range_dimension"],0)
        self.assertTrue(r["vacuous_residual"])
        d=wrap(x,["accounted"],1,rows=[[["1","0"]]])
        self.assertEqual(verify(d)["failed_gate"],"slack_zero")

    def test_missing_heads_and_wrong_partition(self):
        d=wrap(simple(),["accounted"],heads=[])
        with self.assertRaises(ValueError):
            verify(d)
        with self.assertRaises(ValueError):
            verify(wrap(simple(),["kappa"]))
        x=simple()
        x["constraints"]=[[["1","0"]]]
        with self.assertRaises(ValueError):
            verify(wrap(x,["unused"]))

    def test_exact_real_rank(self):
        a=((F(1),F(0)),)
        b=((F(2),F(0)),)
        c=((F(0),F(1)),)
        self.assertEqual(independent_columns([a,b,c],1),[0,2])

if __name__=="__main__":
    unittest.main()
