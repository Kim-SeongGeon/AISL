"""Synthetic unit tests only; no real SemanticKITTI or SlideSLAM performance evidence."""
import unittest
from uncertainty_relation_gate import Obj, relation_gate
LOW=((.0025,0,0),(0,.0025,0),(0,0,.0025))
HIGH=((.16,0,0),(0,.16,0),(0,0,.16))

class Tests(unittest.TestCase):
    def test_se3_invariant(self):
        result=relation_gate(Obj((0,0,0),LOW,'car'),Obj((3,0,0),LOW,'pole'),
                             Obj((10,1,0),LOW,'car'),Obj((10,4,0),LOW,'pole'))
        self.assertEqual(result[1],0)
        self.assertTrue(result[0])
    def test_uncertainty(self):
        args=(Obj((0,0,0),LOW),Obj((3,0,0),LOW))
        self.assertFalse(relation_gate(*args,Obj((0,0,0),LOW),Obj((3.7,0,0),LOW))[0])
        self.assertTrue(relation_gate(*args,Obj((0,0,0),HIGH),Obj((3.7,0,0),HIGH))[0])
    def test_missing_covariance(self):
        r=relation_gate(Obj((0,0,0)),Obj((3,0,0)),Obj((0,0,0)),Obj((3.5,0,0)))
        self.assertFalse(r[0])
        self.assertEqual(r[3],"fixed_fallback")
    def test_category(self):
        r=relation_gate(Obj((0,0,0),LOW,'car'),Obj((3,0,0),LOW,'pole'),
                        Obj((0,0,0),LOW,'tree'),Obj((3,0,0),LOW,'pole'))
        self.assertFalse(r[0])
    def test_bad_covariance(self):
        bad=((1,2,0),(2,1,0),(0,0,1))
        with self.assertRaises(ValueError):
            relation_gate(Obj((0,0,0),bad),Obj((3,0,0),LOW),
                          Obj((0,0,0),LOW),Obj((3,0,0),LOW))
    def test_degenerate(self):
        r=relation_gate(Obj((0,0,0),LOW),Obj((0,0,0),LOW),
                        Obj((0,0,0),LOW),Obj((2,0,0),LOW))
        self.assertFalse(r[0])
        self.assertEqual(r[3],"degenerate_fallback")

if __name__=="__main__":
    unittest.main()
