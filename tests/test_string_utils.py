from Coverage_app.string_utils import reverse_string, to_upper

def test_reverse_string():
    assert reverse_string("abc") == "cba"

def test_to_upper():
    assert to_upper("hello") == "HELLO"
