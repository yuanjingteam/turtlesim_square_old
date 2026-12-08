def validate_square_parameters(
    side_length: float,
    linear_speed: float,
    angular_speed: float,
) -> None:
    """Reject unsafe or meaningless square drawing parameters."""
    if side_length <= 0.0:
        raise ValueError("side_length must be > 0")

    if linear_speed <= 0.0:
        raise ValueError("linear_speed must be > 0")

    if angular_speed <= 0.0:
        raise ValueError("angular_speed must be > 0")