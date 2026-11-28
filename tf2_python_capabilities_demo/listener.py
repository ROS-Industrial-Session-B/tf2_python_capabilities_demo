"""Print where a frame is, expressed in another frame, once per second."""
import rclpy
from rclpy.node import Node
from rclpy.time import Time
from tf2_ros import Buffer, TransformException, TransformListener


class Listener(Node):

    def __init__(self):
        super().__init__('listener')
        self.target = self.declare_parameter('target_frame', 'world').value
        self.source = self.declare_parameter('source_frame', 'object').value
        self.buffer = Buffer()  # this node's own copy of the TF tree (last 10 s)
        self.listener = TransformListener(self.buffer, self)  # fills it from /tf and /tf_static
        self.create_timer(1.0, self.lookup)

    def lookup(self):
        try:
            # Time() = the latest available. The two frames need not be directly connected
            t = self.buffer.lookup_transform(self.target, self.source, Time())
        except TransformException as e:
            self.get_logger().warn(str(e))  # e.g. a frame that nobody publishes (yet)
            return
        p = t.transform.translation
        self.get_logger().info(
            f'{self.source} in {self.target}: x={p.x:.3f} y={p.y:.3f} z={p.z:.3f}')


def main():
    rclpy.init()
    rclpy.spin(Listener())
