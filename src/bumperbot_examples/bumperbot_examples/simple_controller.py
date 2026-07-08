#!/usr/bin/env python3

import numpy as np

import rclpy
from rclpy.node import Node

from std_msgs.msg import Float64MultiArray
from geometry_msgs.msg import Twist


class SimpleController(Node):

    def __init__(self):

        super().__init__("simple_controller")

        self.declare_parameter("wheel_radius", 0.033)
        self.declare_parameter("wheel_separation", 0.14)

        self.wheel_radius = self.get_parameter(
            "wheel_radius").value

        self.wheel_separation = self.get_parameter(
            "wheel_separation").value

        self.get_logger().info(
            f"Wheel radius: {self.wheel_radius}")

        self.get_logger().info(
            f"Wheel separation: {self.wheel_separation}")

        self.speed_conversion = np.array([
            [self.wheel_radius/2,
             self.wheel_radius/2],

            [self.wheel_radius/self.wheel_separation,
             -self.wheel_radius/self.wheel_separation]
        ])

        self.get_logger().info(
            f"\nConversion Matrix:\n{self.speed_conversion}"
        )

        self.publisher = self.create_publisher(
            Float64MultiArray,
            "/forward_velocity_controller/commands",
            10
        )

        self.subscription = self.create_subscription(
            Twist,
            "/cmd_vel",
            self.velocity_callback,
            10
        )

    def velocity_callback(self, msg):

        self.get_logger().info(
            f"Received cmd_vel: linear={msg.linear.x}, angular={msg.angular.z}"
        )

        robot_speed = np.array([
            [msg.linear.x],
            [msg.angular.z]
        ])

        wheel_speed = np.matmul(
            np.linalg.inv(self.speed_conversion),
            robot_speed
        )

        self.get_logger().info(
            f"Right: {wheel_speed[0,0]:.3f}  Left: {wheel_speed[1,0]:.3f}"
        )

        command = Float64MultiArray()

        command.data = [
            float(wheel_speed[0, 0]),
            float(wheel_speed[1, 0])
        ]

        self.publisher.publish(command)