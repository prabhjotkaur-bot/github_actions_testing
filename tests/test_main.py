import pytest
from app.main import convert_lower_case

@pytest.fixture
def sample_data():
    return "Prabhjot"

@pytest.fixture
def sample_out():
    return "prabhjot"

def test_lower_case(sample_data,sample_out):
    assert convert_lower_case(sample_data) == sample_out
