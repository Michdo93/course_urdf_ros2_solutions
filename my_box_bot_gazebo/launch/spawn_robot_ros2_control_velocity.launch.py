import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource


# this is the function launch  system will look for


def generate_launch_description():


    description_package_name = "my_box_bot_description"
    pkg_box_bot_description_path = get_package_share_directory(description_package_name)
    
    # It will publish the URDF in /robot_description topic and open rviz
    urdf_visualise = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_box_bot_description_path, 'launch',
                         'urdf_visualize_control_velocity.launch.py'),
        )
    )

    gazebo_package_name = "my_box_bot_gazebo"
    pkg_box_bot_gazebo_path = get_package_share_directory(gazebo_package_name)

    # Will spawn in Gazebo whatever there is in the /robot_description topic
    spawn_robot_description = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_box_bot_gazebo_path, 'launch',
                         'spawn_robot_description.launch.py'),
        )
    )


    control_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_box_bot_gazebo_path, 'launch',
                         'control_position_velocity.launch.py'),
        )
    )


    # create and return launch description object
    return LaunchDescription(
        [
            urdf_visualise,
            spawn_robot_description,
            control_launch,
        ]
    )
