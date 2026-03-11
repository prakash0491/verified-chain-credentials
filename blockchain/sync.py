import requests
from blockchain.node import PEERS


def sync_chain(blockchain):

    print("🔄 Syncing blockchain with peers...")

    longest_chain = blockchain.chain
    max_length = len(blockchain.chain)

    for peer in PEERS:
        try:
            response = requests.get(f"{peer}/chain", timeout=3)

            if response.status_code == 200:
                data = response.json()

                length = data["length"]
                chain = data["chain"]

                if length > max_length:
                    max_length = length
                    longest_chain = chain

        except Exception as e:
            print(f"⚠ Could not reach {peer}")

    # Replace local chain if longer one found
    if longest_chain != blockchain.chain:

        print("✅ Found longer chain — updating")

        blockchain.chain = rebuild_chain(longest_chain)

    else:
        print("✔ Already up-to-date")


def rebuild_chain(chain_data):

    from blockchain.block import Block

    new_chain = []

    for b in chain_data:
        block = Block(
            b["index"],
            b["data"],
            b["previous_hash"]
        )

        block.timestamp = b["timestamp"]
        block.hash = b["hash"]

        new_chain.append(block)

    return new_chain