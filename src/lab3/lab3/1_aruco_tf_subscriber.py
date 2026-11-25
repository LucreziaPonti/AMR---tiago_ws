import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TransformStamped

from PyKDL import Frame, Vector, Rotation

class ArucoSubscriber(Node):

    def __init__(self):
        super().__init__('aruco_subscriber')

        # TODO (slide "Task 1: Aruco Subscriber Node"):
        #  - create a subscriber to the topic /aruco_single/transform
        #    (message type: TransformStamped) that calls self.callback
        self.aruco_sub = self.create_subscription(TransformStamped, 'aruco_single/transform', self.aruco_callback, 1)

    def aruco_callback(self, msg):
        # TODO (slide "Task 1", see "Tip! PyKDL" in Lab 2):
        #  1. build a PyKDL Vector from msg.transform.translation (x, y, z)
        position = Vector(msg.transform.translation.x,msg.transform.translation.y,msg.transform.translation.z)
        #  2. build a PyKDL Rotation from msg.transform.rotation
        #     (Rotation.Quaternion(x, y, z, w))
        rotation = Rotation.Quaternion(msg.transform.rotation.x,msg.transform.rotation.y,msg.transform.rotation.z,msg.transform.rotation.w)
        #  3. combine them into a PyKDL Frame (Frame(rotation, vector)):
        #     this is the pose of the marker w.r.t. the camera frame
        #     (msg.header.frame_id)
        frame = Frame(rotation, position)
        #  4. log the frame to check it, e.g. the position (frame.p) and the
        #     RPY angles (frame.M.GetRPY()):
        #       self.get_logger().info(..., throttle_duration_sec=1.0)
        self.get_logger().info('aruco frame with respect to the camera: \n position: {} \n RPY: {}'.format(frame.p,frame.M.GetRPY()), throttle_duration_sec=1.0)
        pass


def main(args=None):
    rclpy.init(args=args)

    sub = ArucoSubscriber()

    rclpy.spin(sub)
    sub.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
