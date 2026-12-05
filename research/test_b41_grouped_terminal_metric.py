"""Exact tests for the anisotropic grouped terminal metric."""
import random
import unittest
from fractions import Fraction as F
from itertools import product

from b41_adaptive_index_cover import inertia
from b41_support_grouped_index import verify_grouped_index
from b41_grouped_terminal_metric import grouped_terminal_metric as metric


def group(cols,tau,bad,leaves):
    return {"columns":cols,"tau":tau,"bad":bad,"leaves":leaves}


def eye(n,weights=None):
    return tuple(tuple(F(weights[i] if weights is not None else 1) if i==j
                       else F(0) for j in range(n)) for i in range(n))


def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),F(0))


class GroupedTerminalTests(unittest.TestCase):
    def test_chain_anisotropy(self):
        y = [[(F(39,100),F(41,100)) if i in (j,j+1) else (0,0)
              for j in range(3)] for i in range(4)]
        g = [group([j],F(2,5),0,[""]) for j in range(3)]
        result = metric([1]*4,y,g,eye(4))
        self.assertEqual(result["metric"],eye(4,[F(3,5),F(1,5),F(1,5),F(3,5)]))
        self.assertTrue(verify_grouped_index([1]*4,y,0,F(1,5),g))
        self.assertFalse(verify_grouped_index([1]*4,y,0,F(21,100),g))

    def test_overloaded_free_coordinate_and_exact_terminal_vertices(self):
        y = [[(F(59,100),F(61,100)) if i==0 else
              (F(9,100),F(11,100)) if i==j+1 else (0,0)
              for j in range(3)] for i in range(4)]
        g = [group([j],F(2,5),0,[""]) for j in range(3)]
        j = [[0]+list(row) for row in eye(3)]
        self.assertIsNone(metric([1]*4,y,g,j))
        self.assertFalse(verify_grouped_index([1]*4,y,1,F(1,100),g))
        result = metric([1]*4,y,g,j,excluded=[0])
        self.assertEqual(result["metric"],eye(3,[F(3,5)]*3))
        self.assertEqual(result["rank_bound"],1)
        for signs in product([0,1],repeat=6):
            it = iter(signs)
            z = [[v[next(it)] if v!=(0,0) else 0 for v in row] for row in y]
            h = [[F(i==j)-dot(z[i],z[j]) for j in range(4)] for i in range(4)]
            self.assertLess(h[0][0],0)  # nonpositive on the free graph
            s = [[h[i+1][j+1]-h[i+1][0]*h[0][j+1]/h[0][0]-
                  result["metric"][i][j] for j in range(3)] for i in range(3)]
            self.assertEqual(inertia(s)[1],0)  # terminal supremum >= receipt

    def test_matching_shared_excluded_coordinate(self):
        y = [[(2,2)],[(0,0)]]
        g = [group([0],0,1,[])]
        # One local bad constraint and one singleton exclusion, same row.
        result = metric([1,2],y,g,[[0,1]],excluded=[0])
        self.assertEqual(result["rank_bound"],1)
        self.assertEqual(result["metric"],((F(2),),))
        self.assertIsNone(metric([1,2],y,g,[[0,1]],excluded=[1]))
        self.assertIsNone(metric([1,2],y,g,[[1,0]],excluded=[0]))

    def test_free_graph_quotient(self):
        d = [2,3,5]
        j = [[1,0,F(-1,2)],[0,1,F(1,3)]]
        v = [F(1,2),F(-1,3),1]
        y = [[(10*t,10*t)] for t in v]
        g = [group([0],0,1,[])]
        result = metric(d,y,g,j)
        self.assertEqual(result["metric"],((F(64,35),F(6,35)),
                                           (F(6,35),F(99,35))))
        self.assertLess(dot([F(d[i])*v[i] for i in range(3)],v)-
                        (10*dot(v,v))**2,0)
        self.assertEqual([dot(row,v) for row in j],[0,0])

    def test_malformed_and_incomplete(self):
        y = [[(0,0)],[(0,0)]]
        g = [group([0],0,0,[])]
        for excluded in ([0,0],[2],[False]):
            with self.assertRaises(ValueError):
                metric([1,1],y,g,[[0,1]],excluded)
        with self.assertRaises(ValueError):
            metric([1,1],y,g,[[1]])
        with self.assertRaises(ValueError):
            metric([1,1],y,g,[[1,0.1]])
        with self.assertRaises(ValueError):
            metric([1,1],y,[],[[1,0]])
        self.assertIsNone(metric([1,1],y,g,[[0,0]]))

    def test_random_exact_weighted_minima(self):
        rng = random.Random(20261205)
        for _ in range(100):
            d = [F(rng.randint(1,9),rng.randint(1,5)) for i in range(4)]
            l = [[F(rng.randint(-4,4),5) for k in range(2)] for i in range(2)]
            j = [[F(i==k) for k in range(2)]+[-t for t in l[i]]
                 for i in range(2)]
            v = [l[i][:] for i in range(2)]+[[1,0],[0,1]]
            y = [[(10*t,10*t) for t in row] for row in v]
            r = metric(d,y,[group([0,1],0,2,[])],j)
            c = r["metric"]
            z = [F(rng.randint(-5,5),7) for _ in range(2)]
            cz = [dot(row,z) for row in c]
            xstar = [dot([j[p][i] for p in range(2)],cz)/d[i] for i in range(4)]
            self.assertEqual([dot(row,xstar) for row in j],z)
            minimum = dot(z,cz)
            self.assertEqual(sum(d[i]*xstar[i]**2 for i in range(4)),minimum)
            u = [F(rng.randint(-5,5),3) for _ in range(2)]
            x = [z[i]+dot(l[i],u) for i in range(2)]+u
            self.assertEqual([dot(row,x) for row in j],z)
            self.assertGreaterEqual(sum(d[i]*x[i]**2 for i in range(4)),minimum)

    def test_nonpositive_retained_weight(self):
        y = [[(F(1,4),F(1,4))],[(0,0)]]
        g = [group([0],1,0,[""])]
        self.assertIsNone(metric([1,1],y,g,[[0,1]]))
        self.assertEqual(metric([1,1],y,g,[[0,1]],excluded=[0])["metric"],((F(1),),))


if __name__ == "__main__":
    unittest.main()
