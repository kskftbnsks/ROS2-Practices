import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    pkg_dir = get_package_share_directory('interface_robot_controller')
    params_file = os.path.join(pkg_dir, 'config', 'params.yaml')

    fake_robot_node = Node(
        package='interface_robot_controller',
        executable='fake_robot',
        name='fake_robot',
        output='screen',
        parameters=[params_file]
    )

    monitor_node = Node(
        package='interface_robot_controller',
        executable='monitor',
        name='monitor',
        output='screen',
        parameters=[params_file]
    )

    return LaunchDescription([
        fake_robot_node,
        monitor_node
    ])