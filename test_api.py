"""
Simple test script to verify API endpoints
Run after starting the Flask server with: python app.py
"""

import requests
import json

BASE_URL = "http://localhost:5000/api"

def test_submit_application():
    print("\n=== Testing Application Submission ===")
    data = {
        "name": "John Doe",
        "age": 35,
        "income": 75000,
        "employment_status": "employed",
        "credit_score": 720,
        "existing_emis": 15000
    }
    
    response = requests.post(f"{BASE_URL}/applications", json=data)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    return response.json().get('data', {}).get('applicant_id')

def test_get_application(app_id):
    print(f"\n=== Testing Get Application {app_id} ===")
    response = requests.get(f"{BASE_URL}/applications/{app_id}")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def test_list_applications():
    print("\n=== Testing List Applications ===")
    response = requests.get(f"{BASE_URL}/applications/list")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def test_dashboard():
    print("\n=== Testing Dashboard ===")
    response = requests.get(f"{BASE_URL}/dashboard")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

def test_validation_errors():
    print("\n=== Testing Validation Errors ===")
    data = {
        "name": "Jane Doe",
        "age": 15,  # Invalid age
        "income": -5000,  # Invalid income
        "employment_status": "invalid_status",
        "credit_score": 200,  # Invalid credit score
        "existing_emis": -1000
    }
    
    response = requests.post(f"{BASE_URL}/applications", json=data)
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")

if __name__ == "__main__":
    print("Starting API Tests...")
    print("Make sure the Flask server is running on http://localhost:5000")
    
    try:
        # Test validation errors first
        test_validation_errors()
        
        # Test successful application
        app_id = test_submit_application()
        
        if app_id:
            test_get_application(app_id)
        
        test_list_applications()
        test_dashboard()
        
        print("\n=== All Tests Completed ===")
    except requests.exceptions.ConnectionError:
        print("\nError: Could not connect to the server. Make sure Flask is running.")
    except Exception as e:
        print(f"\nError: {str(e)}")
