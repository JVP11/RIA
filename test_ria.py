import unittest
from ria import Robot, Task, allocate
class AllocationTests(unittest.TestCase):
    def test_nearest(self):
        self.assertEqual(allocate([Robot("a",0,0),Robot("b",8,8)],[Task("x",9,8)]),[("b","x",1.0)])
    def test_bounds(self):
        with self.assertRaises(ValueError):
            allocate([Robot("a",11,0)],[])
    def test_no_double_assignment(self):
        self.assertEqual(len(allocate([Robot("a",0,0)],[Task("x",1,0),Task("y",2,0)])),1)
    def test_tie(self):
        self.assertEqual(allocate([Robot("b",1,0),Robot("a",1,0)],[Task("x",0,0)])[0][0],"a")
