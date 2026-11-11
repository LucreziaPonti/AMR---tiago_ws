import rclpy
from rclpy.node import Node

from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster

import PyKDL as kdl
import numpy as np

class FramePublisher(Node):

    def __init__(self):
        super().__init__('example_tf_broadcaster')

        self.parent_name = "base_footprint"
        self.child_name = "my_new_frame"

        # TODO (slide "Tf Broadcaster"):
        #  - create a TransformBroadcaster and store it in self.tf_broadcaster
        #  - create a timer that calls self.publish_frame at 10 Hz (every 0.1 s)

    def publish_frame(self):
        # TODO (slide "Tf Broadcaster", 2nd page):
        #  1. create a TransformStamped message
        #  2. fill the header: stamp (current time from self.get_clock()),
        #     frame_id = parent frame, child_frame_id = child frame
        #  3. translation of the child frame w.r.t. the parent: x=1.0, y=0.0, z=1.0
        #  4. orientation: a rotation of 45 deg (np.pi/4) around the X axis.
        #     Build it with PyKDL (kdl.Rotation() + DoRotX), get the quaternion
        #     with GetQuaternion() -> (x, y, z, w) and copy it into the message
        #  5. send the transform with self.tf_broadcaster.sendTransform(...)
        #  6. check the result in Rviz by adding a TF display
        pass

def main():
    rclpy.init()
    node = FramePublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    rclpy.shutdown()

if __name__ == "__main__":
    main()
