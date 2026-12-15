import requests
import os
from dotenv import load_dotenv
import json
import re
from jira import JIRA


load_dotenv()




ticket_key = 'KAN-1'
url = os.getenv("JIRA_BASE_URL")
git_token = os.getenv("GITHUB_TOKEN")
jira_acess_key = os.getenv("JIRA_ACCESS_KEY")
jira_mail = os.getenv("JIRA_MAIL")
jira_link = f'{url}/browse/{ticket_key}'

endpoint = f"{url}/rest/api/3/issue/{ticket_key}"
headers = {"Accept": "application/json"}

response = requests.get(endpoint, headers=headers,auth=(jira_mail, jira_acess_key))
print(response.json())



def edit_jira_ticket(ticket_key, summary=None, description=None, priority=None, labels=None):
    fields = {}
    if summary is not None:
        fields["summary"] = summary
    if description is not None:
        fields["description"] = description
    if priority is not None:
        fields["priority"] = {"name": priority}
    if labels is not None:
        fields["labels"] = labels