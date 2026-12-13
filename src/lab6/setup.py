from glob import glob

from setuptools import find_packages, setup

package_name = "lab6"

setup(
    name=package_name,
    version="0.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        ("share/" + package_name + "/launch", glob("launch/*.launch.py")),
        ("share/" + package_name + "/config", glob("config/*.yaml")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="student",
    maintainer_email="student@todo.todo",
    description="Lab 6: navigation of Tiago with Nav2 (map, localization, goals)",
    license="Apache-2.0",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            # TODO (as in Lab 4 and Lab 5): add the nodes initial_pose_publisher
            # (lab6.initial_pose_publisher:main) and navigate_to_pose_client
            # (lab6.navigate_to_pose_client:main)
            "initial_pose_publisher = lab6.initial_pose_publisher:main",
            "navigate_to_pose_client = lab6.navigate_to_pose_client:main",
            
        ],
    },
)
