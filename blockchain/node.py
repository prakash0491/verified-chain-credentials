import os
import requests

NODE_ID = os.environ.get("NODE_ID", "node")

PEERS = [
    "http://node1:5000",
    "http://node2:5000",
    "http://node3:5000",
    "http://node4:5000",
    "http://node5:5000"
]

def broadcast(endpoint, data):
    responses = []

    for peer in PEERS:
        try:
            r = requests.post(f"{peer}{endpoint}", json=data, timeout=2)
            responses.append(r.json())
        except:
            pass

    return responses