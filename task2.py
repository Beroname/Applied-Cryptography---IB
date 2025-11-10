from ecdsa import SigningKey, VerifyingKey, NIST256p
import hashlib

# 2A: Generate ECC keys (prime256v1 = NIST256p)
sk = SigningKey.generate(curve=NIST256p)
vk = sk.verifying_key

open('ecc_private.pem', 'wb').write(sk.to_pem())
open('ecc_public.pem', 'wb').write(vk.to_pem())

# 2B: Create message file
open('ecc.txt', 'w').write('Elliptic Curves are efficient.')

# Sign the message
msg = open('ecc.txt', 'rb').read()
signature = sk.sign(msg, hashfunc=hashlib.sha256)

open('ecc.sig', 'wb').write(signature)

# Verify the signature
verified = vk.verify(signature, msg, hashfunc=hashlib.sha256)

print('Verification passed:', verified)
