import math

from turtlesim_square.square_motion import normalize_angle


def test_normalize_angle_wraps_past_pi():
    result = normalize_angle(math.pi + 0.1)
    assert math.isclose(result, -math.pi + 0.1, abs_tol=1e-9)


def test_normalize_angle_keeps_zero():
    assert normalize_angle(0.0) == 0.0