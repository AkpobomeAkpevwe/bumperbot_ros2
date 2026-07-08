from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.actions import SetEnvironmentVariable
from launch.actions import TimerAction

from launch.launch_description_sources import (
    PythonLaunchDescriptionSource
)

from launch_ros.actions import Node

from ament_index_python.packages import (
    get_package_share_directory
)

import os
import xacro


def generate_launch_description():

    desc_pkg = get_package_share_directory(
        'bumperbot_description'
    )

    urdf_path = os.path.join(
        desc_pkg,
        'urdf',
        'bumperbot.urdf.xacro'
    )

    robot_description = xacro.process_file(
        urdf_path
    ).toxml()

    gz_resource_path = SetEnvironmentVariable(
    name='GZ_SIM_RESOURCE_PATH',
    value=os.path.join(
        desc_pkg,
        '..'
    )
    )

    gz_sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(
                get_package_share_directory(
                    'ros_gz_sim'
                ),
                'launch',
                'gz_sim.launch.py'
            )
        ),
        launch_arguments={
            'gz_args': 'empty.sdf -r'
        }.items()
    )

    joint_state_broadcaster_spawner = TimerAction(
        period=5.0,
        actions=[
            Node(
                package='controller_manager',
                executable='spawner',
                arguments=[
                    'joint_state_broadcaster',
                    '--controller-manager',
                    '/controller_manager'
                ]
            )
        ]
    )

    diff_drive_spawner = TimerAction(
        period=6.0,
        actions=[
            Node(
                package='controller_manager',
                executable='spawner',
                arguments=[
                    'diff_cont',
                    '--controller-manager',
                    '/controller_manager'
                ]
            )
        ]
    )

    forward_velocity_spawner = TimerAction(
        period=7.0,
        actions=[
            Node(
                package='controller_manager',
                executable='spawner',
                arguments=[
                    'forward_velocity_controller',
                    '--param-file',
                    os.path.join(
                        get_package_share_directory(
                            'bumperbot_bringup'
                        ),
                        'config',
                        'simple_controller.yaml'
                    )
                ]
            )
        ]
    )

    rsp = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[
            {'robot_description': robot_description,
             'use_sim_time': True
             }
        ]
    )

    spawn = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-topic',
            'robot_description',
            '-name',
            'bumperbot'
        ],
        output='screen'
    )

    return LaunchDescription([
        gz_resource_path,
        gz_sim,
        rsp,
        spawn,
        joint_state_broadcaster_spawner,
        diff_drive_spawner,
        forward_velocity_spawner
    ])