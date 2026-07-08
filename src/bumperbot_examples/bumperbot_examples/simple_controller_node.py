#!/usr/bin/env python3

import rclpy

from bumperbot_examples.simple_controller import SimpleController


def main(args=None):

    rclpy.init(args=args)

    node = SimpleController()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()