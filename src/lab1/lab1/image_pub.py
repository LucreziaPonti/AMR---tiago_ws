import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

class ImagePublisher(Node):

    def __init__(self):
        super().__init__('image_publisher')

        # TODO (slide "Image Publisher"):
        #  - create a CvBridge
        #  - create a publisher on a NEW image topic (e.g. ".../image_raw_flipped")
        #  - subscribe to the RGB image topic of the head camera

    def callback(self, msg):
        # TODO:
        #  - convert the incoming message to an OpenCV image
        #  - create a new image (e.g. flip it vertically with cv2.flip)
        #  - convert it back to a ROS Image message and publish it
        #  - check the result with rqt_image_view (slide "How to visualize the camera images?")
        pass


def main(args=None):
    rclpy.init(args=args)

    image_pub = ImagePublisher()

    rclpy.spin(image_pub)
    image_pub.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
