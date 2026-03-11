from .block import Block
from .storage import save_chain, load_chain


class Blockchain:

    def __init__(self):

        # 🔹 Try loading existing blockchain
        loaded_chain = load_chain(Block)

        if loaded_chain:
            print("✅ Existing blockchain loaded from disk")
            self.chain = loaded_chain
        else:
            print("🆕 Creating new blockchain")
            self.chain = [self.create_genesis_block()]
            save_chain(self.chain)

    # -----------------------------------

    def create_genesis_block(self):
        return Block(0, {"data": "Genesis Block"}, "0")

    # -----------------------------------

    def get_latest_block(self):
        return self.chain[-1]

    # -----------------------------------

    def add_block(self, data):

        previous_hash = self.get_latest_block().hash

        new_block = Block(
            index=len(self.chain),
            data=data,
            previous_hash=previous_hash
        )

        self.chain.append(new_block)

        # 🔹 Persist blockchain after every write
        save_chain(self.chain)

        print(f"📦 Block {new_block.index} added")

        return new_block

    # -----------------------------------

    def is_valid(self):

        for i in range(1, len(self.chain)):

            current = self.chain[i]
            previous = self.chain[i - 1]

            # verify hash integrity
            if current.hash != current.calculate_hash():
                print("❌ Invalid hash detected")
                return False

            # verify chain linkage
            if current.previous_hash != previous.hash:
                print("❌ Chain broken")
                return False
def credential_exists(self, hash_value):

    for block in self.chain:
        if isinstance(block.data, dict):
            if block.data.get("hash") == hash_value:
                return True

    return False