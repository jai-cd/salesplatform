import os, requests

def enrich(domain):
    r = requests.post("https://api.crustdata.com/company/enrich",
        json={"domains":[domain]},
        headers={"Authorization": f"Token {os.environ['CRUSTDATA_API_KEY']}"})
    return r.json()
