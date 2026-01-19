# ROS 2 Wall Follower (Gazebo Simulation)

## Overview
This repository implements a **LiDAR-based wall-following algorithm** for a custom differential-drive robot using **ROS 2**, **Gazebo Sim**, and **Python**.

The project focuses on **geometric perception**, **reactive control**, and **controller tuning**, without relying on high-level navigation stacks such as Nav2.

## 🎥 Demo Video

[![Wall Follower Demo](https://img.youtube.com/vi/sGm0RywxORE/0.jpg)](https://youtu.be/sGm0RywxORE)

▶ Click the image to watch the full 2-minute demonstration on YouTube.

---

## Key Features

- Custom mobile robot simulated in Gazebo
- GPU LiDAR sensor with realistic noise model
- Geometry-based wall-following control
- Stable behavior around corners and discontinuities
- Recovery logic for wall loss
- Emergency front-obstacle handling
- Empirically tuned control parameters
- Custom Gazebo world for validation

---

## Wall Following Algorithm

### Perception
- Processes raw `sensor_msgs/LaserScan`
- Extracts distance measurements at:
  - 90° (wall distance)
  - 60° (look-ahead distance)
- Uses angular filtering instead of hardcoded indices
- Handles `inf` and `nan` values safely

### Control Logic
- Computes look-ahead wall angle using geometry
- Estimates perpendicular distance to the wall
- Calculates distance error relative to desired wall offset
- Applies continuous angular correction with velocity saturation
- Reduces linear velocity during aggressive corrections

### Safety & Recovery
- Front obstacle override to prevent collisions
- Wall-loss detection and recovery turning behavior

---

## System Architecture

Gazebo World
↓
GPU LiDAR
↓
LaserScan Processing
↓
Wall-Following Controller
↓
cmd_vel
↓
Differential Drive Plugin

---

## Robot & Simulation

- Differential drive base with caster wheel
- Physically accurate inertia models (Xacro macros)
- Tuned friction parameters for stability
- ROS–Gazebo communication via `ros_gz_bridge`
- Full launch pipeline with RViz visualization

---

## Repository Structure

.

├── urdf/

│ ├── my_robo_v0.urdf.xacro

│ ├── lidar.xacro

│ ├── inertia_descriptions.xacro

│ └── materials.xacro

├── worlds/

│ └── wall_follower.sdf

├── src/

│ └── wall_follower_node.py

├── launch/

│ └── simulation.launch.xml

└── config/

└── gazebo_bridge.yaml


---

## How to Run

```bash
colcon build
source install/setup.bash
ros2 launch program_bringup simulation.launch.xml
ros2 run <package_name> wall_follower_node
Concepts Demonstrated
```

## Concepts Demonstrated

 LiDAR geometry and angular reasoning
 
 Reactive control design
 
 Parameter tuning in simulation
 
 URDF/Xacro modular modeling
 
 Gazebo physics debugging
 
 ROS 2 node architecture

## Future Work

PID-based wall control

Behavior arbitration with obstacle avoidance

ros2_control integration

Real robot deployment

## Author

# Chirag Gujrathi
Robotics Engineering | ROS 2 | Autonomous Systems
