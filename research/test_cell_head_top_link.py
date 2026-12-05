import unittest
from fractions import Fraction as F
from cell_head_top_link import SCHEMA,face_moment,verify
from test_cell_row_range import wrap
from test_cell_elimination_residual import simple,band_case
from test_cell_gram_integrals import const

def m(x="0"):
    return [[0,0,x,"0"]]

def face(radial=True):
    return {"radial":radial,"level":"0","other":"2","lo":"0","hi":"2","test":["1"]}

def base(el,meta):
    rr=wrap(el,["accounted"],1,rows=[[["1","0"]]])
    return {"schema":SCHEMA,"row_range":rr,"datum_metadata":[meta],
        "full_gauge_dirs":[],"credit_coords":[],"cell_form":m("1"),
        "energy_blocks":[{"label":[0,0],"degree":1,"matrix":m()}],
        "top_blocks":[{"label":[0,0],"vel_charge":"2","matrix":m()}],"port_form":m()}

def pressure_case():
    el=simple()
    el["left_residual"]=m()
    el["row_map"]=[[["0","0"]]]
    d=base(el,{"label":[0,0],"kind":"pressure","mode":0,"segment":face()})
    d["cell_form"]=m()
    d["row_range"]["head_dirs"][0]["entries"]=[["2","0"]]
    return d

class HeadTop(unittest.TestCase):
    def test_face_orientation_and_weight(self):
        f=face()
        self.assertEqual(face_moment(f),2)
        f["level"],f["other"]=f["other"],f["level"]
        self.assertEqual(face_moment(f),2)
        f["test"]=["0","1"]
        self.assertEqual(face_moment(f),2)
        f["radial"]=False
        self.assertEqual(face_moment(f),F(8,3))

    def test_pressure_head(self):
        r=verify(pressure_case())
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["heads"],[{"label":[0,0],"vector":[["2","0"]]}])

    def test_head_failures(self):
        x=pressure_case()
        x["row_range"]["head_dirs"][0]["entries"]=[["1","0"]]
        self.assertEqual(verify(x)["failed_gate"],"head_range_link")
        x=pressure_case()
        x["row_range"]["elimination"]["row_map"]=[[["1","0"]]]
        self.assertEqual(verify(x)["failed_gate"],"rows_head_blind")
        x=pressure_case()
        x["cell_form"]=m("1")
        self.assertEqual(verify(x)["failed_gate"],"head_kernel")
        x=pressure_case()
        x["credit_coords"]=[0]
        self.assertEqual(verify(x)["failed_gate"],"head_credit")

    def test_nonzero_mode_head(self):
        x=pressure_case()
        x["datum_metadata"][0]["mode"]=1
        x["row_range"]["head_dirs"][0]["entries"]=[["0","0"]]
        self.assertEqual(verify(x)["heads"][0]["vector"],[["0","0"]])

    def test_pressure_blind_matrix(self):
        x=pressure_case()
        x["port_form"]=m("1")
        self.assertEqual(verify(x)["failed_gate"],"pressure_blind_matrix")

    def test_pressure_blind_source(self):
        x=pressure_case()
        el=x["row_range"]["elimination"]
        b=band_case()
        el["local_gram"]["band"]=b["local_gram"]["band"]
        el["band_fields"]=b["band_fields"]
        self.assertEqual(verify(x)["failed_gate"],"pressure_blind_band_field")

    def test_top_reconstruction(self):
        x=base(simple(),{"label":[0,0],"kind":"low_strain","direction":0,"j":0,"l":0})
        x["top_blocks"][0]["matrix"]=m("1/3")
        x["row_range"]["elimination"]["top"]=m("2/3")
        self.assertEqual(verify(x)["status"],"CERTIFIED")
        x["top_blocks"][0]["matrix"]=m("1/2")
        self.assertEqual(verify(x)["failed_gate"],"top_block")
        x["top_blocks"][0]["matrix"]=m("1/3")
        x["row_range"]["elimination"]["top"]=m("1/3")
        self.assertEqual(verify(x)["failed_gate"],"top_eq")

    def test_energy_block_link(self):
        x=base(simple(),{"label":[0,0],"kind":"other"})
        x["cell_form"]=m("3")
        x["energy_blocks"][0]["matrix"]=m("2")
        self.assertEqual(verify(x)["status"],"CERTIFIED")
        x["energy_blocks"][0]["matrix"]=m("1")
        self.assertEqual(verify(x)["failed_gate"],"left_residual_link")

    def test_gauge_blind(self):
        x=base(simple(),{"label":[0,0],"kind":"other"})
        x["full_gauge_dirs"]=[[["1","0"]]]
        x["row_range"]["gauge_dirs"]=[[["1","0"]]]
        self.assertEqual(verify(x)["failed_gate"],"rows_gauge_blind")
        x["row_range"]["gauge_dirs"]=[[["0","0"]]]
        self.assertEqual(verify(x)["failed_gate"],"gauge_range_link")

if __name__=="__main__":
    unittest.main()
