import pytest
from rental import calculate_fee

def test_free_period_costs_nothing():
  assert calculate_fee(5) == 0.0

def test_billable_minutes():
  assert calculate_fee(25) == 5.0

def test_daily_cap():
  assert calculate_fee(1000) == 15.0

def test_negative_minutes_raises():
  with pytest.raises(ValueError):
    calculate_fee(-3)
