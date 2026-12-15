import requests
import os
from dotenv import load_dotenv
import json
import re

load_dotenv()

url = os.getenv("JIRA_BASE_URL")
git_token = os.getenv("GITHUB_TOKEN")
jira_acess_key = os.getenv("JIRA_ACCESS_KEY")
jira_mail = os.getenv("JIRA_MAIL")

def extract_ticket(text):
    
    jira_link = f'{url}/browse/{ticket_key}'