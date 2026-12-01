from src.utils.metrics import calculate_mape


def test_mape_known_value():
    assert round(calculate_mape([10, 20], [11, 18]), 2) == 10.0


def test_mape_skips_zero_truth():
    assert calculate_mape([0, 10], [5, 10]) == 0.0
