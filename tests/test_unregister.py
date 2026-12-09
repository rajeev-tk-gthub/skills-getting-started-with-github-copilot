import pytest


def test_unregister_existing_participant_success(client, reset_activities):
    """Test successfully unregistering an existing participant"""
    
    # ARRANGE: Get an existing participant
    activities_response = client.get("/activities")
    activities = activities_response.json()
    chess_club = activities["Chess Club"]
    participant_to_remove = chess_club["participants"][0]  # Get first participant
    activity_name = "Chess Club"
    
    # ACT: Unregister the participant
    response = client.delete(
        f"/activities/{activity_name}/unregister",
        params={"email": participant_to_remove}
    )
    
    # ASSERT: Verify success response
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert participant_to_remove in data["message"]
    assert activity_name in data["message"]


def test_unregister_removes_participant_from_list(client, reset_activities):
    """Test that unregister actually removes participant from the list"""
    
    # ARRANGE: Get an existing participant
    activities_response = client.get("/activities")
    activities = activities_response.json()
    programming_class = activities["Programming Class"]
    participant_to_remove = programming_class["participants"][0]
    activity_name = "Programming Class"
    
    # ACT: Unregister the participant
    response = client.delete(
        f"/activities/{activity_name}/unregister",
        params={"email": participant_to_remove}
    )
    
    # ASSERT: Verify participant was removed
    assert response.status_code == 200
    
    # Verify by fetching activities and checking participants list
    activities_response = client.get("/activities")
    activities = activities_response.json()
    activity = activities[activity_name]
    
    assert participant_to_remove not in activity["participants"]


def test_unregister_nonexistent_participant_error(client, reset_activities):
    """Test that unregistering a non-registered participant returns 400"""
    
    # ARRANGE: Prepare data for non-registered participant
    activity_name = "Chess Club"
    email = "notregistered@mergington.edu"
    
    # ACT: Attempt to unregister someone not in the activity
    response = client.delete(
        f"/activities/{activity_name}/unregister",
        params={"email": email}
    )
    
    # ASSERT: Verify 400 error
    assert response.status_code == 400
    data = response.json()
    assert "detail" in data
    assert "not registered" in data["detail"].lower()


def test_unregister_invalid_activity_not_found(client, reset_activities):
    """Test that unregister for non-existent activity returns 404"""
    
    # ARRANGE: Prepare test data with invalid activity
    invalid_activity = "Nonexistent Activity"
    email = "test@mergington.edu"
    
    # ACT: Attempt to unregister from non-existent activity
    response = client.delete(
        f"/activities/{invalid_activity}/unregister",
        params={"email": email}
    )
    
    # ASSERT: Verify 404 error
    assert response.status_code == 404
    data = response.json()
    assert "detail" in data
    assert "not found" in data["detail"].lower()


def test_unregister_then_resign_up_allowed(client, reset_activities):
    """Test that a student can re-register after unregistering"""
    
    # ARRANGE: Prepare test data
    activity_name = "Drama Club"
    email = "reregister@mergington.edu"
    
    # ACT: Sign up for activity
    response1 = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email}
    )
    assert response1.status_code == 200
    
    # ACT: Unregister from activity
    response2 = client.delete(
        f"/activities/{activity_name}/unregister",
        params={"email": email}
    )
    assert response2.status_code == 200
    
    # ACT: Sign up again for same activity
    response3 = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email}
    )
    
    # ASSERT: Re-signup should succeed
    assert response3.status_code == 200
    
    # Verify participant is now in the activity
    activities_response = client.get("/activities")
    activities = activities_response.json()
    activity = activities[activity_name]
    assert email in activity["participants"]


def test_unregister_response_message_format(client, reset_activities):
    """Test that unregister response message is properly formatted"""
    
    # ARRANGE: Get an existing participant
    activities_response = client.get("/activities")
    activities = activities_response.json()
    art_workshop = activities["Art Workshop"]
    participant_to_remove = art_workshop["participants"][0]
    activity_name = "Art Workshop"
    
    # ACT: Unregister the participant
    response = client.delete(
        f"/activities/{activity_name}/unregister",
        params={"email": participant_to_remove}
    )
    
    # ASSERT: Verify message format
    assert response.status_code == 200
    data = response.json()
    message = data["message"]
    
    # Verify message contains both email and activity name
    assert participant_to_remove in message
    assert activity_name in message
    assert ("unregistered" in message.lower() or "removed" in message.lower())


def test_unregister_multiple_participants_independently(client, reset_activities):
    """Test that unregistering one participant doesn't affect others in same activity"""
    
    # ARRANGE: Get the Basketball Club and its participants
    activities_response = client.get("/activities")
    activities = activities_response.json()
    basketball = activities["Basketball Club"]
    participants = basketball["participants"].copy()
    
    if len(participants) < 2:
        pytest.skip("Activity needs at least 2 participants for this test")
    
    first_participant = participants[0]
    second_participant = participants[1]
    
    # ACT: Unregister only the first participant
    response = client.delete(
        f"/activities/Basketball Club/unregister",
        params={"email": first_participant}
    )
    
    # ASSERT: First participant removed, second still present
    assert response.status_code == 200
    
    activities_response = client.get("/activities")
    activities = activities_response.json()
    basketball = activities["Basketball Club"]
    
    assert first_participant not in basketball["participants"]
    assert second_participant in basketball["participants"]
