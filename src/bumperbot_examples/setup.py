from setuptools import find_packages, setup

package_name = 'bumperbot_examples'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='akp',
    maintainer_email='akp@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'simple_publisher = bumperbot_examples.nodes.simple_publisher:main',

            'simple_subscriber = bumperbot_examples.nodes.simple_subscriber:main',

            'turtlesim_kinematics = bumperbot_examples.turtlesim_kinematics_node:main',

            'simple_controller_node = bumperbot_examples.simple_controller_node:main',
        ],
    },
)
