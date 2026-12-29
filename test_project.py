from project import check_answer, calculate_accuracy

def test_check_answer():
    assert check_answer("mitochondria", "mitochondria") == "✅Correct"
    assert check_answer("Nucleus", "mitochondria") == "❌Incorrect"
    assert check_answer("Cytoplasm", "Cytoplasm") == "✅Correct"

def test_calculate_accuracy():
    assert calculate_accuracy(10, 10) == 100
    assert calculate_accuracy(5, 10) == 50
    assert calculate_accuracy(0, 0) == 0