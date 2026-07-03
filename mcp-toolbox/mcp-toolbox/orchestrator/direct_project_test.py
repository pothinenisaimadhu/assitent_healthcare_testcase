#!/usr/bin/env python3

import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()

jira_url = os.getenv("JIRA_API_URL")
jira_user = os.getenv("JIRA_USER")
jira_token = os.getenv("JIRA_TOKEN")

print(f"Testing direct access to TC project...")

try:
    response = requests.get(
        f"{jira_url}/rest/api/3/project/TC",
        auth=(jira_user, jira_token),
        headers={"Accept": "application/json"},
        timeout=10
    )
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        project = response.json()
        print(f"Project found: {project['name']} ({project['key']})")
    else:
        print(f"Response: {response.text}")
        
except Exception as e:
    print(f"Error: {e}")