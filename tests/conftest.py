import pytest
from fastapi.testclient import TestClient
from src.app import app, activities
import copy


@pytest.fixture
def client():
    """Provide a TestClient for the FastAPI app"""
    return TestClient(app)


@pytest.fixture(autouse=True)
def reset_activities(client):
    """Reset activities to known state before and after each test
    
    ARRANGE: Capture the initial state so tests start with consistent data
    """
    # Create a deep copy of the initial activities state before the test
    initial_state = copy.deepcopy(activities)
    
    yield  # Test runs here
    
    # Restore activities to the initial state after the test
    # This ensures complete test isolation
    activities.clear()
    activities.update(copy.deepcopy(initial_state))
