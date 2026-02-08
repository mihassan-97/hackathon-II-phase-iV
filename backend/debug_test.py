#!/usr/bin/env python
import traceback
import sys

try:
    from main import app
    print("✓ Main imported successfully")
    
    from fastapi.testclient import TestClient
    print("✓ TestClient imported")
    
    client = TestClient(app)
    print("✓ TestClient created")
    
    response = client.post("/chat", json={"message": "hello"})
    print(f"✓ Response status: {response.status_code}")
    print(f"Response: {response.json()}")
    
except Exception as e:
    print(f"✗ Error: {type(e).__name__}: {e}")
    traceback.print_exc()
