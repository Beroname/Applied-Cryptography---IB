import subprocess

open('secret.txt', 'w').write('This file contains top secret information.\n')

passphrase = 'Password123321'

subprocess.run([
    'openssl', 'enc', '-aes-128-cbc', '-salt', '-pbkdf2',
    '-in', 'secret.txt', '-out', 'secret.enc',
    '-pass', f'pass:{passphrase}'
], check=True)

subprocess.run([
    'openssl', 'enc', '-d', '-aes-128-cbc',
    '-in', 'secret.enc', '-out', 'decrypted.txt',
    '-pass', f'pass:{passphrase}', '-pbkdf2'
], check=True)

print('Original:', open('secret.txt').read().strip())
print('Decrypted:', open('decrypted.txt').read().strip())
print('Match:', open('secret.txt').read() == open('decrypted.txt').read())