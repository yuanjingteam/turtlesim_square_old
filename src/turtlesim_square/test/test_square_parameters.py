import pytest

from turtlesim_square.square_parameters import (
    validate_square_parameters,
)


def test_valid_parameters_are_accepted():
    validate_square_parameters(2.0, 1.0, 1.0)


@pytest.mark.parametrize(
    "values",
    [
        (0.0, 1.0, 1.0),
        (-1.0, 1.0, 1.0),
        (2.0, 0.0, 1.0),
        (2.0, 1.0, -0.5),
    ],
)
def test_non_positive_parameters_are_rejected(values):
    with pytest.raises(ValueError):
        validate_square_parameters(*values)