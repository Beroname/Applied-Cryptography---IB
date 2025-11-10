# Diffie-Hellman Key Exchange Simulation

# public values (shared between both)
p = 23   # prime number
g = 5    # generator

# private keys (kept secret)
a = 6    # Alice's private key
b = 15   # Bob's private key

# public keys (shared with each other)
A = g ** a % p   # Alice's public key
B = g ** b % p   # Bob's public key

# each side calculates the shared secret
alice_secret = B ** a % p
bob_secret = A ** b % p

# print results
print("Public prime (p):", p)
print("Generator (g):", g)
print("Alice public key:", A)
print("Bob public key:", B)
print("Alice shared key:", alice_secret)
print("Bob shared key:", bob_secret)

# verify both keys match
if alice_secret == bob_secret:
    print("Shared keys MATCH - Key exchange successful!")
else:
    print("Shared keys DO NOT match")
