"""Integration smoke check; run only in a sourced ROS 2 environment."""
import json
import subprocess
import sys
import time
from pathlib import Path
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

def main():
    root=Path(__file__).resolve().parent
    payload=(root/"examples/scenario.json").read_text()
    rclpy.init()
    node=Node("ria_smoke_test")
    replies=[]
    sub=node.create_subscription(String,"/ria/assignments",lambda msg: replies.append(json.loads(msg.data)),10)
    pub=node.create_publisher(String,"/ria/scenario",10)
    child=subprocess.Popen([sys.executable,str(root/"ros2_adapter.py")])
    try:
        end=time.monotonic()+20
        while time.monotonic()<end and not replies:
            if child.poll() is not None:
                raise RuntimeError("Planner stopped")
            msg=String()
            msg.data=payload
            pub.publish(msg)
            rclpy.spin_once(node,timeout_sec=.5)
        assert replies and replies[0]["simulation_only"] is True, replies
        assert len(replies[0]["assignments"])==2, replies
        print("ROS 2 message round trip verified")
    finally:
        child.terminate()
        try:
            child.wait(timeout=5)
        except subprocess.TimeoutExpired:
            child.kill()
            child.wait()
        node.destroy_node()
        rclpy.shutdown()

if __name__=="__main__":
    main()
