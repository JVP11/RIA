"""ROS 2 simulation adapter: assignment messages only, no actuation."""
import json
from ria import Robot, Task, allocate

def plan_message(payload):
    data = json.loads(payload)
    robots = [Robot(**item) for item in data["robots"]]
    tasks = [Task(**item) for item in data["tasks"]]
    assignments = allocate(robots, tasks)
    return json.dumps({"simulation_only": True, "assignments": [
        {"robot": r, "task": t, "distance": d} for r,t,d in assignments
    ], "unassigned": sorted(set(t.name for t in tasks)-set(t for _,t,_ in assignments))})

def main():
    import rclpy
    from rclpy.node import Node
    from std_msgs.msg import String
    class Planner(Node):
        def __init__(self):
            super().__init__("ria_simulation_planner")
            self.output = self.create_publisher(String, "/ria/assignments", 10)
            self.sub = self.create_subscription(String, "/ria/scenario", self.on_scenario, 10)
        def on_scenario(self, message):
            output = String()
            try:
                output.data = plan_message(message.data)
            except (ValueError, TypeError, KeyError, AttributeError) as exc:
                output.data = json.dumps({"simulation_only": True, "error": str(exc)})
            self.output.publish(output)
    rclpy.init()
    node = Planner()
    try:
        rclpy.spin(node)
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == "__main__":
    main()
