import pytest

from r3.r3 import addone, hello_world


@pytest.mark.parametrize(
    "test_input, expected",
    [
        ("testing", "Hello world!: testing"),
        ("123", "Hello world!: 123"),
    ],
)
def test_hello_world(test_input, expected):
    assert hello_world(test_input) == expected


@pytest.mark.parametrize(
    "number, expected",
    [
        (5, 6),
        (0, 1),
        (-1, 0),
    ],
)
def test_addone(number, expected):
    assert addone(number) == expected


def test_addone_rejects_float():
    with pytest.raises(TypeError, match="integer"):
        addone(1.5)
