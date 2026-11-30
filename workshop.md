## 1. Python TF Listener

add frame object_1 with parent world
and a frame object_2 with parent object_1


Visualize the TFs in RViz.
(See add TF)


build and source the tf2_python_capabilities_demo package.

Check the listener script

and run it:

ros2 launch tf2_python_capabilities_demo listener.launch.py target_frame:=world source_frame:=object_2


Modify the position of the frames from the rqt frame editor


## 2 Python static publisher

Add the fixture TF:

```sh
ros2 launch tf2_python_capabilities_demo static.launch.py
```

When you stop the process, you still see the fixture TF:



## 3 Python dynamic publisher


ros2 launch tf2_python_capabilities_demo  dynamic.launch.py parent_frame:=object_2  child_frame:=object_3


Add tf_dynamic_broadcaster screencast