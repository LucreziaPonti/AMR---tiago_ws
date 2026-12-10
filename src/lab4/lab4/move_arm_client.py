import rclpy
from rclpy.node import Node

# Service type defined in the lab4_interfaces pkg (slide "Exercise - Part 2: Service Interface")
from lab4_interface.srv import MoveToPose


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
    client = node.create_client(MoveToPose, "move_to_pose")
    while not client.wait_for_service(timeout_sec=1.0):
        node.get_logger().info("Waiting for the move_to_pose service to be available...")

    #  2. create the request (MoveToPose.Request()) and fill request.target.position,
    #     request.target.orientation and request.cartesian with the values above
    req = MoveToPose.Request()
    req.target.position.x = position[0]
    req.target.position.y = position[1]
    req.target.position.z = position[2]
    req.target.orientation.x = quat_xyzw[0]
    req.target.orientation.y = quat_xyzw[1]
    req.target.orientation.z = quat_xyzw[2]
    req.target.orientation.w = quat_xyzw[3]
    req.cartesian = cartesian
    #  3. call the service with client.call_async(request), and wait for the response
    #     with rclpy.spin_until_future_complete(node, future)
    client_future = client.call_async(req)
    rclpy.spin_until_future_complete(node, client_future)
    #  4. get the response (future.result()) and log success and message
    response = client_future.result()
    if response.success:
        node.get_logger().info(f"Service call succeeded: {response.message}")
    else:
        node.get_logger().error(f"Service call failed: {response.message}")

    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
