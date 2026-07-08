import math

from turtlesim.msg import Pose

import rclpy
from rclpy.node import Node


class TurtlesimKinematics(Node):

    def __init__(self):
        super().__init__('turtlesim_kinematics')

        self.last_turtle1_pose = Pose()
        self.last_turtle2_pose = Pose()

        self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.turtle1_callback,
            10
        )

        self.create_subscription(
            Pose,
            '/turtle2/pose',
            self.turtle2_callback,
            10
        )

    def turtle1_callback(self, msg):
        self.last_turtle1_pose = msg

    def turtle2_callback(self, msg):
        self.last_turtle2_pose = msg

        tx = self.last_turtle2_pose.x - self.last_turtle1_pose.x
        ty = self.last_turtle2_pose.y - self.last_turtle1_pose.y

        theta_radians = self.last_turtle2_pose.theta - self.last_turtle1_pose.theta
        theta_degrees = theta_radians * (180.0 / 3.141592653589793)
        
        r11 = math.cos(theta_radians)
        r12 = -math.sin(theta_radians)
        r21 = math.sin(theta_radians)
        r22 = math.cos(theta_radians)   

        self.get_logger().info(
            f"\n"
            f"------------------------------\n"
            f"Translation Vector turtle1 -> turtle2\n"
            f"Tx = {tx:.3f}\n"
            f"Ty = {ty:.3f}\n"
            f"Rotation Matrix turtle1 -> turtle2\n"
            f"Theta = {theta_radians:.3f} radians\n"
            f"Theta = {theta_degrees:.3f} degrees\n"
            f"| R11     R12 | : |{r11:.3f} {r12:.3f}|\n"
            f"| R21     R22 | : |{r21:.3f} {r22:.3f}|\n"
        )