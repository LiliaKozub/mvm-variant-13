import unittest
import numpy as np
from numerical_methods import f, df, bisection, newton, secant, solve_all
from least_squares import calculate

class Tests(unittest.TestCase):
    def test_roots(self):
        for root,h in solve_all().values():
            self.assertLess(abs(root-1.5213797068045676),1e-4)
    def test_invalid(self):
        with self.assertRaises(ValueError): bisection(f,2,3)
        with self.assertRaises(ValueError): newton(lambda x:x**3-1,lambda x:3*x*x,0)
        with self.assertRaises(ValueError): secant(lambda x:x*x+1,-1,1)
    def test_projection(self):
        x,y,A,c,P,yhat,r = calculate()
        np.testing.assert_allclose(c,[1.4,.5])
        np.testing.assert_allclose(A.T@r,0,atol=1e-12)
        np.testing.assert_allclose(P@P,P,atol=1e-12)
        np.testing.assert_allclose(P.T,P,atol=1e-12)
        np.testing.assert_allclose(P@y,yhat)

if __name__ == '__main__': unittest.main()
