import pytest
from click.testing import CliRunner

from r3.r3 import hello_world
from r3.scripts.r3_script import r3_cli


@pytest.mark.parametrize(
    "test_input, expected",
    [
        ("testing", "Hello world!: testing"),
        ("123", "Hello world!: 123"),
    ],
)
def test_hello_world(test_input, expected):
    assert hello_world(test_input) == expected


def test_addone_command():
    result = CliRunner().invoke(r3_cli, ["--addone", "5"])

    assert result.exit_code == 0
    assert result.output == "6\n"


def test_addone_command_rejects_non_integer():
    result = CliRunner().invoke(r3_cli, ["--addone", "abc"])

    assert result.exit_code == 2
    assert "integer" in result.output
