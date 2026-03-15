from flask import Flask,request,jsonify
from GoldChain import GoldChain
from Transaction import Transaction

app=Flask(__name__)
chain=GoldChain()

@app.route("/blocks")
def blocks():
    return jsonify([vars(b) for b in chain.chain])

@app.route("/transaction",methods=["POST"])
def transaction():
    data=request.json
    if not data.get("from") or not data.get("to") or data.get("amount") is None:
        return jsonify({"error":"missing fields"}),400
    tx=Transaction(data["from"],data["to"],data["amount"])
    chain.add_transaction(tx.to_dict())
    return jsonify({"message":"transaction added"})

@app.route("/mine")
def mine():
    block=chain.mine()
    return jsonify({"message":"block mined","block":vars(block)})

@app.route("/validate")
def validate():
    return jsonify(chain.is_valid())

if __name__=="__main__":
    print("GoldNode running on port 3000")
    app.run(port=3000)