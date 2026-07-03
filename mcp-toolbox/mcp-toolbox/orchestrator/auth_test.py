#!/usr/bin/env python3

import os
import requests
from dotenv import load_dotenv

load_dotenv()

jira_url = os.getenv("JIRA_API_URL")
jira_user = os.getenv("JIRA_USER")
jira_token = os.getenv("JIRA_TOKEN")

print(f"Testing authentication...")

try:
    response = requests.get(
        f"{jira_url}/rest/api/3/myself",
        auth=(jira_user, jira_token),
        headers={"Accept": "application/json"},
        timeout=10
    )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        user = response.json()
        print(f"Authenticated as: {user['displayName']} ({user['emailAddress']})")
    else:
        print(f"Response: {response.text}")
        
except Exception as e:
    print(f"Error: {e}")