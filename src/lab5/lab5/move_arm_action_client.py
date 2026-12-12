import rclpy
from action_msgs.msg import GoalStatus
from rclpy.action import ActionClient
from rclpy.node import Node

# Action type defined in the lab5_interfaces pkg (slide "Exercise: Action Interface")
from lab5_interfaces.action import MoveToPose


def main(args=None):
    rclpy.init(args=args)

    node = Node("move_arm_action_client")

    # Target pose of the end effector (arm_tool_link) w.r.t. base_link
    position = [0.5, 0.0, 1.0]
    quat_xyzw = [1.0, 0.0, 0.0, 0.0]
    cartesian = False

    # > 0: cancel the goal if it is not finished after this time [s]
    cancel_after = 0.0

    # Called every time the server publishes a feedback
    def feedback_callback(feedback_msg):
        # TODO (slide "Exercise: Client Node"):
        #  log feedback_msg.feedback.state and feedback_msg.feedback.distance
        pass

    # TODO (slide "Exercise: Client Node"):
    #  1. create the client: ActionClient(node, MoveToPose, "move_to_pose"), and wait
    #     for the server: while not client.wait_for_server(timeout_sec=1.0): log and retry
    #  2. create the goal (MoveToPose.Goal()) and fill goal.target.position,
    #     goal.target.orientation and goal.cartesian with the values above
    #  3. send the goal with client.send_goal_async(goal, feedback_callback=feedback_callback),
    #     and wait until it is accepted or rejected with rclpy.spin_until_future_complete()
    #  4. goal_handle = send_goal_future.result(): if not goal_handle.accepted, log an error,
    #     destroy the node, shut down and return
    #  5. result_future = goal_handle.get_result_async()
    #     - if cancel_after > 0.0: spin until result_future is complete with
    #       timeout_sec=cancel_after; if it is still not done(), log, call
    #       goal_handle.cancel_goal_async() and spin until that future is complete
    #     - spin until result_future is complete
    #  6. log the result (result_future.result().result: success and message) according to
    #     the final status (result_future.result().status): GoalStatus.STATUS_SUCCEEDED,
    #     GoalStatus.STATUS_CANCELED, or else aborted

    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
