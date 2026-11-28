"""A point of source_frame in target_frame, and the rotation as roll/pitch/yaw."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('target_frame', default_value='world'),
        DeclareLaunchArgument('source_frame', default_value='object'),
        Node(package='tf2_python_capabilities_demo', executable='transform_point', output='screen',
             parameters=[{'target_frame': LaunchConfiguration('target_frame'),
                          'source_frame': LaunchConfiguration('source_frame')}]),
    ])
