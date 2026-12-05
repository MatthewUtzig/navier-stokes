import unittest
from fractions import Fraction as F
from cell_rational_mode_block import SCHEMA,verify,angular,curls
from test_cell_rational_component_energy import fixture as component
from test_cell_rational_low_slot import fixture as low_slot


def fixture():
    return {"schema":SCHEMA,"component":component(),"low_slot":low_slot(),
            "azimuth_order":19,"mode":0,"hess_floor":"1","curl_hess_floor":"1",
            "strain":[[["0","0"] for _ in range(8)] for _ in range(9)],
            "velocity":[[["0","0"]] for _ in range(3)],"claimed_value":"0"}

class Mode(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(verify(fixture())["status"],"CERTIFIED")

    def test_axial_component(self):
        x=fixture()
        # Component (2,2) does not couple to the frame at zero angular mode;
        # its curl contraction is zero. All face rows are zero.
        x["strain"][8][0]=["1","0"]
        x["claimed_value"]="12"
        r=verify(x)
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual((r["strain_energy"],r["curl_energy"]),("12","0"))

    def test_complex_angular_and_curl(self):
        s=[[(F(0),F(0))] for _ in range(9)]
        s[0]=[(F(1),F(0))]
        a=angular(2,s)
        self.assertEqual(a[0][0],(0,2))
        self.assertEqual(a[1][0],(1,0))
        self.assertEqual(a[3][0],(1,0))
        s[1]=[(F(3),F(4))]
        self.assertEqual(curls(s)[2][0],(-3,-4))

    def test_low_velocity_only(self):
        x=fixture()
        x["low_slot"]["local_matrix"]=[[9,9,[[0,0,"1","0"]]]]
        x["low_slot"]["scaled_form"]=[[36,36,"4","0"]]
        x["velocity"][0][0]=["1","2"]
        x["claimed_value"]="20"
        self.assertEqual(verify(x)["status"],"CERTIFIED")

    def test_exact_wrong_value(self):
        x=fixture()
        x["claimed_value"]="1"
        self.assertEqual(verify(x)["failed_gate"],"mode_block_value")

    def test_bad_floor(self):
        x=fixture()
        x["hess_floor"]="0"
        with self.assertRaises(ValueError):
            verify(x)

    def test_prior_gate(self):
        x=fixture()
        x["low_slot"]["scaled_form"].pop()
        self.assertEqual(verify(x)["failed_gate"],"low_slot")

if __name__=="__main__":
    unittest.main()
