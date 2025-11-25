from Coverage_app.math_utils import square, cube

def test_square():
    assert square(4) == 16

def test_cube():
    assert cube(3) == 27
