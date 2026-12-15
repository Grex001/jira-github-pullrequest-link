import requests
import os
from dotenv import load_dotenv
import json
import re

load_dotenv()

url = os.getenv("JIRA_BASE_URL")
base_url = f'{url}'