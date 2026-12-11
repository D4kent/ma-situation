# Chiffre la page « Ma situation » : seul le texte chiffré part sur GitHub.
import os, base64, json, sys
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
src, mdp = sys.argv[1], open(sys.argv[2]).read().strip()
html = open(src, 'rb').read()
sel, iv, ITER = os.urandom(16), os.urandom(12), 600_000
cle = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=sel, iterations=ITER).derive(mdp.encode())
ct = AESGCM(cle).encrypt(iv, html, None)
b = lambda x: base64.b64encode(x).decode()
paquet = json.dumps({'s': b(sel), 'i': b(iv), 'n': ITER, 'c': b(ct)})
page = open('porte.html').read().replace('/*PAQUET*/null', paquet)
open('index.html', 'w').write(page)
print('index.html', len(page))
