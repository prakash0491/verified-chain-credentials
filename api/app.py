from flask import Flask, request, jsonify

from blockchain.blockchain import Blockchain
from blockchain.crypto import *
from blockchain.node import broadcast, NODE_ID
from blockchain.voting import vote_on_transaction
from blockchain.sync import sync_chain
from utils.qr_utils import generate_qr
from utils.pdf_generator import generate_certificate
from flask import Flask, request, jsonify
from flask import Flask, request, jsonify, render_template
from flask import Flask, request, jsonify, render_template, redirect, session

# --------------------------------------------------
# App + Blockchain Initialization
# --------------------------------------------------

app = Flask(__name__)
app.secret_key = "super-secret-key"
blockchain = Blockchain()
sync_chain(blockchain)
private_key, public_key = generate_keys()
AUTHORIZED_USERS = {
    "pes_university": "admin123",
    "iit_demo": "admin123"
}


# --------------------------------------------------
# ISSUE DEGREE (PUBLIC NODE ONLY)
# --------------------------------------------------

@app.route("/issue_degree", methods=["POST"])
def issue_degree():

    # Only public node allowed
    if NODE_ID != "public":
        return jsonify({"error": "Only public node issues degrees"}), 403

    data = request.json

    # Basic validation
    if not data or "name" not in data or "degree" not in data:
        return jsonify({"error": "Invalid request"}), 400

    # -----------------------------
    # Consensus Voting
    # -----------------------------
    votes = broadcast("/vote", data)

    approvals = sum(
        1 for v in votes if isinstance(v, dict) and v.get("vote") is True
    )

    if approvals / 5 < 0.67:
        return jsonify({"status": "Rejected by consensus"}), 400

    # -----------------------------
    # Credential Hash
    # -----------------------------
    record = f"{data['name']}-{data['degree']}"
    hash_val = hash_data(record)

    # Prevent duplicate credential
    if any(isinstance(getattr(block, "data", None), dict) and block.data.get("hash") == hash_val for block in blockchain.chain):
        return jsonify({"status": "Credential already issued"})

    block_data = {
        "name": data["name"],
        "degree": data["degree"],
        "hash": hash_val
    }

    # Add block locally
    blockchain.add_block(block_data)

    # Broadcast block to validators
    broadcast("/add_block", block_data)

    # Generate certificate + QR
    qr = generate_qr(hash_val, data["name"])
    pdf = generate_certificate(
        data["name"],
        data["degree"],
        qr,
        data["name"]
    )

    return jsonify({
        "hash": hash_val,
        "certificate": pdf
    })


# --------------------------------------------------
# VERIFY CERTIFICATE
# --------------------------------------------------

@app.route("/verify/<hash_val>", methods=["GET"])
def verify(hash_val):

    for block in blockchain.chain:
        data = getattr(block, "data", None)

        if isinstance(data, dict) and data.get("hash") == hash_val:
            return jsonify(data)

    return jsonify({"status": "Not Found"}), 404


# --------------------------------------------------
# VALIDATOR VOTE ENDPOINT
# --------------------------------------------------

@app.route("/vote", methods=["POST"])
def vote():

    data = request.json
    decision = vote_on_transaction(data)

    return jsonify({
        "node": NODE_ID,
        "vote": decision
    })


# --------------------------------------------------
# RECEIVE BLOCK FROM NETWORK
# --------------------------------------------------

@app.route("/add_block", methods=["POST"])
def add_block():

    data = request.json

    if not data:
        return jsonify({"error": "Invalid block"}), 400

    blockchain.add_block(data)

    return jsonify({
        "status": "block added",
        "node": NODE_ID
    })


# --------------------------------------------------
# RAW CHAIN (FOR SYNC)
# --------------------------------------------------

@app.route("/chain", methods=["GET"])
def get_chain():

    return jsonify({
        "length": len(blockchain.chain),
        "chain": [b.__dict__ for b in blockchain.chain]
    })


# --------------------------------------------------
# BLOCKCHAIN EXPLORER
# --------------------------------------------------

@app.route("/blocks", methods=["GET"])
def get_blocks():

    chain_data = []

    for block in blockchain.chain:
        chain_data.append({
            "index": block.index,
            "timestamp": block.timestamp,
            "data": block.data,
            "previous_hash": block.previous_hash,
            "hash": block.hash
        })

    return jsonify({
        "length": len(chain_data),
        "chain": chain_data
    })
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/explorer")
def explorer():

    chain_data = []

    for block in blockchain.chain:
        chain_data.append({
            "index": block.index,
            "timestamp": block.timestamp,
            "data": block.data,
            "previous_hash": block.previous_hash,
            "hash": block.hash
        })

    return render_template("blocks.html", chain=chain_data)
@app.route("/verify_ui", methods=["GET", "POST"])
def verify_ui():

    result = None

    if request.method == "POST":
        hash_val = request.form.get("hash")

        for block in blockchain.chain:
            data = getattr(block, "data", None)

            if isinstance(data, dict) and data.get("hash") == hash_val:
                result = data

    return render_template("verify.html", result=result)
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        if username and AUTHORIZED_USERS.get(username) == password:
            session["user"] = username
            return redirect("/issuer")

        return "Invalid credentials"

    return render_template("login.html")
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")
@app.route("/issuer")
def issuer_dashboard():

    if "user" not in session:
        return redirect("/login")

    return render_template("issuer.html", user=session["user"])
@app.route("/issue_ui", methods=["POST"])
def issue_from_ui():

    if "user" not in session:
        return redirect("/login")

    data = {
        "name": request.form.get("name"),
        "degree": request.form.get("degree")
    }

    votes = broadcast("/vote", data)

    approvals = sum(
        1 for v in votes if isinstance(v, dict) and v.get("vote")
    )

    if approvals / 5 < 0.67:
        return "Consensus Failed"

    record = f"{data['name']}-{data['degree']}"
    hash_val = hash_data(record)

    if any(isinstance(getattr(block, "data", None), dict) and block.data.get("hash") == hash_val for block in blockchain.chain):
        return "Credential already issued"

    blockchain.add_block({
        "name": data["name"],
        "degree": data["degree"],
        "hash": hash_val
    })

    broadcast("/add_block", data)

    qr = generate_qr(hash_val, data["name"])
    pdf = generate_certificate(data["name"], data["degree"], qr, data["name"])

    return f"""
    Certificate Issued! <br>
    Hash: {hash_val}<br>
    PDF: {pdf}<br>
    <a href='/issuer'>Back</a>
    """
# @app.route("/scan")
# def scan():
#     return render_template("scan.html")
# --------------------------------------------------
# RUN SERVER
# --------------------------------------------------

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)