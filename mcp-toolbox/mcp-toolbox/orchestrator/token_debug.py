#!/usr/bin/env python3

import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("JIRA_TOKEN")
print(f"Token length: {len(token) if token else 'None'}")
print(f"Token starts with: {token[:20] if token else 'None'}...")
print(f"Token ends with: ...{token[-20:] if token else 'None'}")