"""Transform a point into another frame, and show a rotation as roll/pitch/yaw."""
import math

from geometry_msgs.msg import PointStamped
import rclpy
from rclpy.node import Node
from rclpy.time import Time
import tf2_geometry_msgs  # noqa: F401  lets buffer.transform() handle geometry_msgs types
from tf2_ros import Buffer, TransformException, TransformListener
from tf_transformations import euler_from_quaternion


class TransformPoint(Node):

    def __init__(self):
        super().__init__('transform_point')
        self.target = self.declare_parameter('target_frame', 'world').value
        self.source = self.declare_parameter('source_frame', 'object').value
        self.buffer = Buffer()
        self.listener = TransformListener(self.buffer, self)
        self.create_timer(1.0, self.run)

    def run(self):
        point = PointStamped()
        point.header.frame_id = self.source  # stamp 0 = use the latest transform
        point.point.x = 0.1  # 10 cm along the x axis of the source frame
        try:
            # 1. Transform data: tf2 looks up the transform and applies it
            in_target = self.buffer.transform(point, self.target)
            # 2. Rotation between the frames: quaternion -> roll, pitch, yaw
            q = self.buffer.lookup_transform(self.target, self.source, Time()).transform.rotation
        except TransformException as e:
            self.get_logger().warn(str(e))
            return
        roll, pitch, yaw = euler_from_quaternion([q.x, q.y, q.z, q.w])  # order x, y, z, w
        p = in_target.point
        self.get_logger().info(
            f'point (0.1, 0, 0) in {self.source} = ({p.x:.3f}, {p.y:.3f}, {p.z:.3f}) in '
            f'{self.target} | rotation rpy [deg] = ({math.degrees(roll):.1f}, '
            f'{math.degrees(pitch):.1f}, {math.degrees(yaw):.1f})')


def main():
    rclpy.init()
    rclpy.spin(TransformPoint())
