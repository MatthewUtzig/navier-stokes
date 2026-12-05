import unittest
from fractions import Fraction

from multiband_spectral_debt import spectral_debt_at_mean, uniform_spectral_debt


def band(mass, lo, hi):
    return {"mass":mass,"lo":lo,"hi":hi}


class MultibandTests(unittest.TestCase):
    def setUp(self):
        self.bands = [band("1/10",0,1),band("1/10",5,None)]

    def test_two_band_sharp_fixed_mean(self):
        result = spectral_debt_at_mean(2,self.bands)
        self.assertEqual(result["shift"],"7/4")
        self.assertEqual(result["band_atoms"],["1","5"])
        self.assertEqual(result["variance"],"21/20")
        self.assertEqual(result["debt"],"21/40")
        self.assertGreater(Fraction(result["debt"]),Fraction(2,5))
        self.assertEqual(uniform_spectral_debt(2,2,self.bands,"7/4"),"21/40")

    def test_uniform_mean_range(self):
        lower = Fraction(uniform_spectral_debt("19/10","21/10",self.bands,"7/4"))
        self.assertEqual(lower,Fraction(33,70))
        self.assertGreater(lower,Fraction(8,21))
        for j in range(21):
            q = Fraction(19,10)+Fraction(j,100)
            actual = Fraction(spectral_debt_at_mean(str(q),self.bands)["debt"])
            self.assertLessEqual(lower,actual)
        self.assertEqual(uniform_spectral_debt("19/10","21/10",self.bands,"7/4",2),"33/35")

    def test_three_band_sharp(self):
        bands = [band("1/5",0,1),band("1/5",3,4),band("1/10",8,None)]
        result = spectral_debt_at_mean(4,bands)
        self.assertEqual(result["shift"],"22/5")
        self.assertEqual(result["band_atoms"],["1","4","8"])
        self.assertEqual(result["remainder_mass"],"1/2")
        self.assertEqual(result["variance"],"87/25")
        self.assertEqual(result["debt"],"87/100")
        self.assertEqual(spectral_debt_at_mean(4,list(reversed(bands))),result)

    def test_full_mass_flat_mean_segment(self):
        bands = [band("1/2",0,1),band("1/2",3,4)]
        result = spectral_debt_at_mean(2,bands)
        self.assertEqual(result["band_atoms"],["1","3"])
        self.assertEqual(result["debt"],"1/2")
        self.assertEqual(spectral_debt_at_mean("3/2",bands)["band_atoms"],["0","3"])
        self.assertEqual(spectral_debt_at_mean("5/2",bands)["band_atoms"],["1","4"])
        for q in (1,3):
            with self.subTest(q=q), self.assertRaises(ValueError):
                spectral_debt_at_mean(q,bands)

    def test_no_bands_or_one_band(self):
        self.assertEqual(spectral_debt_at_mean(5,[])["debt"],"0")
        self.assertEqual(uniform_spectral_debt(1,2,[],1),"0")
        self.assertEqual(spectral_debt_at_mean(5,[band(1,0,None)])["debt"],"0")
        self.assertEqual(spectral_debt_at_mean(5,[band(1,5,5)])["debt"],"0")

    def test_independent_feasible_grid(self):
        bands = [band("1/4",0,1),band("1/4",3,4)]
        sharp = Fraction(spectral_debt_at_mean(2,bands)["debt"])
        candidates=[]
        for i in range(5):
            for j in range(5):
                x=Fraction(i,4)
                y=3+Fraction(j,4)
                z=(2-(x+y)/4)*2
                second=(x*x+y*y)/4+z*z/2
                candidates.append((second-4)/2)
        self.assertEqual(sharp,min(candidates))

    def test_bad_shift_still_safe(self):
        self.assertEqual(uniform_spectral_debt(2,2,self.bands,100),"0")
        with self.assertRaises(ValueError):
            uniform_spectral_debt(2,1,self.bands,1)
        with self.assertRaises(ValueError):
            uniform_spectral_debt(1,2,self.bands,-1)

    def test_invalid_bands(self):
        for bands in ([band("1/2",0,2),band("1/2",2,3)],
                      [band("1/2",0,None),band("1/2",3,4)],
                      [band("3/4",0,1),band("3/4",3,4)],
                      [band(0,0,1)],[band(True,0,1)],
                      [band("1/2",0,1.0)],[band("1/2",3,2)]):
            with self.subTest(bands=bands), self.assertRaises(ValueError):
                spectral_debt_at_mean(2,bands)
        with self.assertRaises(ValueError):
            spectral_debt_at_mean(0,self.bands)


if __name__ == "__main__":
    unittest.main()
