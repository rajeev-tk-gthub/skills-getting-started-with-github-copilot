import pytest


def test_get_activities_returns_200(client):
    """Test that GET /activities returns a 200 OK response"""
    
    # ARRANGE: No special setup needed for read-only test
    
    # ACT: Fetch all activities
    response = client.get("/activities")
    
    # ASSERT: Verify success response
    assert response.status_code == 200


def test_activities_response_structure(client):
    """Test that activities response has correct structure"""
    
    # ARRANGE: No special setup needed
    
    # ACT: Fetch all activities
    response = client.get("/activities")
    activities = response.json()
    
    # ASSERT: Verify response is a dictionary
    assert isinstance(activities, dict)
    assert len(activities) > 0
    
    # Verify each activity has required fields
    for activity_name, activity_data in activities.items():
        assert isinstance(activity_name, str)
        assert isinstance(activity_data, dict)
        assert "description" in activity_data
        assert "schedule" in activity_data
        assert "max_participants" in activity_data
        assert "participants" in activity_data


def test_activities_have_participants_list(client):
    """Test that all activities have participants as a list"""
    
    # ARRANGE: No special setup needed
    
    # ACT: Fetch all activities
    response = client.get("/activities")
    activities = response.json()
    
    # ASSERT: Verify participants field is a list
    for activity_name, activity_data in activities.items():
        assert isinstance(activity_data["participants"], list)
        # Verify all participants are email strings
        for participant in activity_data["participants"]:
            assert isinstance(participant, str)
            assert "@" in participant


def test_activities_max_participants_is_valid(client):
    """Test that max_participants field is a positive integer"""
    
    # ARRANGE: No special setup needed
    
    # ACT: Fetch all activities
    response = client.get("/activities")
    activities = response.json()
    
    # ASSERT: Verify max_participants is valid
    for activity_name, activity_data in activities.items():
        max_participants = activity_data["max_participants"]
        assert isinstance(max_participants, int)
        assert max_participants > 0


def test_specific_activity_exists(client):
    """Test that expected activities exist in the system"""
    
    # ARRANGE: Define expected activities
    expected_activities = ["Chess Club", "Programming Class", "Gym Class"]
    
    # ACT: Fetch all activities
    response = client.get("/activities")
    activities = response.json()
    
    # ASSERT: Verify expected activities are present
    for activity_name in expected_activities:
        assert activity_name in activities
