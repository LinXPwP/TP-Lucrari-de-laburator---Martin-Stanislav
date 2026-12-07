from collections import Counter
import pytest
from arsenal.aparare.detector import suspecti


def test_pragul():
    assert suspecti(Counter({"a": 13, "b": 2})) == [("a", 13)]


def test_prag_invalid():
    with pytest.raises(ValueError):
        suspecti({}, 0)
