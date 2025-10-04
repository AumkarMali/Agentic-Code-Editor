from src.solution import two_sum


def test_basic():
    assert sorted(two_sum([2, 7, 11, 15], 9)) == [0, 1]


def test_dupes():
    assert sorted(two_sum([3, 3], 6)) == [0, 1]


def test_none():
    assert two_sum([1, 2, 3], 7) == []


def test_negatives():
    assert sorted(two_sum([-1, -2, -3, -4, -5], -8)) == [2, 4]
