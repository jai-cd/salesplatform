# existing DB layer (pre-hackathon)
ACCOUNTS = {}
def get(id): return ACCOUNTS.get(id)
def put(id, row): ACCOUNTS[id] = row
