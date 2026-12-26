import pytest

from ancolia.design.axes import AXES, DEFAULT, master_locations
from ancolia.design.params import params_at


def test_default_master_comes_first():
    assert master_locations()[0] == DEFAULT


def test_masters_cover_every_extreme():
    for axis in AXES:
        assert {location[axis.tag] for location in master_locations()} == set(axis.stops)


def test_weight_outside_the_axis_is_rejected():
    with pytest.raises(ValueError):
        params_at({**DEFAULT, "wght": 900})
