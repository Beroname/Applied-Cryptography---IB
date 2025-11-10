import hashlib
import hmac

open('data.txt', 'w').write('Never trust, always verify.')

msg = open('data.txt', 'rb').read()

sha256_hash = hashlib.sha256(msg).hexdigest()
print('SHA-256:', sha256_hash)

key = b'secretkey123'
hmac_sha256 = hmac.new(key, msg, hashlib.sha256).hexdigest()
print('HMAC:', hmac_sha256)

open('data.txt', 'w').write('Never trust, always verifX.')

msg_changed = open('data.txt', 'rb').read()
hmac_changed = hmac.new(key, msg_changed, hashlib.sha256).hexdigest()
print('HMAC (changed):', hmac_changed)

print('HMACs match?', hmac_sha256 == hmac_changed)
