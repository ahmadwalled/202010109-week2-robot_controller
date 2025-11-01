# Robot Controller Package - Week 2 (ROS2 Jazzy)

## Overview
This project implements a simple robot controller with three nodes:
- **status_publisher**: Publishes robot status every 2 seconds on `/robot/status`
- **command_subscriber**: Listens to `/robot/command` and logs `start`, `stop`, `reset`
- **velocity_publisher**: Publishes velocity commands on `/cmd_vel`

## Build Instructions
```bash
cd ~/robot_project_ws
colcon build --symlink-install
source install/setup.bash

