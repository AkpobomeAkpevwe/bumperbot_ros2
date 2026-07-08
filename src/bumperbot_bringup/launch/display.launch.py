from launch import LaunchDescription
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

import os
import xacro

def generate_launch_description():

    description_path = get_package_share_directory(
        'bumperbot_description'
    )

    urdf_path = os.path.join(
        description_path,
        'urdf',
        'bumperbot.urdf.xacro'
    )

    #with open(urdf_path, 'r') as file:
        #robot_description = file.read()

    robot_description = xacro.process_file(urdf_path).toxml()

    return LaunchDescription([

        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[
                {'robot_description': robot_description,
                 'use_sim_time': True
                }
            ]
        ),

        Node(
            package='joint_state_publisher_gui',
            executable='joint_state_publisher_gui'
        ),

        Node(
            package='rviz2',
            executable='rviz2',
            output='screen'
        )

    ])