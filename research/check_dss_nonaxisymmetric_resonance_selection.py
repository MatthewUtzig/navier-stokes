#!/usr/bin/env python3
"""Integer Clebsch-Gordan degree audit for the filtered 3D pressure expansion."""

def product_degrees(l1,l2):
    return range(abs(l1-l2),l1+l2+1)

def check(max_order=12):
    assert max_order>=2
    for n in range(2,max_order+1):
        resonance=2*n+1
        # Leading degree-one field crossed with W_n (max degree 2n-1).
        assert max(product_degrees(1,2*n-1))==2*n
        # W_1 is the exceptional degree-two correction.
        for i in range(1,n):
            j=n-i
            li=2 if i==1 else 2*i-1
            lj=2 if j==1 else 2*j-1
            assert max(product_degrees(li,lj))==li+lj
            assert li+lj<resonance,(n,i,j,li,lj,resonance)
        assert 2*n<resonance
    print(f'PASS: all Clebsch-Gordan product bounds through order {max_order}')
    print('PASS: generated 3D source sectors satisfy L <= 2n < 2n+1')
    print('Scope: assumes angular filtration; extra homogeneous modes remain open')

if __name__=='__main__': check()
