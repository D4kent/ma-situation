# Chiffre la page « Ma situation » : seul le texte chiffré part sur GitHub.
import os, base64, json, sys
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
src, mdp = sys.argv[1], open(sys.argv[2]).read().strip()
html = open(src, 'rb').read()
# Le sel reste le même d'une mise à jour à l'autre : « Rester connecté » continue de marcher.
# Le vecteur d'initialisation (iv), lui, est nouveau à chaque chiffrement (obligatoire avec AES-GCM).
import re
sel, ITER = os.urandom(16), 600_000
try:
    ancien = json.loads(re.search(r'const P = (\{.*?\});', open('index.html').read()).group(1))
    if ancien.get('n') == ITER: sel = base64.b64decode(ancien['s'])
except Exception: pass
iv = os.urandom(12)
cle = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=sel, iterations=ITER).derive(mdp.encode())
ct = AESGCM(cle).encrypt(iv, html, None)
b = lambda x: base64.b64encode(x).decode()
paquet = json.dumps({'s': b(sel), 'i': b(iv), 'n': ITER, 'c': b(ct)})
page = open('porte.html').read().replace('/*PAQUET*/null', paquet)
open('index.html', 'w').write(page)
print('index.html', len(page))
