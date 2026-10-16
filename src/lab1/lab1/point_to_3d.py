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
        self.point = []
        self.depth_img = None

        self.camera_frame = "head_front_camera_rgb_optical_frame"
        self.gripper_frame = "gripper_grasping_frame"
        self.depth_camera_topic = "/head_front_camera/depth_registered/image_raw"

        # TODO (slide "2D Point -> 3D - Setup"):
        #  - create a CvBridge
        #  - subscribe to the registered depth image topic (callback: self.callback)
        #  - subscribe to "/target_point" published by point_proj (callback: self.callback_point)
        self.bridge = CvBridge()
        self.depth_camera_sub = self.create_subscription(Image, self.depth_camera_topic, self.callback, 1)
        self.point2d_sub = self.create_subscription(Point, "target_point", self.callback_point, 1)

        # (slide "3D Point Projection - Retrieve Camera Intrinsics"):
        self.camera_info_topic = ("/head_front_camera/depth_registered/camera_info")
        ret, msg = wait_for_message(CameraInfo, self, self.camera_info_topic)
        self.cam_K = np.array(msg.k).reshape(3,3)   # CAMERA INSTRINSICS
        self.cam_D = np.array(list(msg.d))   # CAMERA DISTORTION PARAMETERS
        

        # TODO: create the TF buffer and listener, to compare your result
        # with the original 3D point
        self.t_gripper_frame_to_camera = None
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)
        #  - create a timer that calls self.timer_tf_camera at 10 Hz
        self.timer = self.create_timer(0.1, self.timer_tf_camera)

    def timer_tf_camera(self):  # (slide "3D Point Projection - TF Listener"): chiamato diverso sulle slide def on_timer(self):  
        # TODO: look up the transform of self.gripper_frame with respect to
        # self.camera_frame and store it in self.t_gripper_frame_to_camera
        # (catch TransformException if it is not available yet)
        try:
            self.t_gripper_frame_to_camera = self.tf_buffer.lookup_transform(self.camera_frame, self.gripper_frame, rclpy.time.Time())
        except TransformException as ex:
            self.get_logger().info("Could not transform!")
            return
        pass

    def callback_point(self, msg):
        # TODO: store the received 2D point in self.point
        self.point = [msg.x, msg.y]

    def callback(self, msg):
        # TODO (slide "2D Point -> 3D - 3D Point Calculation"):
        #  1. convert the depth image (keep its original encoding)
        #  2. the first time, read K and D from the camera_info topic
        #  3. return until a target point has been received
        #  4. read the depth at the target pixel (careful with row/column order!)
        #     and compute X, Y, Z with the pinhole model; log the result
        #  5. compare with the original 3D point: look up the gripper frame in the
        #     camera frame with TF and log the distance between the two points
        self.depth_img = self.bridge.imgmsg_to_cv2(msg, desired_encoding=msg.encoding)
        if self.point is None:
            return
        if self.t_gripper_frame_to_camera is not None:
            depth_value = self.depth_img[int(self.point[1]), int(self.point[0])]
            Z = depth_value
            X = Z * (self.point[0] - self.cam_K[0,2]) / self.cam_K[0,0]
            Y = Z * (self.point[1] - self.cam_K[1,2]) / self.cam_K[1,1]
            self.get_logger().info(f"Projected point in 3D: x: {X}, y: {Y}, z: {Z}  vs. original point: {self.t_gripper_frame_to_camera.transform.translation.x}, {self.t_gripper_frame_to_camera.transform.translation.y}, {self.t_gripper_frame_to_camera.transform.translation.z}")
        


        


def main(args=None):
    rclpy.init(args=args)

    pp = PointProjection2()

    rclpy.spin(pp)
    pp.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
