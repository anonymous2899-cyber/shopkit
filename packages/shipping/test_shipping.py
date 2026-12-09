import pytest

from shipping import shipping_cost


def test_small_parcel_is_flat_rate():
    assert shipping_cost(1.5) == 5


def test_heavy_parcel_costs_more():
    assert shipping_cost(5) == 14


def test_zero_weight_is_rejected():
    with pytest.raises(ValueError):
        shipping_cost(0)
