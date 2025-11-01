import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class CommandSubscriber(Node):
    def __init__(self):
        super().__init__('command_subscriber')
        self.sub = self.create_subscription(String, 'robot/command', self.cb, 10)

    def cb(self, msg: String):
        cmd = msg.data.strip().lower()
        if cmd in ['start', 'stop', 'reset']:
            self.get_logger().info(f'Command received: {cmd}')
        else:
            self.get_logger().warn(f'Unknown command: {cmd}')

def main(args=None):
    rclpy.init(args=args)
    node = CommandSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
