from threading import Thread
import rclpy
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.node import Node
from pymoveit2 import GripperInterface


##############################
# Tiago Parameters
# (see slide "Gripper Goal")
JOINT_NAMES = [
    "gripper_left_finger_joint",
    "gripper_right_finger_joint",
]

OPEN_GRIPPER_JOINT_POSITIONS = [0.04, 0.04]

CLOSED_GRIPPER_JOINT_POSITIONS = [0.0, 0.0]

GRIPPER_GROUP_NAME = "gripper"

GRIPPER_COMMAND_ACTION_NAME = "gripper_controller/joint_trajectory"

##############################


def main():
    rclpy.init()

    # Create node for this example
    node = Node("example_tiago_gripper")

    # TODO: create a ReentrantCallbackGroup (as in basic_pose.py)

    # TODO (slide "Gripper Goal", 2nd page):
    #  - create the GripperInterface using the Tiago parameters defined above
    #    (gripper_joint_names, open/closed_gripper_joint_positions,
    #     gripper_group_name, callback_group, gripper_command_action_name)

    # TODO: spin the node in a background thread with a MultiThreadedExecutor(2)
    # and wait a bit for initialization (as in basic_pose.py);
    # store the thread in a variable called executor_thread

    # TODO (slide "Gripper Goal", 2nd page):
    #  - open the gripper and wait until executed
    #  - close the gripper and wait until executed
    #  - move the fingers to a specific position (e.g. 0.02) and wait until executed
    #  - log each step with node.get_logger().info(...)

    rclpy.shutdown()
    # TODO: join the executor thread here (executor_thread.join())
    exit(0)


if __name__ == "__main__":
    main()
