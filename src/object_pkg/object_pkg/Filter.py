#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

class ImageFilter(Node):
    def __init__(self):
        super().__init__('image_filter')

        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.listener_callback,
            10
        )

        self.publisher_ = self.create_publisher(
            Image,
            '/camera/filtered_image',
            10
        )

        self.br = CvBridge()
        self.get_logger().info('Image Filter Node Started')

    def listener_callback(self, data):
        frame = self.br.imgmsg_to_cv2(data)

        filtered = cv2.GaussianBlur(frame, (15, 15), 0)

        msg = self.br.cv2_to_imgmsg(filtered, encoding="bgr8")
        self.publisher_.publish(msg)

        self.get_logger().info('Filtered frame published')


def main(args=None):
    rclpy.init(args=args)
    node = ImageFilter()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
