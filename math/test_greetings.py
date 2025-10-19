import pytest
from greetings import greet

@pytest.fixture
def sample_name():
    return "Aarun"

def test_greet_with_fixture(sample_name):
    result = greet(sample_name)
    assert result=="Hello Aarun"