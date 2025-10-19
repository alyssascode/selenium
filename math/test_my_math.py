from my_math import add, modulo, subtract

def test_add_numbers():
  result=add(1,2,3)
  assert result==6

def test_modulo():
  mresult=modulo(10,4)
  assert mresult==2

def test_subtract():
  sresult=subtract(100,25)
  assert sresult==75