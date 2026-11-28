"""A fixed frame on /tf_static. Example: ros2 launch tf2_python_capabilities_demo static.launch.py parent_frame:=table"""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('parent_frame', default_value='world'),
        DeclareLaunchArgument('child_frame', default_value='fixture'),
        Node(package='tf2_python_capabilities_demo', executable='static_broadcaster', output='screen',
             parameters=[{'parent_frame': LaunchConfiguration('parent_frame'),
                          'child_frame': LaunchConfiguration('child_frame')}]),
    ])
