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

jira_link = f'{url}/browsea/{ticket_key}'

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