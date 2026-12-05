"""Exact regressions for support-aware grouped B.41 certificates."""
import random
import unittest
from fractions import Fraction as F
from itertools import product

from b41_adaptive_index_cover import inertia, certify
from b41_support_grouped_index import verify_grouped_index as verify, _matching_bound


def point(a):
    return [[(F(v), F(v)) for v in row] for row in a]


def group(cols, tau, bad, leaves):
    return {"columns": cols, "tau": tau, "bad": bad, "leaves": leaves}


def check(d, y, b, mu):
    n, m = len(d), len(y[0])
    h = [[(1-mu)*d[i]*(i == j) -
          sum(y[i][k]*y[j][k] for k in range(m))
          for j in range(n)] for i in range(n)]
    return inertia(h)[0] >= n-b


class GroupedIndexTests(unittest.TestCase):
    def test_connected_chain_local_load(self):
        y = [[(F(39,100), F(41,100)) if i in (j,j+1) else (0,0)
              for j in range(3)] for i in range(4)]
        groups = [group([j], F(2,5), 0, [""]) for j in range(3)]
        self.assertTrue(verify([1]*4, y, 0, F(1,5), groups))
        self.assertFalse(verify([1]*4, y, 0, F(21,100), groups))
        # Sum of three thresholds exceeds one, but maximum row load is 4/5.
        for choices in product([0,1], repeat=6):
            it = iter(choices)
            z = [[v[next(it)] if v != (0,0) else 0 for v in row] for row in y]
            self.assertTrue(check([1]*4, z, 0, F(1,5)))

    def test_hall_deficiency_rank_slack(self):
        y = point([[100,100,100,0,0],
                   [100,-100,50,F(1,5),0],
                   [0,0,0,F(1,5),F(1,5)],
                   [0,0,0,0,F(1,5)]])
        groups = [group([j],0,1,[]) for j in range(3)]
        groups += [group([j],F(1,4),0,[""]) for j in (3,4)]
        self.assertTrue(verify([1]*4,y,2,F(1,2),groups))
        self.assertFalse(verify([1]*4,y,1,F(1,2),groups))
        self.assertTrue(check([1]*4,[[v[0] for v in row] for row in y],2,F(1,2)))

    def test_matching_against_exhaustive_dp(self):
        rng = random.Random(20261205)
        for _ in range(200):
            n = rng.randint(1,6)
            supports = [tuple(i for i in range(n) if rng.randrange(2))
                        for _ in range(rng.randint(0,6))]
            budgets = [rng.randint(0,len(s)) for s in supports]
            states = {0}
            for support, budget in zip(supports,budgets):
                for _ in range(budget):
                    states |= {mask | (1<<i) for mask in states
                               for i in support if not mask & (1<<i)}
            self.assertEqual(_matching_bound(supports,budgets,n),
                             max(mask.bit_count() for mask in states))

    def test_adaptive_group_and_column_order(self):
        local = [[(-2,2),(0,0)],[(1,1),(F(1,4),F(1,4))]]
        rec = certify([1,1],local,F(99,100),1)
        self.assertEqual(rec["status"],"CERTIFIED")
        y = [[local[0][0],(0,0),local[0][1]],
             [local[1][0],(0,0),local[1][1]],
             [(0,0),(F(1,4),F(1,4)),(0,0)]]
        groups = [group([0,2],F(99,100),1,rec["leaves"]),
                  group([1],F(1,2),0,[""])]
        self.assertTrue(verify([1]*3,y,1,F(1,100),groups))
        groups[0]["leaves"] = rec["leaves"][:-1]
        self.assertFalse(verify([1]*3,y,1,F(1,100),groups))

    def test_rank_only_zero_support_and_no_columns(self):
        y = point([[100,0],[100,0]])
        self.assertTrue(verify([1,1],y,1,F(9,10),
                               [group([0],0,1,[]),group([1],0,0,[])]))
        self.assertFalse(verify([1,1],y,1,F(9,10),
                                [group([0],0,0,[]),group([1],0,0,[])]))
        self.assertTrue(verify([1,2],[[],[]],0,F(9,10),[]))

    def test_incomplete_duplicate_invalid_and_threshold_equality(self):
        y = point([[1,0],[0,0]])
        with self.assertRaises(ValueError):
            verify([1,1],y,0,F(1,2),[group([0],F(1,2),0,[""])])
        with self.assertRaises(ValueError):
            verify([1,1],y,0,F(1,2),
                   [group([0],F(1,2),0,[""]),group([0],0,1,[])])
        with self.assertRaises(ValueError):
            verify([1,1],y,0,F(1,2),
                   [group([False,1],0,1,[])])
        self.assertFalse(verify([1],point([[F(1,2)]]),0,F(3,4),
                                [group([0],F(1,4),0,[""])]))

    def test_random_interval_groups(self):
        rng = random.Random(120512)
        accepted = 0
        for _ in range(100):
            n,m = 4,3
            d = [rng.randint(1,3) for i in range(n)]
            y = [[(F(0),F(0)) for _ in range(m)] for _ in range(n)]
            groups = []
            for j in range(m):
                support = rng.sample(range(n),rng.randint(1,2))
                for i in support:
                    mid = F(rng.randint(-4,4),8)
                    y[i][j] = (mid-F(1,100),mid+F(1,100))
                if rng.randrange(4) == 0:
                    groups.append(group([j],0,1,[]))
                else:
                    groups.append(group([j],F(1,3),0,[""]))
            b,mu = 2,F(1,5)
            if not verify(d,y,b,mu,groups):
                continue
            accepted += 1
            live = [(i,j) for i in range(n) for j in range(m) if y[i][j] != (0,0)]
            for choices in product([0,1],repeat=len(live)):
                z = [[F(0)]*m for _ in range(n)]
                for (i,j),side in zip(live,choices):
                    z[i][j] = y[i][j][side]
                self.assertTrue(check(d,z,b,mu))
        self.assertGreaterEqual(accepted,20)


if __name__ == "__main__":
    unittest.main()
