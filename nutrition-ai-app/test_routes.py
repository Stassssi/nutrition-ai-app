from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

# Try all possible user routes
print("=== Testing User Routes ===")
print("\nPOST /api/users:")
resp = client.post('/api/users', json={
    "user_id": "test_001",
    "email": "test@example.com",
    "username": "testuser",
    "gender": "male",
    "age": 30,
    "weight": 75.0,
    "height": 180.0,
    "activity_level": "moderately_active"
})
print(f"Status: {resp.status_code}")
if resp.status_code == 405:
    print(f"Error: {resp.json()}")

print("\nGET /api/users/:")
resp = client.get('/api/users/')
print(f"Status: {resp.status_code}")

print("\nGET /api/users/{user_id}:")
resp = client.get('/api/users/test123')
print(f"Status: {resp.status_code}")

# Try products routes  
print("\n=== Testing Products Routes ===")
print("\nGET /api/products:")
resp = client.get('/api/products')
print(f"Status: {resp.status_code}")
if resp.status_code == 200:
    print(f"Result: {resp.json()}")
