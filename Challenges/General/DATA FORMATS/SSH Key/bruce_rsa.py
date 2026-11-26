import base64, struct

parts = open("bruce_rsa.pub").read().split()
blob = base64.b64decode(parts[1])

fields, i = [], 0
while i < len(blob):
    length = struct.unpack(">I", blob[i:i+4])[0]
    fields.append(blob[i+4:i+4+length])
    i += 4 + length

e = int.from_bytes(fields[1], "big")
n = int.from_bytes(fields[2], "big")
print(n)