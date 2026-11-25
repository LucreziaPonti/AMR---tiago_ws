import rclpy
from rclpy.node import Node
import numpy as np
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster, TransformException
from tf2_ros.buffer import Buffer
from tf2_ros.transform_listener import TransformListener
from PyKDL import Frame, Vector, Rotation

class ArucoGraspBroadcaster(Node):

    def __init__(self):
        super().__init__('aruco_grasp_broadcaster')

        self.robot_base_frame = "base_link"
        self.camera_frame = "head_front_camera_rgb_optical_frame"
        self.frame_target_name = "aruco_marker_frame_target"
        self.frame_approach_name = "aruco_marker_frame_approach"

        self.frame_aruco = None  # camera -> marker (PyKDL Frame), set by get_aruco_callback
        self.t_base = None       # base_link -> camera (TransformStamped), set by timer_tf_base

        # TODO (slides "Task 2: Broadcast TFs" and "Task 2: Broadcast TFs (Hints)"):
        #  - subscribe to /aruco_single/transform (TransformStamped) with self.get_aruco_callback
        #  - create a TransformBroadcaster and store it in self.tf_broadcaster (see Lab 2)
        #  - create a tf2 Buffer (self.tf_buffer) and a TransformListener (see Lab 1)
        #  - create timers (e.g. every 0.1 s) that call self.timer_tf_base,
        #    self.publish_frame_target and self.publish_frame_approach

    def get_aruco_callback(self, msg):
        # TODO: convert msg into a PyKDL Frame (as in Task 1) and store it in self.frame_aruco
        pass

    def get_frame_kdl(self, tf):
        # TODO: convert a TransformStamped (tf) into a PyKDL Frame and return it
        pass

    def timer_tf_base(self):
        # TODO (see the TF listener of Lab 1):
        #  - look up the transformation base_link -> head_front_camera_rgb_optical_frame
        #    with self.tf_buffer.lookup_transform(...) and store it in self.t_base
        #  - catch the TransformException raised while the transformation is not available yet
        pass

    def publish_frame_target(self):
        # Nothing to publish until both transformations are known
        if self.t_base is None:
            return
        if self.frame_aruco is None:
            self.get_logger().info('Waiting for the Aruco marker on /aruco_single/transform...',
                                   throttle_duration_sec=2.0)
            return

        # TODO (slide "Task 2: Broadcast TFs (Hints)"):
        #  1. convert self.t_base into a PyKDL Frame (base_link -> camera)
        #  2. concatenate the transformations: T_base_target = T_base_camera * T_camera_marker
        #  3. publish the result with self.publish_frame(frame, self.frame_target_name)

    def publish_frame_approach(self):
        # Nothing to publish until both transformations are known
        if self.t_base is None or self.frame_aruco is None:
            return

        # TODO (slide "Task 2: Broadcast TFs (Hints)"):
        #  1. compute T_base_target as in publish_frame_target
        #  2. add the offset along the z-axis of the marker:
        #     T_base_approach = T_base_target * T_target_approach,
        #     with T_target_approach = Frame(Rotation(), Vector(0, 0, 0.5))
        #  3. Task 3 (slide "Task 3: ... (Setup)"): how should this frame be rotated
        #     to grasp the marker from the "top"? (see PyKDL Rotation.DoRotX/Y/Z)
        #  4. publish the result with self.publish_frame(frame, self.frame_approach_name)

    def publish_frame(self, frame, tf_name):
        # TODO (see the tf_broadcaster of Lab 2):
        #  1. create a TransformStamped message
        #  2. header: stamp = current time (self.get_clock().now().to_msg()),
        #     frame_id = self.robot_base_frame, child_frame_id = tf_name
        #  3. translation from frame.p (frame.p.x(), frame.p.y(), frame.p.z())
        #  4. rotation from frame.M.GetQuaternion() -> (x, y, z, w)
        #  5. send it with self.tf_broadcaster.sendTransform(...)
        pass

def main(args=None):
    rclpy.init(args=args)

    aruco_node = ArucoGraspBroadcaster()

    rclpy.spin(aruco_node)
    aruco_node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
