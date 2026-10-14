import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image, CameraInfo
from geometry_msgs.msg import Point
from cv_bridge import CvBridge
import cv2

from tf2_ros.buffer import Buffer
from tf2_ros.transform_listener import TransformListener
from tf2_ros import TransformException
from rclpy.wait_for_message import wait_for_message

import numpy as np
from scipy.spatial.transform import Rotation


class PointProjection(Node):

    def __init__(self):
        super().__init__('point_projection')

        self.camera_frame = "head_front_camera_rgb_optical_frame"
        self.gripper_frame = "gripper_grasping_frame"

        self.t_gripper_frame_to_camera = None
        self.cam_K = None
        self.cam_D = None

        # TODO (slide "3D Point Projection - TF Listener"):
        #  - create the TF buffer and the TF listener
        #  - create a timer that calls self.timer_tf_camera at 10 Hz

        # TODO (slide "3D Point Projection - Put it all together"):
        #  - create a CvBridge
        #  - subscribe to the RGB image topic (callback: self.callback)
        #  - create a publisher for the output image with the projected point

        # TODO (slide "2D Point -> 3D - Setup"):
        #  - create a publisher of geometry_msgs/Point on the topic "target_point"

    def timer_tf_camera(self):
        # TODO: look up the transform of self.gripper_frame with respect to
        # self.camera_frame and store it in self.t_gripper_frame_to_camera
        # (catch TransformException if it is not available yet)
        pass

    def homogeneous_matrix_from_transform(self, t):
        # TODO (slide "3D Point Projection - Camera Pose"):
        # build the 4x4 homogeneous matrix from the TransformStamped t
        raise NotImplementedError("homogeneous_matrix_from_transform")

    def project(self, points3d, camera_pose, cam_K, cam_D):
        # TODO (slide "3D Point Projection - Put it all together"):
        # project the 3D points into the image plane with cv2.projectPoints
        raise NotImplementedError("project")

    def callback(self, msg):
        # TODO:
        #  1. convert the image message to OpenCV
        #  2. the first time, read K and D from the camera_info topic
        #     with wait_for_message (slide "Retrieve Camera Intrinsics")
        #  3. if the transform is available:
        #     - build the homogeneous matrix (log its translation part)
        #     - project the gripper frame origin [0, 0, 0] into the image
        #     - draw the projected point with cv2.circle and publish the image
        #     - publish the 2D point on "target_point" (needed by point_to_3d)
        pass


def main(args=None):
    rclpy.init(args=args)

    pp = PointProjection()

    rclpy.spin(pp)
    pp.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
