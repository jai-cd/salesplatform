from flask import Flask, request, jsonify
from core.db import put, get
from integrations.crustdata import enrich

app = Flask(__name__)

@app.route("/accounts/<id>/enrich", methods=["POST"])
def enrich_account(id):
    acct = get(id)
    data = enrich(acct["domain"])
    acct["crustdata"] = data
    put(id, acct)
    return jsonify(acct)
