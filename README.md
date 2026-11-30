# tf2_python_capabilities_demo

Short Python examples of tf2 for ROS 2 Jazzy, used with the TF2 slides
(ros2_i_training: Basics → TF2) and the
[Frame Editor exercise](https://github.com/ROS-Industrial-Session-B/root_project_session_B/blob/main/exercices/01_tf_urdf/frame_editor.md).

| Script | Launch file | Shows |
| --- | --- | --- |
| [`static_broadcaster.py`](tf2_python_capabilities_demo/static_broadcaster.py) | `static.launch.py` | A fixed frame (`fixture`), published once on `/tf_static` |
| [`dynamic_broadcaster.py`](tf2_python_capabilities_demo/dynamic_broadcaster.py) | `dynamic.launch.py` | A moving frame (`object`), published at 10 Hz on `/tf` |
| [`listener.py`](tf2_python_capabilities_demo/listener.py) | `listener.launch.py` | Where is a frame, expressed in another frame? |
| [`transform_point.py`](tf2_python_capabilities_demo/transform_point.py) | `transform_point.launch.py` | Transform a point into another frame (`tf2_geometry_msgs`), rotation as roll/pitch/yaw (`tf_transformations`) |

## Build

In the `src/` folder of your workspace (e.g. the session B root project):

```bash
git clone git@github.com:ROS-Industrial-Session-B/tf2_python_capabilities_demo.git
cd ..
rosdep install --from-paths src/tf2_python_capabilities_demo --ignore-src -y
colcon build --symlink-install --packages-select tf2_python_capabilities_demo
source install/setup.bash
```

## 1. Start a robot cell (frames from robot_state_publisher)

Start one of the mocked cells of the session B root project, for example the UR5e cell:

```bash
ros2 launch simple_ur_cell_bringup start_cell.launch.py use_mock_hardware:=true launch_rviz:=false
```

The UR5e, FR3 and Piper H cells start at the frame `world`; the GP50 cell starts at `base_link`
(add `parent_frame:=base_link` to the commands below).

Start `rviz2`, set the fixed frame to `world`, and add the **TF** and **RobotModel**
(topic `/robot_description`) displays.

## 1. Add frames by hand: the Frame Editor

See the [Frame Editor exercise](https://github.com/ROS-Industrial-Session-B/root_project_session_B/blob/main/exercices/01_tf_urdf/frame_editor.md).


Add a frame `object_2` with parent `world`.

## 3. Add frames from Python

One terminal per command:

```bash
# A fixed frame on the table
ros2 launch tf2_python_capabilities_demo static.launch.py parent_frame:=table
# A frame that turns around the robot's tool
ros2 launch tf2_python_capabilities_demo dynamic.launch.py parent_frame:=tool0
# Where is the moving object, seen from the robot base?
ros2 launch tf2_python_capabilities_demo listener.launch.py target_frame:=base_link source_frame:=object
# A point 10 cm in front of the object, in the table frame
ros2 launch tf2_python_capabilities_demo transform_point.launch.py target_frame:=table source_frame:=object
```

Change the fixed frame's pose (x, y, z in m, yaw in rad):

```bash
ros2 run tf2_python_capabilities_demo static_broadcaster --ros-args -p parent_frame:=table -p x:=0.2 -p yaw:=1.57
```

The frames you made with the Frame Editor work as well, e.g. `source_frame:=my_frame`.

## 4. Inspect with the tf2 tools

```bash
ros2 run tf2_ros tf2_echo base_link object     # one transform, continuously
ros2 run tf2_ros tf2_monitor                   # rate and delay of every frame (10 s)
ros2 run tf2_tools view_frames                 # the whole tree as frames_<date>.pdf
ros2 topic info /tf_static --verbose           # durability: TRANSIENT_LOCAL
ros2 topic echo /tf                            # the raw messages
```

## Try this

1. Stop `static.launch.py`, then start `listener.launch.py source_frame:=fixture` again. Why is
   `fixture` gone for the new listener, although it was "static"?
2. In `view_frames`, which edges come from `robot_state_publisher`, which from the Frame Editor,
   and which from this package?
3. Start `dynamic.launch.py` twice with the same `child_frame` but different `parent_frame`s.
   What happens to the tree?
