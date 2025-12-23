import pytest
from unittest.mock import patch , Mock
import cache as db
from datetime import datetime , timedelta
import requests
import client

def test_get_user_success():
    with patch('client.get_from_cache') as mock_get_cache , \
         patch('client.requests.get') as mock_requests,\
         patch('client.save_to_cache'):
             mock_get_cache.return_value = None
             mock_requests.return_value.status_code = 200
             mock_requests.return_value.json.return_value = {
                 "login": "jandaghi14", 
                 "name": "Loolo",
                 "public_repos": 14, 
                 "followers": 2,    
                 "following": 5
                 } 
        
             response = client.get_user("jandaghi14")
             assert response['login'] == 'jandaghi14'
             assert response['name'] == "Loolo"
        
def test_user_not_found():
    with patch('client.get_from_cache') as mock_cache,patch('client.requests.get') as mock_requests:
        mock_cache.return_value = None
        mock_requests.return_value.status_code = 404
        response = client.get_user("jandaghi14")
        assert response is None
            
def test_get_user_from_cache():
    with patch('client.get_from_cache') as mock_cach,\
        patch('client.requests.get') as mock_requests:
        mock_cach.return_value= {
                 "login": "jandaghi14", 
                 "name": "Loolo",
                 "public_repos": 14, 
                 "followers": 2,    
                 "following": 5
                 } 
        response = client.get_user("ali")
        assert response["login"] == "jandaghi14"
        mock_requests.assert_not_called


def test_get_repos_success():
    with patch ('client.get_from_cache') as mock_cache,\
        patch ('client.requests.get') as mock_request,\
            patch('client.save_to_cache'):
                mock_cache.return_value = None
                mock_request.return_value.status_code = 200
                mock_request.return_value.json.return_value = [
    {
        "name": "repo01",
        "stargazers_count": 5,
        "description": "description"
    },
    {
        "name": "repo02",
        "stargazers_count": 5,
        "description": "description"
    },
    {
        "name": "repo03",
        "stargazers_count": 5,
        "description": "description"
    },
    {
        "name": "repo04",
        "stargazers_count": 5,
        "description": "description"
    },
    {
        "name": "repo05",
        "stargazers_count": 5,
        "description": "description"
    }
                ]
                response = client.get_repos("jandaghi")
                print(response)
                assert response[0]["name"] == "repo01"
                assert len(response) == 5

def test_get_repos_empty():
    with patch('client.get_from_cache') as mock_cache, \
         patch('client.requests.get') as mock_request, \
         patch('client.save_to_cache'):
        
        mock_cache.return_value = None
        mock_request.return_value.status_code = 200
        mock_request.return_value.json.return_value = []  # Empty list
        
        response = client.get_repos("jandaghi")
        
        assert response == []  # Should return empty list
        assert len(response) == 0
    
def test_get_repos_from_cache():
    with patch('client.get_from_cache') as mock_cache,\
        patch('client.requests.get') as mock_request:
            mock_cache.return_value = [{'name': 'beginner-flask-notes-api', 'stars': 0, 'description': 'Simple note-taking REST API built with Flask and SQLite featuring full CRUD operations'}, {'name': 'beginner-rest-api-flask-task', 'stars': 0, 'description': '"Flask REST API with CRUD operations for task management. Supports GET, POST, PUT, DELETE methods."'}, {'name': 'elementary---API-weather-request-SQLigh3-pytest---unittest', 'stars': 0, 'description': 'elementary - API weather request, SQLigh3, pytest - unittest'}, {'name': 'Elementary---expense-tracker-from-memory', 'stars': 0, 'description': 'Expense tracker , CSV, Pytest , Decorators'}, {'name': 'elementary---flask---decorator-for-authentication', 'stars': 0, 'description': 'an elementary app for training authentication with decorator . Flask . notes are saved and retrieve and delete and show'}]
            response = client.get_repos("test")
            assert response[0]['name'] == 'beginner-flask-notes-api'

from unittest.mock import MagicMock

def test_retry_on_connection_error():
    with patch('client.get_from_cache') as mock_cache, \
         patch('client.requests.get') as mock_request, \
         patch('client.save_to_cache'):
        
        mock_cache.return_value = None
        
        # Create fake success response
        success_response = MagicMock()
        success_response.status_code = 200
        success_response.json.return_value = [
            {"name": "repo1", "stargazers_count": 10, "description": "desc"}
        ]
        
        # Fail twice, then succeed
        mock_request.side_effect = [
            requests.exceptions.ConnectionError(),  # Call 1: FAIL
            requests.exceptions.ConnectionError(),  # Call 2: FAIL
            success_response                         # Call 3: SUCCESS
        ]
        
        response = client.get_repos("test")
        
        assert response is not None
        assert mock_request.call_count == 3  # Verify it tried 3 times
    
def test_retry_max_attempts_exceeded():
    with patch('client.get_from_cache') as mock_cache, patch('client.requests.get') as mock_request:
        mock_cache.return_value = None
        mock_request.side_effect = [
            requests.exceptions.ConnectionError,
            requests.exceptions.ConnectionError,
            requests.exceptions.ConnectionError
        ]
        response = client.get_repos("test")
        assert "After" in response
        assert mock_request.call_count == 3

def test_rate_limit_handler():    
    with patch('client.get_from_cache') as mock_cache, \
        patch('client.requests.get') as mock_request:
            mock_cache.return_value = None
            mock_request.return_value.status_code = 403
            mock_request.return_value.json.return_value = []

            response = client.get_repos("test")
            assert response is None

    
    
    
    
    