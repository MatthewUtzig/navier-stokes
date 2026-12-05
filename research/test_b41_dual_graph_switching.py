"""Deterministic exact regression; no third-party dependencies."""
from fractions import Fraction as F
from random import Random
from check_b41_dual_graph_switching import check, full


def gram(R):
    return [[sum(r[i]*r[j] for r in R) for j in range(len(R[0]))]
            for i in range(len(R[0]))]


def main():
    G = [[3,1,0],[1,3,0],[0,0,3]]
    B = gram([[0,1,1]])
    assert check(G,B) == ("positive",1)
    assert full(G,B)
    G = [[2,1],[1,2]]
    B = gram([[F(4,5),F(4,5)]])
    assert check(G,B) == ("negative",2)
    assert not full(G,B)
    assert check(G,B,cap=1) == ("inconclusive",2)
    G = [[4,1,0,0],[1,4,0,0],[0,0,4,1],[0,0,1,4]]
    B = gram([[1,1,0,0],[0,0,1,1]])
    assert check(G,B) == ("positive",4)
    assert check([[1]],[[1]]) == ("negative",1)
    assert check([[2]],[[1]]) == ("positive",1)
    for bad in (([[1,2],[0,1]],[[0,0],[0,0]]), ([[1.0]],[[0]])):
        try:
            check(*bad)
        except ValueError:
            pass
        else:
            raise AssertionError("malformed matrix accepted")
    rng = Random(20261205)
    count = pos = neg = 0
    for n in range(1,7):
        for trial in range(20):
            G = [[F(0) for j in range(n)] for i in range(n)]
            for i in range(n):
                G[i][i] = F(rng.randrange(1,10))
                for j in range(i):
                    G[i][j] = G[j][i] = F(rng.choice([0,0,-2,-1,1,2]),2)
            R = [[F(rng.choice([0,0,0,1,2,3]),2) for i in range(n)]
                 for j in range(3)]
            B = gram(R)
            result, planned = check(G,B)
            expected = full(G,B)
            assert result == ("positive" if expected else "negative")
            assert planned <= (1 << n)
            count += 1
            pos += expected
            neg += not expected
    print(f"PASS: {count} exact full-enumeration comparisons ({pos} positive, {neg} negative); forest, parallel-edge, disconnected, cap, malformed cases")


if __name__ == "__main__":
    main()
