import time,json,os
from Block import Block
from Transaction import Transaction

class GoldChain:
    def __init__(self):
        self.difficulty=2
        self.PoolOfGold=[]
        self.chain=[self.create_genesis_block()]
        self.data_path="data/goldchain.json"
        self.load()

    def create_genesis_block(self):
        return Block(0,int(time.time()),[],"GoldGenesis")

    def get_latest_block(self):
        return self.chain[-1]

    def add_transaction(self,tx):
        self.PoolOfGold.append(tx)
        self.save()

    def mine(self):
        prev=self.get_latest_block()
        block=Block(len(self.chain),int(time.time()),self.PoolOfGold,prev.hash)
        block.mine_block(self.difficulty)
        reward=Transaction("network","miner","Gold")
        block.data.append(reward.to_dict())
        self.chain.append(block)
        self.PoolOfGold=[]
        self.save()
        return block

    def is_valid(self):
        for i in range(1,len(self.chain)):
            c=self.chain[i]
            p=self.chain[i-1]
            if c.hash!=c.calculate_hash(): return False
            if c.previous_hash!=p.hash: return False
        return True

    def save(self):
        if not os.path.exists("data"): os.mkdir("data")
        data={"chain":[vars(b) for b in self.chain],"PoolOfGold":self.PoolOfGold}
        with open(self.data_path,"w") as f: json.dump(data,f,indent=2)

    def load(self):
        if not os.path.exists(self.data_path):
            self.save(); return
        with open(self.data_path) as f:
            data=json.load(f)
        self.chain=[]
        for b in data["chain"]:
            block=Block(b["index"],b["timestamp"],b["data"],b["previous_hash"])
            block.nonce=b["nonce"]
            block.hash=b["hash"]
            self.chain.append(block)
        self.PoolOfGold=data.get("PoolOfGold",[])