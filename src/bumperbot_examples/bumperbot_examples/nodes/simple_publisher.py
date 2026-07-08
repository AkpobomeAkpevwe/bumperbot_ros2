#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class SimplePublisher(Node):

    def __init__(self):
        super().__init__('simple_publisher')

        self.publisher_ = self.create_publisher(
            String,
            'chatter',
            10
        )

        self.counter = 0

        self.timer = self.create_timer(
            0.5,   # publish every 0.5 seconds
            self.publish_message
        )

    def publish_message(self):

        msg = String()

        msg.data = f'Hello world {self.counter}'

        self.publisher_.publish(msg)

        self.get_logger().info(f'Publishing: {msg.data}')

        self.counter += 1


def main(args=None):

    rclpy.init(args=args)

    node = SimplePublisher()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()