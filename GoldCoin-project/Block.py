import hashlib
import json

class Block:
    def __init__(self, index, timestamp, data, previous_hash=""):
        self.index=index
        self.timestamp=timestamp
        self.data=data
        self.previous_hash=previous_hash
        self.nonce=0
        self.hash=self.calculate_hash()

    def calculate_hash(self):
        v=str(self.index)+self.previous_hash+str(self.timestamp)+json.dumps(self.data)+str(self.nonce)
        return hashlib.sha256(v.encode()).hexdigest()

    def mine_block(self,difficulty):
        target="0"*difficulty
        while self.hash[:difficulty]!=target:
            self.nonce+=1
            self.hash=self.calculate_hash()