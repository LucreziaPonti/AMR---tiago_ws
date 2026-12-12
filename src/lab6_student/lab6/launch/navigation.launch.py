"""Navigation of Tiago for Lab 6: Nav2 with the PAL parameters of Tiago and the lab6 overrides.

Same structure as pal_navigation_cfg_bringup/launch/nav_bringup.launch.py
(used by tiago_2dnav tiago_nav_bringup.launch.py is_public_sim:=false):

  slam:=True                      SLAM (slam_toolbox): build a new map
  slam:=False map_path:=<folder>  localization (map_server + AMCL) on <folder>/map.yaml
  rviz:=True                      also open RViz
"""

import os
import tempfile

import yaml
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import SetRemap


def deep_update(base, overrides):
    for key, value in overrides.items():
        if isinstance(value, dict) and isinstance(base.get(key), dict):
            deep_update(base[key], value)
        else:
            base[key] = value
    return base


def include(launch_file, arguments):
    return IncludeLaunchDescription(
        PythonLaunchDescriptionSource(launch_file), launch_arguments=arguments.items()
    )


def launch_setup(context, *args, **kwargs):
    slam = LaunchConfiguration("slam").perform(context).lower() == "true"
    rviz = LaunchConfiguration("rviz").perform(context).lower() == "true"
    map_path = LaunchConfiguration("map_path").perform(context)

    nav2_launch_dir = os.path.join(get_package_share_directory("nav2_bringup"), "launch")

    # Nav2 parameters of Tiago (PAL) + lab6/config/nav2_overrides.yaml
    pal_params = os.path.join(
        get_package_share_directory("pal_navigation_cfg_params"), "params", "tiago_nav2.yaml"
    )
    overrides = os.path.join(get_package_share_directory("lab6"), "config", "nav2_overrides.yaml")
    with open(pal_params) as f:
        params = yaml.safe_load(f)
    with open(overrides) as f:
        deep_update(params, yaml.safe_load(f))
    params_file = os.path.join(tempfile.gettempdir(), "lab6_nav2_params.yaml")
    with open(params_file, "w") as f:
        yaml.safe_dump(params, f)

    common = {"params_file": params_file, "use_sim_time": "True"}
    actions = []

    if slam:
        # slam_toolbox: builds the map and publishes the TF map -> odom
        actions.append(include(os.path.join(nav2_launch_dir, "slam_launch.py"), common))
    else:
        if not map_path:
            raise RuntimeError("slam:=False needs map_path:=<folder that contains map.yaml>")
        # map_server (publishes the saved map) + AMCL (publishes the TF map -> odom)
        localization = dict(common, map=os.path.join(map_path, "map.yaml"))
        actions.append(include(os.path.join(nav2_launch_dir, "localization_launch.py"), localization))

    # The velocity commands of Nav2 go to twist_mux through the topic nav_vel
    actions.append(SetRemap(src="cmd_vel", dst="nav_vel"))

    # Planner, controller, behaviors, bt_navigator (/navigate_to_pose), waypoint_follower
    actions.append(include(os.path.join(nav2_launch_dir, "navigation_launch.py"), common))

    if rviz:
        rviz_config = os.path.join(
            get_package_share_directory("tiago_2dnav"), "config", "rviz", "navigation.rviz"
        )
        actions.append(include(os.path.join(nav2_launch_dir, "rviz_launch.py"), {"rviz_config": rviz_config}))

    return actions


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument("slam", default_value="False", description="True: SLAM, False: localization"),
        DeclareLaunchArgument("map_path", default_value="", description="Folder with map.yaml (slam:=False)"),
        DeclareLaunchArgument("rviz", default_value="False", description="Open RViz"),
        OpaqueFunction(function=launch_setup),
    ])
