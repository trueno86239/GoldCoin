import requests

URL="http://localhost:3000"

print("GoldCoin demo start")

print("send tx Alice -> Bob 50")
requests.post(URL+"/transaction",json={"from":"Alice","to":"Bob","amount":50})

print("send tx Bob -> Eve 10")
requests.post(URL+"/transaction",json={"from":"Bob","to":"Eve","amount":10})

print("mine block")
r=requests.get(URL+"/mine")
print(r.json())

print("download chain")
r=requests.get(URL+"/blocks")
print("blocks:",len(r.json()))

print("validate chain")
r=requests.get(URL+"/validate")
print("valid:",r.json())