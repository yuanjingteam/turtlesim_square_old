import math


def normalize_angle(angle: float) -> float:
    """Normalize an angle to [-pi, pi]."""
    return math.atan2(math.sin(angle), math.cos(angle))


class SquareMotion:
    """Four straight segments and four quarter turns."""

    def __init__(
        self, side_length, linear_speed, angular_speed,
        distance_tolerance=0.04, angle_tolerance=0.03,
    ):
        self.side_length = side_length
        self.linear_speed = linear_speed
        self.angular_speed = angular_speed
        self.distance_tolerance = distance_tolerance
        self.angle_tolerance = angle_tolerance
        self.state = "drive"
        self.segment_start = None
        self.turn_start = None
        self.turn_count = 0
        self.done = False

    def update(self, pose):
        if pose is None or self.done:
            return 0.0, 0.0

        if self.state == "drive":
            if self.segment_start is None:
                self.segment_start = (pose.x, pose.y)
            dx = pose.x - self.segment_start[0]
            dy = pose.y - self.segment_start[1]
            travelled = math.hypot(dx, dy)

            if travelled < self.side_length - self.distance_tolerance:
                return self.linear_speed, 0.0

            self.state = "turn"
            self.turn_start = pose.theta
            return 0.0, 0.0

        turned = normalize_angle(pose.theta - self.turn_start)
        if turned < math.pi / 2.0 - self.angle_tolerance:
            return 0.0, self.angular_speed

        self.turn_count += 1
        if self.turn_count == 4:
            self.done = True
            return 0.0, 0.0

        self.segment_start = (pose.x, pose.y)
        self.state = "drive"
        self.turn_start = None
        return 0.0, 0.0