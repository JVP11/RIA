import json
import unittest
from ros2_adapter import plan_message

class AdapterTests(unittest.TestCase):
    def test_assignment_message(self):
        output = json.loads(plan_message(json.dumps({
            "robots":[{"name":"r1","x":0,"y":0}],
            "tasks":[{"name":"a","x":1,"y":0},{"name":"b","x":2,"y":0}]
        })))
        self.assertTrue(output["simulation_only"])
        self.assertEqual(output["assignments"],[{"robot":"r1","task":"a","distance":1.0}])
        self.assertEqual(output["unassigned"],["b"])
    def test_bad_workspace(self):
        with self.assertRaises(ValueError):
            plan_message('{"robots":[{"name":"r","x":-1,"y":0}],"tasks":[]}')
