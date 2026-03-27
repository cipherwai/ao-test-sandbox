# Phase 6 LiteLLM validation - test file
# Contains intentional issues for security agent to detect

def get_user(user_id):
    query = "SELECT * FROM users WHERE id = " + user_id
    return query

API_KEY = "sk-test-notarealkey-justfortesting"

def fetch_data(url):
    import requests
    return requests.get(url, verify=False)
