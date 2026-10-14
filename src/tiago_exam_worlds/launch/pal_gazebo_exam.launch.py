# Copyright (c) 2022 PAL Robotics S.L. All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Launch Gazebo Classic for the TIAGo exam worlds.

This wrapper deliberately mirrors the Gazebo ROS 2 Humble server invocation:
  * gazebo_ros_init
  * gazebo_ros_factory (provides /spawn_entity)
  * gazebo_ros_force_system
  * correctly terminated ROS arguments (trailing --)

It also makes the locally-built IFRA LinkAttacher library discoverable when the
ros2_linkattacher package is present in the sourced workspace.
"""

import os
from os import environ, pathsep

from ament_index_python.packages import (
    get_package_prefix,
    get_package_share_directory,
)

from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    ExecuteProcess,
    OpaqueFunction,
    SetEnvironmentVariable,
    Shutdown,
)
from launch.substitutions import LaunchConfiguration


def _prepend_path(path, existing):
    if not path:
        return existing
    if not existing:
        return path
    return path + pathsep + existing


def _resolve_world(world_name):
    pkg_path = get_package_share_directory('tiago_exam_worlds')

    candidates = []
    try:
        private_pkg_path = get_package_share_directory('tiago_exam_worlds_private')
        candidates.append(os.path.join(private_pkg_path, 'worlds', world_name + '.world'))
    except Exception:
        pass

    candidates.append(os.path.join(pkg_path, 'worlds', world_name + '.world'))

    for candidate in candidates:
        if os.path.isfile(candidate):
            return candidate

    raise RuntimeError(
        "TIAGo exam world '{}' was not found. Checked: {}".format(
            world_name, ', '.join(candidates)))


def start_gazebo(context, world_name, *args, **kwargs):
    world_name_value = context.perform_substitution(world_name)
    world = _resolve_world(world_name_value)

    pkg_path = get_package_share_directory('tiago_exam_worlds')
    params_file = os.path.join(pkg_path, 'config', 'gazebo_params.yaml')

    # Keep all paths inherited from a sourced workspace and explicitly add
    # every model root used by the exam and standard TIAGo simulation.
    model_roots = [os.path.join(pkg_path, 'models')]

    for optional_world_pkg in ('tiago_exam_worlds_private',
                               'pal_gazebo_worlds_private',
                               'pal_gazebo_worlds'):
        try:
            optional_share = get_package_share_directory(optional_world_pkg)
            models_dir = os.path.join(optional_share, 'models')
            if os.path.isdir(models_dir):
                model_roots.append(models_dir)
        except Exception:
            pass

    # These prefixes expose package:// / model:// resources used by the TIAGo
    # description in the same way as tiago_gazebo.launch.py.
    for description_pkg in (
        'tiago_description',
        'pmb2_description',
        'pal_hey5_description',
        'pal_gripper_description',
        'pal_robotiq_description',
    ):
        try:
            model_roots.append(os.path.join(get_package_prefix(description_pkg), 'share'))
        except Exception:
            pass

    inherited_model_path = environ.get('GAZEBO_MODEL_PATH', '')
    if inherited_model_path:
        model_roots.append(inherited_model_path)
    model_path = pathsep.join(filter(None, model_roots))

    # Explicitly expose both Gazebo ROS system plugins and the locally-built
    # IFRA LinkAttacher plugin.
    plugin_roots = []
    try:
        plugin_roots.append(os.path.join(get_package_prefix('gazebo_ros'), 'lib'))
    except Exception:
        pass
    try:
        plugin_roots.append(os.path.join(get_package_prefix('ros2_linkattacher'), 'lib'))
    except Exception:
        # Gazebo will print a clear plugin-load error if the world requests it.
        pass
    inherited_plugin_path = environ.get('GAZEBO_PLUGIN_PATH', '')
    if inherited_plugin_path:
        plugin_roots.append(inherited_plugin_path)

    gazebo_env = {
        'GAZEBO_MODEL_PATH': model_path,
        'GAZEBO_PLUGIN_PATH': pathsep.join(filter(None, plugin_roots)),
    }

    gzserver = ExecuteProcess(
        cmd=[
            'gzserver',
            world,
            '-s', 'libgazebo_ros_init.so',
            '-s', 'libgazebo_ros_factory.so',
            '-s', 'libgazebo_ros_force_system.so',
            '--ros-args',
            '--params-file', params_file,
            '--',
        ],
        output='screen',
        additional_env=gazebo_env,
        on_exit=Shutdown(),
    )

    gzclient = ExecuteProcess(
        cmd=['gzclient'],
        output='screen',
        additional_env=gazebo_env,
    )

    return [gzserver, gzclient]


def generate_launch_description():
    declare_world_name = DeclareLaunchArgument(
        'world_name',
        default_value='example',
        description='World file basename from tiago_exam_worlds/worlds (without .world)',
    )

    world_name = LaunchConfiguration('world_name')

    # These environment values are also useful to processes included by parent
    # launch files. The gzserver process receives the same paths explicitly.
    pkg_path = get_package_share_directory('tiago_exam_worlds')
    model_path = _prepend_path(
        os.path.join(pkg_path, 'models'), environ.get('GAZEBO_MODEL_PATH', ''))
    return LaunchDescription([
        declare_world_name,
        SetEnvironmentVariable('GAZEBO_MODEL_PATH', model_path),
        OpaqueFunction(function=start_gazebo, args=[world_name]),
    ])
