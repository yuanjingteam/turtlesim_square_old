import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    config_file = os.path.join(
        get_package_share_directory("turtlesim_square"),
        "config",
        "square.yaml",
    )

    return LaunchDescription([
        Node(
            package="turtlesim",
            executable="turtlesim_node",
            name="turtlesim",
            output="screen",
        ),
        Node(
            package="turtlesim_square",
            executable="square_drawer",
            name="square_drawer",
            output="screen",
            parameters=[config_file],
        ),
    ])