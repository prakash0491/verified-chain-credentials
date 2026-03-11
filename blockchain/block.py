import time
import hashlib
import json
from typing import Dict, Any


class Block:

    def __init__(self, index: int, data: Dict[str, Any], previous_hash: str):
        self.index = index
        self.timestamp = time.time()   # ✅ MISSING LINE (VERY IMPORTANT)
        self.data: Dict[str, Any] = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()  # ✅ store block hash

    def calculate_hash(self) -> str:

        block_string = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "data": self.data,
            "previous_hash": self.previous_hash
        }, sort_keys=True)

        return hashlib.sha256(block_string.encode()).hexdigest()