from threading import Thread
import rclpy
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.node import Node
from pymoveit2 import MoveIt2

import PyKDL as kdl

##############################
# Tiago Parameters
# (see slide "Moveit2" with the Tiago arm chain, and slide "Pose Goal")

JOINT_NAMES = [
    "torso_lift_joint",
    "arm_1_joint",
    "arm_2_joint",
    "arm_3_joint",
    "arm_4_joint",
    "arm_5_joint",
    "arm_6_joint",
    "arm_7_joint",
    "arm_tool_joint",
]

BASE_LINK_NAME = "base_link"

END_EFFECTOR_NAME = "arm_tool_link"

GROUP_NAME = "arm_torso"

##############################


def main():
    rclpy.init()

    # Create node for this example
    node = Node("example_tiago_pose")

    # Target pose of the end effector (arm_tool_link) w.r.t. base_link
    position = [0.5, 0.0, 1.0]          # x, y, z [m]
    quat_xyzw = [1.0, 0.0, 0.0, 0.0]    # x, y, z, w

    # TODO (slides "Tip! PyKDL"):
    #  - build a kdl.Rotation from quat_xyzw (Rotation.Quaternion(x, y, z, w))
    #  - build a kdl.Vector from position
    #  - combine them into a kdl.Frame (Frame(rotation, vector)) and print it
    #  - get the quaternion back from the frame (frame.M.GetQuaternion())
    #    and use it as quat_xyzw for the motion below.
    #    Later you can use frames to compose transformations
    #    (frame_1 * frame_2) before sending the goal.

    # TODO (slide "Pose Goal", 2nd page):
    #  - create a ReentrantCallbackGroup
    #  - create the MoveIt2 interface using the Tiago parameters defined above
    #  - set the planner: moveit2.planner_id = "RRTConnectkConfigDefault"

    # TODO (slide "Pose Goal", 3rd page):
    #  - spin the node in a background thread with a MultiThreadedExecutor(2);
    #    store the thread in a variable called executor_thread
    #  - wait a bit for initialization: node.create_rate(1.0).sleep()

    # TODO (optional): scale velocity and acceleration of the joints
    # (fraction of the maximum, between 0.0 and 1.0), e.g.
    #   moveit2.max_velocity = 0.5
    #   moveit2.max_acceleration = 0.5

    # TODO (slide "Pose Goal", 3rd page):
    #  - log the target with node.get_logger().info(...)
    #  - move to the target with moveit2.move_to_pose(position=..., quat_xyzw=...)
    #    (try also cartesian=True: the end effector follows a straight line)
    #  - wait for the motion to finish with moveit2.wait_until_executed()

    rclpy.shutdown()
    # TODO: join the executor thread here (executor_thread.join())
    exit(0)


if __name__ == "__main__":
    main()
