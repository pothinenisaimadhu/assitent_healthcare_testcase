#!/usr/bin/env python3

import os
import requests
from dotenv import load_dotenv

load_dotenv()

jira_url = os.getenv("JIRA_API_URL")
jira_user = os.getenv("JIRA_USER")
jira_token = os.getenv("JIRA_TOKEN")

print("Testing different project endpoints...")

endpoints = [
    "/rest/api/2/project",
    "/rest/api/3/project", 
    "/rest/api/2/project/search",
    "/rest/agile/1.0/board"
]

for endpoint in endpoints:
    try:
        response = requests.get(
            f"{jira_url}{endpoint}",
            auth=(jira_user, jira_token),
            headers={"Accept": "application/json"},
            timeout=10
        )
        
        print(f"\n{endpoint}: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            if isinstance(data, list):
                print(f"  Found {len(data)} items")
                for item in data[:3]:
                    if 'key' in item:
                        print(f"    - {item.get('key', 'N/A')}: {item.get('name', 'N/A')}")
            elif isinstance(data, dict) and 'values' in data:
                print(f"  Found {len(data['values'])} items")
                for item in data['values'][:3]:
                    if 'key' in item:
                        print(f"    - {item.get('key', 'N/A')}: {item.get('name', 'N/A')}")
        else:
            print(f"  Error: {response.text[:100]}")
            
    except Exception as e:
        print(f"  Exception: {e}")