![RIA — COGNITIVE ROBOTICS](portfolio-media/jvp-header.svg)

> Concept exploration; implementation maturity not independently verified.

# RIA

Cognitive robotics exploration integrating multi-agent planning, ROS 2 and Gazebo, with an emphasis on simulation-first development.

## Intended architecture

Planner → simulation → review → approved execution

The wider robotics architecture describes a research direction. Autonomous execution, code generation and continuous improvement are intended capabilities, not verified features.

## Implemented prototype

`ria.py` implements deterministic greedy task allocation between simulated robots and inspection tasks, with workspace bounds and duplicate-ID validation. Each robot receives at most one task per round. Run `python ria.py` or `python -m unittest discover -v`. The planner uses no flight controller, external commands or real-world actuation. It is not globally optimal and ROS 2 message adapter is available; the ROS 2 Jazzy message round-trip has passed CI; Gazebo integration remains unverified.

[![Verify](https://github.com/JVP11/RIA/actions/workflows/verify.yml/badge.svg)](https://github.com/JVP11/RIA/actions/workflows/verify.yml)

## ROS 2 simulation adapter

With a sourced ROS 2 installation containing rclpy and std_msgs, run `python ros2_adapter.py`. It listens for JSON String messages on /ria/scenario and publishes assignment proposals on /ria/assignments. See examples/scenario.json for a sample input. In a separate terminal use `ros2 topic echo /ria/assignments` and publish the sample as a std_msgs/msg/String message. No commands are sent to physical robots; this is a simulation-only planning interface.

`python -m unittest discover -v` checks the pure Python message conversion and allocator. The ROS 2 Jazzy message round-trip passed [CI](https://github.com/JVP11/RIA/actions/runs/47272310734). This does not verify Gazebo or physical robot operation.

## ROS 2 integration check

Run `python3 ros2_smoke.py` in a sourced ROS 2 Jazzy environment. The check launches the planner, publishes the sample scenario and verifies its response. [ROS 2 CI results](https://github.com/JVP11/RIA/actions/workflows/ros2.yml). This tests messages, not Gazebo or physical robot control.
