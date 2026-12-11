from batch_calculator import process_calculation

def test_process_calculation():
	assert process_calculation("add", "5", "6") == ("OK", 11, "") 

def test_subtract():
	assert process_calculation("subtract", "6", "5") == ("OK", 1, "")

def test_multiply():
        assert process_calculation("multiply", "6", "5") == ("OK", 30, "")

def test_divide():
        assert process_calculation("divide", "30", "5") == ("OK", 6, "")

def test_divide_uneven():
        assert process_calculation("divide", "6", "5") == ("OK", 1.2, "")

def test_negatives():
        assert process_calculation("subtract", "-6", "-5") == ("OK", -1, "")

def test_decimals():
        assert process_calculation("multiply", "6.5", "5.6") == ("OK", 36.4, "")

def test_whitespace():
        assert process_calculation(" add ", " 6 ", " 5 ") == ("OK", 11, "")


def test_UNKNOWN_OPERATION():
        assert process_calculation("double", "6", "5") == ("ERROR", "", "UNKNOWN_OPERATION")

def test_INVALID_NUMBER():
        assert process_calculation("add", "hello", "5") == ("ERROR", "", "INVALID_NUMBER")

def test_DIVISION_BY_ZERO():
        assert process_calculation("divide", "6", "0") == ("ERROR", "", "DIVISION_BY_ZERO")

def test_ERROR_PRIORITY():
        assert process_calculation("double", "hello", "0") == ("ERROR", "", "UNKNOWN_OPERATION")

def test_ERROR_PRIORITY_2():
        assert process_calculation("divide", "hello", "0") == ("ERROR", "", "INVALID_NUMBER")

