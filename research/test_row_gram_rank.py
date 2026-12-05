import unittest
from fractions import Fraction as F
from row_gram_rank import SCHEMA, verify


def p(i=0,j=0,r="1",m="0"):
    return [[i,j,r,m]]


def v(poly):
    return [poly,[],[]]


def block(label,tests):
    return dict(label=label,test_count=len(tests),tests=tests)


def data(blocks,rows=None,cell=None):
    return dict(schema=SCHEMA,cell=cell or ["0","2","0","2"],
        tested_labels=[b["label"] for b in blocks],blocks=blocks,
        rows=rows if rows is not None else
        [b["label"]+[j] for b in blocks for j in range(b["test_count"])])


class RowGramRankTests(unittest.TestCase):
    def test_independent_on_axis_cell(self):
        t=[v(p()),v(p(1)),v(p(0,1,"0","1"))]
        r=verify(data([block([0,0],t)]))
        self.assertEqual(r["status"],"CERTIFIED")
        self.assertEqual(r["block_ranks"][0]["rank"],3)
        # Independent exact integral on [0,2]^2 for 1,x (x=r-1).
        # Gram entries: G00=4, G01=4/3, G11=4/3.
        self.assertGreater(F(4)*F(4,3)-F(4,3)**2,0)

    def test_complex_dependence_not_real_only(self):
        t=[v(p()),v(p(r="0",m="1"))]
        r=verify(data([block([0,0],t)]))
        self.assertEqual(r["status"],"DEPENDENT")
        a,b=r["null_vector"]
        ar,ai=map(F,a)
        br,bi=map(F,b)
        self.assertEqual((ar-bi,ai+br),(0,0))
        self.assertTrue(ar or ai or br or bi)

    def test_cross_label_blocks_independent(self):
        blocks=[block([1,0],[v(p())]),block([-1,0],[v(p())])]
        self.assertEqual(verify(data(blocks,rows=[[-1,0,0],[1,0,0]]))["status"],
                         "CERTIFIED")

    def test_global_row_order_witness(self):
        b=[block([1,0],[v(p()),v(p())]),block([-1,0],[v(p())])]
        r=verify(data(b,rows=[[1,0,1],[-1,0,0],[1,0,0]]))
        self.assertEqual(r["status"],"DEPENDENT")
        self.assertEqual(r["null_vector"][1],["0","0"])
        self.assertEqual([sum(map(F,x)) for x in zip(r["null_vector"][0],
                                                     r["null_vector"][2])],[0,0])

    def test_independence_across_components(self):
        t=[[p(),[],[]],[[],p(),[]],[[],[],p()]]
        self.assertEqual(verify(data([block([0,0],t)]))["status"],"CERTIFIED")

    def test_zero_block(self):
        r=verify(data([block([0,0],[v([])])]))
        self.assertEqual(r["status"],"DEPENDENT")
        self.assertEqual(r["block_ranks"][0]["rank"],0)

    def test_row_coverage_and_cell_validity(self):
        b=[block([0,0],[v(p()),v(p(1))])]
        for rows in ([[0,0,0]],[[0,0,0],[0,0,0]],[[0,0,0],[0,0,2]]):
            with self.assertRaises(ValueError):
                verify(data(b,rows=rows))
        for cell in (["0","0","0","1"],["-1","1","0","1"]):
            with self.assertRaises(ValueError):
                verify(data(b,cell=cell))

    def test_missing_block_label(self):
        x=data([block([0,0],[v(p())])])
        x["tested_labels"].append([1,0])
        with self.assertRaises(ValueError):
            verify(x)


if __name__=="__main__":
    unittest.main()
