import pytest
from my_math import add

@pytest.fixture
def sample_numbers():
  return(10,20,30)

def test_add_with_fixture(sample_numbers):
  #NOT sample_numbers = a,b,c
  #NOT sample_numbers(a,b,c)
  a,b,c = sample_numbers
  assert add(a,b,c)==60
