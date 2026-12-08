import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

from turtlesim_square.square_motion import SquareMotion
from turtlesim_square.square_parameters import validate_square_parameters


class SquareDrawer(Node):
    def __init__(self):
        super().__init__("square_drawer")

        self.declare_parameter("side_length", 2.0)
        self.declare_parameter("linear_speed", 1.0)
        self.declare_parameter("angular_speed", 1.0)

        side = self.get_parameter("side_length").value
        linear = self.get_parameter("linear_speed").value
        angular = self.get_parameter("angular_speed").value
        validate_square_parameters(side, linear, angular)

        self.motion = SquareMotion(side, linear, angular)
        self.pose = None
        self.publisher = self.create_publisher(
            Twist, "/turtle1/cmd_vel", 10
        )
        self.subscription = self.create_subscription(
            Pose, "/turtle1/pose", self.on_pose, 10
        )
        self.timer = self.create_timer(1.0 / 30.0, self.on_timer)

    def on_pose(self, msg):
        self.pose = msg

    def on_timer(self):
        linear, angular = self.motion.update(self.pose)
        command = Twist()
        command.linear.x = float(linear)
        command.angular.z = float(angular)
        self.publisher.publish(command)

        if self.motion.done:
            self.get_logger().info("Square complete; turtle stopped.")


def main(args=None):
    rclpy.init(args=args)
    node = SquareDrawer()
    try:
        rclpy.spin(node)
    finally:
        stop = Twist()
        node.publisher.publish(stop)
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()