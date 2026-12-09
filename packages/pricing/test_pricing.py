from pricing import total

def test_total_without_discount():
    assert total([10, 5.5]) == 15.5


def test_total_with_discount():
    assert total([100], discount_pct=15) == 85


def test_total_rounds_to_cents():
    assert total([0.1, 0.2]) == 0.3
