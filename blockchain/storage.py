import json
import os

CHAIN_FILE = "data/chain.json"


def save_chain(chain):
    data = [block.__dict__ for block in chain]

    with open(CHAIN_FILE, "w") as f:
        json.dump(data, f)


def load_chain(Block):
    if not os.path.exists(CHAIN_FILE):
        return None

    with open(CHAIN_FILE, "r") as f:
        data = json.load(f)

    chain = []
    for b in data:
        block = Block(b["index"], b["data"], b["previous_hash"])
        block.timestamp = b["timestamp"]
        block.hash = b["hash"]
        chain.append(block)

    return chain