import pytest

@pytest.mark.parametrize('a, b, sum_result', [(1, 2, 4), (4, 5, 9)])
def test_add(a, b, sum_result):
    assert a + b == sum_result
    