"""A moving frame on /tf. Example: ros2 launch tf2_python_capabilities_demo dynamic.launch.py parent_frame:=table"""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('parent_frame', default_value='world'),
        DeclareLaunchArgument('child_frame', default_value='object'),
        Node(package='tf2_python_capabilities_demo', executable='dynamic_broadcaster', output='screen',
             parameters=[{'parent_frame': LaunchConfiguration('parent_frame'),
                          'child_frame': LaunchConfiguration('child_frame')}]),
    ])
