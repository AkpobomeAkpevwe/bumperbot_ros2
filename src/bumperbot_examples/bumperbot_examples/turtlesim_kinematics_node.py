import rclpy

from bumperbot_examples.turtlesim_kinematics import TurtlesimKinematics


def main(args=None):

    rclpy.init(args=args)

    node = TurtlesimKinematics()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == '__main__':
    main()