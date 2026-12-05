import unittest
from fractions import Fraction as F
from cell_tail_budget_link import SCHEMA,gains,verify
from test_cell_head_top_link import pressure_case

def fixture():
    d=pressure_case()
    d["top_blocks"][0]["vel_charge"]="4"
    b={"hess_floor":"2","curl_grad_floor":"1","curl_absorb":"8",
       "grad_absorb":"2","vel_absorb":"4","grad_potential":"0","vel_potential":"0",
       "grad_leak":"0","vel_leak":"0","global_leak":"0"}
    e={"label":[0,0],"budget":b,"leaf_hess_floor":"2","leaf_curl_floor":"1",
       "potential_strain_cost":"0","pairing_strain_cost":"0","potential_vel_cost":"0",
       "potential_curl_cost":"0"}
    return {"schema":SCHEMA,"cell_link":d,"labels":[e]}

class Tail(unittest.TestCase):
    def test_exact_budget(self):
        r=verify(fixture())
        self.assertEqual(r["status"],"CERTIFIED")
        m=r["labels"][0]
        self.assertEqual((m["hess_gain"],m["curl_gain"],m["vel_gain"]),("6","6","2"))
        self.assertEqual((m["tail_debt"],m["budget_margin"],m["maximum_extra_velocity_charge"]),("8","4","8"))
        self.assertFalse(r["full_certificate_verified"])

    def test_azimuth_gain(self):
        self.assertEqual(gains(tuple(map(F,(2,4,0,2))),1,4),(F(13),F(57,4),F(2)))

    def test_budget_boundary(self):
        x=fixture()
        x["labels"][0]["budget"]["curl_absorb"]="10"
        self.assertEqual(verify(x)["labels"][0]["budget_margin"],"0")
        x["labels"][0]["budget"]["curl_absorb"]="10001/1000"
        self.assertEqual(verify(x)["failed_gate"],"budget_margin")

    def test_no_curl_excess(self):
        x=fixture()
        x["labels"][0]["budget"]["curl_absorb"]="6"
        self.assertEqual(verify(x)["labels"][0]["curl_excess"],"0")

    def test_costs(self):
        for key,gate in (("potential_strain_cost","strain_cost_margin"),
                         ("potential_vel_cost","vel_cost_margin"),
                         ("potential_curl_cost","curl_cost_margin")):
            x=fixture()
            x["labels"][0][key]="9"
            self.assertEqual(verify(x)["failed_gate"],gate)

    def test_top_link(self):
        x=fixture()
        x["cell_link"]["top_blocks"][0]["vel_charge"]="3"
        self.assertEqual(verify(x)["failed_gate"],"velocity_charge_top_link")

    def test_floor_link(self):
        x=fixture()
        x["labels"][0]["leaf_hess_floor"]="1"
        self.assertEqual(verify(x)["failed_gate"],"leaf_floor_link")

    def test_missing_labels(self):
        x=fixture()
        x["labels"]=[]
        with self.assertRaises(ValueError):
            verify(x)

    def test_composed_failure(self):
        x=fixture()
        x["cell_link"]["credit_coords"]=[0]
        self.assertEqual(verify(x)["failed_gate"],"cell_link")

if __name__=="__main__":
    unittest.main()
