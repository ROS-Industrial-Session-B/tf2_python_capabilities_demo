"""Publish one moving frame on /tf: it turns on a circle around its parent frame."""
import math

from geometry_msgs.msg import TransformStamped
import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster


class DynamicBroadcaster(Node):

    def __init__(self):
        super().__init__('dynamic_broadcaster')
        self.parent = self.declare_parameter('parent_frame', 'world').value
        self.child = self.declare_parameter('child_frame', 'object').value
        self.broadcaster = TransformBroadcaster(self)
        self.create_timer(0.1, self.publish)  # 10 Hz: a moving frame is published again and again

    def publish(self):
        now = self.get_clock().now()
        angle = 0.5 * now.nanoseconds * 1e-9  # 0.5 rad/s

        t = TransformStamped()
        t.header.stamp = now.to_msg()  # every transform on /tf has a timestamp
        t.header.frame_id = self.parent
        t.child_frame_id = self.child
        t.transform.translation.x = 0.3 * math.cos(angle)
        t.transform.translation.y = 0.3 * math.sin(angle)
        t.transform.translation.z = 1.0
        t.transform.rotation.w = 1.0  # no rotation
        self.broadcaster.sendTransform(t)


def main():
    rclpy.init()
    rclpy.spin(DynamicBroadcaster())
