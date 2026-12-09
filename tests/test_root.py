import pytest


def test_root_redirects_to_index(client):
    """Test that GET / redirects to static index.html"""
    
    # ARRANGE: No special setup needed for this test
    
    # ACT: Make a GET request to root endpoint, follow redirects=False to see redirect
    response = client.get("/", follow_redirects=False)
    
    # ASSERT: Verify redirect response
    assert response.status_code in [307, 303]  # FastAPI uses 307 Temporary Redirect
    assert response.headers["location"] == "/static/index.html"


def test_root_redirect_target_exists(client):
    """Test that the redirect target /static/index.html is reachable"""
    
    # ARRANGE: No special setup needed
    
    # ACT: Follow the redirect to the target location
    response = client.get("/", follow_redirects=True)
    
    # ASSERT: Verify the final destination is accessible
    assert response.status_code == 200
