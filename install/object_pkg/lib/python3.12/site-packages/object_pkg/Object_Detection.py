#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

class ObjectDetector(Node):
    def __init__(self):
        super().__init__('object_detection')

        self.subscription = self.create_subscription(
            Image,
            '/camera/features_image',
            self.listener_callback,
            10
        )

        self.br = CvBridge()
        self.get_logger().info('Object Detection Node Started')

    def listener_callback(self, data):
        frame = self.br.imgmsg_to_cv2(data)

        contours, _ = cv2.findContours(
            cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY),
            cv2.RETR_EXTERNAL,
            cv2.CHAIN_APPROX_SIMPLE
        )

        output = frame.copy()
        cv2.drawContours(output, contours, -1, (0, 255, 0), 2)

        cv2.imshow("Detected Objects", output)
        cv2.waitKey(1)

        self.get_logger().info(f'Detected {len(contours)} objects')

    def destroy_node(self):
        cv2.destroyAllWindows()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    node = ObjectDetector()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
