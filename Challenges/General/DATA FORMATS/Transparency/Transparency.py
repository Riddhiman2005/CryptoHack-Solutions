
# Run this in command prompt
openssl pkey -pubin -in transparency.pem -outform DER | openssl dgst -sha256 -hex
####################################################

import hashlib
from Crypto.PublicKey import RSA 

key = RSA.import_key(open("transparency.pem").read())
der = key.export_key(format="DER") 
print(hashlib.sha256(der).hexdigest())
# 29ab37df0a4e4d252f0cf12ad854bede59038fdd9cd652cbc5c222edd26d77d2
#############################################################################################

import requests

h = "29ab37df0a4e4d252f0cf12ad854bede59038fdd9cd652cbc5c222edd26d77d2"
r = requests.get("https://crt.sh/", params={"spkisha256": h, "output": "json"}, timeout=60)
for cert in r.json():
    print(cert["name_value"]) 