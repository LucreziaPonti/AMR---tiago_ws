import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, CameraInfo
from geometry_msgs.msg import Point
from cv_bridge import CvBridge
from rclpy.wait_for_message import wait_for_message
from tf2_ros.buffer import Buffer
from tf2_ros.transform_listener import TransformListener
from tf2_ros import TransformException
import numpy as np


class PointProjection2(Node):

    def __init__(self):
        super().__init__('from_2d_point_to_3d')

        self.cam_K = None
        self.cam_D = None
        self.point = None
        self.depth_img = None

        self.camera_frame = "head_front_camera_rgb_optical_frame"
        self.gripper_frame = "gripper_grasping_frame"

        # TODO (slide "2D Point -> 3D - Setup"):
        #  - create a CvBridge
        #  - subscribe to the registered depth image topic (callback: self.callback)
        #  - subscribe to "/target_point" published by point_proj (callback: self.callback_point)

        # TODO: create the TF buffer and listener, to compare your result
        # with the original 3D point

    def callback_point(self, msg):
        # TODO: store the received 2D point in self.point
        pass

    def callback(self, msg):
        # TODO (slide "2D Point -> 3D - 3D Point Calculation"):
        #  1. convert the depth image (keep its original encoding)
        #  2. the first time, read K and D from the camera_info topic
        #  3. return until a target point has been received
        #  4. read the depth at the target pixel (careful with row/column order!)
        #     and compute X, Y, Z with the pinhole model; log the result
        #  5. compare with the original 3D point: look up the gripper frame in the
        #     camera frame with TF and log the distance between the two points
        pass


def main(args=None):
    rclpy.init(args=args)

    pp = PointProjection2()

    rclpy.spin(pp)
    pp.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
