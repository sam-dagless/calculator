from calculator import add, subtraction, multiply, divide, CircleArea

def test_add():
	assert add(2, 3) == 5

def test_divide():
	assert divide(6, 2) == 3

def test_subtract():
	assert subtraction(5,3) == 2

def test_multiply():
	assert  multiply(6,2) == 12

def test_divide_eneven():
	#arrange
	a,b =5,2
	#act
	result =divide(a,b)
	#assert
	assert result ==2.5

def test_CircleArea():
        assert CircleArea(-4) == "Error"
