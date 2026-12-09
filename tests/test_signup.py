import pytest


def test_signup_new_student_success(client, reset_activities):
    """Test successfully signing up a new student for an activity"""
    
    # ARRANGE: Prepare test data
    activity_name = "Chess Club"
    email = "newemail@mergington.edu"
    
    # ACT: Sign up for the activity
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email}
    )
    
    # ASSERT: Verify success response
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert email in data["message"]
    assert activity_name in data["message"]


def test_signup_adds_participant_to_list(client, reset_activities):
    """Test that signup actually adds participant to the activity's participant list"""
    
    # ARRANGE: Prepare test data
    activity_name = "Programming Class"
    email = "testuser@mergington.edu"
    
    # ACT: Sign up for the activity
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email}
    )
    
    # ASSERT: Verify participant was added
    assert response.status_code == 200
    
    # Verify by fetching activities and checking participants list
    activities_response = client.get("/activities")
    activities = activities_response.json()
    activity = activities[activity_name]
    
    assert email in activity["participants"]


def test_signup_duplicate_email_rejected(client, reset_activities):
    """Test that duplicate signup is rejected with 400 error"""
    
    # ARRANGE: Get an already registered participant
    activities_response = client.get("/activities")
    activities = activities_response.json()
    chess_club = activities["Chess Club"]
    existing_participant = chess_club["participants"][0]  # Get first participant
    
    # ACT: Attempt to sign up with the same email
    response = client.post(
        f"/activities/Chess Club/signup",
        params={"email": existing_participant}
    )
    
    # ASSERT: Verify error response
    assert response.status_code == 400
    data = response.json()
    assert "detail" in data
    assert "already signed up" in data["detail"].lower()


def test_signup_invalid_activity_not_found(client, reset_activities):
    """Test that signup for non-existent activity returns 404"""
    
    # ARRANGE: Prepare test data with invalid activity
    invalid_activity = "Nonexistent Activity"
    email = "test@mergington.edu"
    
    # ACT: Attempt to sign up for non-existent activity
    response = client.post(
        f"/activities/{invalid_activity}/signup",
        params={"email": email}
    )
    
    # ASSERT: Verify 404 error
    assert response.status_code == 404
    data = response.json()
    assert "detail" in data
    assert "not found" in data["detail"].lower()


def test_signup_multiple_activities_allowed(client, reset_activities):
    """Test that a student can sign up for multiple different activities"""
    
    # ARRANGE: Prepare test data
    email = "multiactivity@mergington.edu"
    activities_to_join = ["Chess Club", "Drama Club", "Science Club"]
    
    # ACT: Sign up for multiple activities
    for activity_name in activities_to_join:
        response = client.post(
            f"/activities/{activity_name}/signup",
            params={"email": email}
        )
        assert response.status_code == 200
    
    # ASSERT: Verify participant is in all activities
    activities_response = client.get("/activities")
    activities = activities_response.json()
    
    for activity_name in activities_to_join:
        activity = activities[activity_name]
        assert email in activity["participants"]


def test_signup_case_sensitive_email(client, reset_activities):
    """Test that signup treats different email cases as different emails"""
    
    # ARRANGE: Prepare emails with different casing
    lowercase_email = "user@mergington.edu"
    uppercase_email = "USER@mergington.edu"
    
    # ACT: Sign up with lowercase email
    response1 = client.post(
        f"/activities/Chess Club/signup",
        params={"email": lowercase_email}
    )
    assert response1.status_code == 200
    
    # ACT: Sign up with uppercase email (different string)
    response2 = client.post(
        f"/activities/Chess Club/signup",
        params={"email": uppercase_email}
    )
    
    # ASSERT: Both should succeed since they're different strings
    # (Note: In real world, emails should be case-insensitive, but this tests current behavior)
    assert response2.status_code == 200


def test_signup_response_message_format(client, reset_activities):
    """Test that signup response message is properly formatted"""
    
    # ARRANGE: Prepare test data
    activity_name = "Soccer Team"
    email = "soccer@mergington.edu"
    
    # ACT: Sign up for activity
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email}
    )
    
    # ASSERT: Verify message format
    assert response.status_code == 200
    data = response.json()
    message = data["message"]
    
    # Verify message contains both email and activity name
    assert email in message
    assert activity_name in message
    assert "signed up" in message.lower() or "signed" in message.lower()
