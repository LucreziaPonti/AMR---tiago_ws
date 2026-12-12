from setuptools import find_packages, setup

package_name = "lab5"

setup(
    name=package_name,
    version="0.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="student",
    maintainer_email="student@todo.todo",
    description="Lab 5: action server and client to move the Tiago arm",
    license="Apache-2.0",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            # TODO (slide "Exercise"): add the nodes move_arm_action_server
            # (lab5.move_arm_action_server:main) and move_arm_action_client
            # (lab5.move_arm_action_client:main)
            "move_arm_action_server = lab5.move_arm_action_server:main",
            "move_arm_action_client = lab5.move_arm_action_client:main",

        ],
    },
)
