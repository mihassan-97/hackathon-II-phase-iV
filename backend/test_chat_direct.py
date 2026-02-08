#!/usr/bin/env python
import sys
sys.path.insert(0, 'c:\\Users\\abc\\Desktop\\hackathon 2 phase 3\\backend')

from main import app
from fastapi.testclient import TestClient

client = TestClient(app)
response = client.post("/chat", json={"message": "Summarize my todos"})
print(response.json())
