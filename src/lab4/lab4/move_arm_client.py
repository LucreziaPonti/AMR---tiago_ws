import rclpy
from rclpy.node import Node

# Service type defined in the lab4_interfaces pkg (slide "Exercise - Part 2: Service Interface")
from lab4_interfaces.srv import MoveToPose


def main(args=None):
    rclpy.init(args=args)

    node = Node("move_arm_client")

    # Target pose of the end effector (arm_tool_link) w.r.t. base_link
    position = [0.5, 0.0, 1.0]
    quat_xyzw = [1.0, 0.0, 0.0, 0.0]
    cartesian = False

    # TODO (slide "Exercise - Part 2"):
    #  1. create the client: node.create_client(MoveToPose, "move_to_pose"), and wait
    #     for the server: while not client.wait_for_service(timeout_sec=1.0): log and retry
    #  2. create the request (MoveToPose.Request()) and fill request.target.position,
    #     request.target.orientation and request.cartesian with the values above
    #  3. call the service with client.call_async(request), and wait for the response
    #     with rclpy.spin_until_future_complete(node, future)
    #  4. get the response (future.result()) and log success and message

    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
