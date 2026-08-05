import pytest
from fellowships_monitor import is_valid_opportunity

def test_valid_opportunity():
    """Test a snippet that has BOTH funding and STEM keywords."""
    text = "Join our fully funded summer research program in computer science. Includes an $8000 stipend."
    assert is_valid_opportunity(text) == True

def test_missing_funding():
    """Test a snippet that has STEM, but NO funding keywords."""
    text = "We are looking for volunteer researchers for our physics laboratory. This is an unpaid role."
    assert is_valid_opportunity(text) == False

def test_missing_stem():
    """Test a snippet that has funding, but is NOT related to STEM."""
    text = "We offer a fully funded scholarship for undergraduate students studying Art History and Literature."
    assert is_valid_opportunity(text) == False

def test_empty_string():
    """Test how the logic handles completely empty text."""
    text = ""
    assert is_valid_opportunity(text) == False
