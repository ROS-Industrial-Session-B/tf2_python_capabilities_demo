"""Publish one fixed frame on /tf_static."""
import math

from geometry_msgs.msg import TransformStamped
import rclpy
from rclpy.node import Node
from tf2_ros import StaticTransformBroadcaster


class StaticBroadcaster(Node):

    def __init__(self):
        super().__init__('static_broadcaster')
        parent = self.declare_parameter('parent_frame', 'world').value
        child = self.declare_parameter('child_frame', 'fixture').value
        yaw = self.declare_parameter('yaw', 0.785).value  # rotation around z [rad]

        t = TransformStamped()
        t.header.stamp = self.get_clock().now().to_msg()
        t.header.frame_id = parent
        t.child_frame_id = child
        t.transform.translation.x = self.declare_parameter('x', 0.5).value
        t.transform.translation.y = self.declare_parameter('y', 0.0).value
        t.transform.translation.z = self.declare_parameter('z', 0.2).value
        # Quaternion of a rotation around z only (see transform_point.py for roll/pitch/yaw)
        t.transform.rotation.z = math.sin(yaw / 2)
        t.transform.rotation.w = math.cos(yaw / 2)

        # Sent once. The node must keep running: late subscribers get /tf_static from it
        self.broadcaster = StaticTransformBroadcaster(self)
        self.broadcaster.sendTransform(t)
        self.get_logger().info(f'{parent} -> {child} published once on /tf_static')


def main():
    rclpy.init()
    rclpy.spin(StaticBroadcaster())
