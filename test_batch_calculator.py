from batch_calculator import process_calculation

def test_batch_addition():
    result = process_calculation("add", "2", "3")

    assert result == ("OK", 5, "")
