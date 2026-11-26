openssl x509 -inform DER -in 2048b-rsa-example-cert.der -noout -modulus


########################################################################

from Crypto.PublicKey import RSA
from Crypto.Util.asn1 import DerSequence

der = open("2048b-rsa-example-cert.der", "rb").read()
cert = DerSequence().decode(der)
tbs = DerSequence().decode(cert[0])
spki = tbs[6]                  
print(RSA.import_key(spki).n)