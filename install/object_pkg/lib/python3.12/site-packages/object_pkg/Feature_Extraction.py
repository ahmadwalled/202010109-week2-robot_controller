#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

class FeatureExtractor(Node):
    def __init__(self):
        super().__init__('feature_extraction')

        self.subscription = self.create_subscription(
            Image,
            '/camera/filtered_image',
            self.listener_callback,
            10
        )

        self.publisher_ = self.create_publisher(
            Image,
            '/camera/features_image',
            10
        )

        self.br = CvBridge()
        self.get_logger().info('Feature Extraction Node Started')

    def listener_callback(self, data):
        frame = self.br.imgmsg_to_cv2(data)

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        edges = cv2.Canny(gray, 100, 200)

        edges_bgr = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

        msg = self.br.cv2_to_imgmsg(edges_bgr, encoding="bgr8")
        self.publisher_.publish(msg)

        self.get_logger().info('✨ Features extracted and published')


def main(args=None):
    rclpy.init(args=args)
    node = FeatureExtractor()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
