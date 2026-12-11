from batch_calculator import process_calculation

def test_process_calculation():
	assert process_calculation("add", "5", "6") == ("OK", 11, "") 

