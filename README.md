# Ma situation

Page web privée : le bilan de ma situation administrative, professionnelle et personnelle, avec tous mes papiers à télécharger.

- Le contenu est **chiffré** (AES-256-GCM, clé dérivée du mot de passe par PBKDF2, 600 000 itérations).
  Ce dépôt ne contient que le texte chiffré : sans le mot de passe, la page est illisible.
- Les documents restent dans mon Google Drive : les boutons « Ouvrir » et « Télécharger » ne marchent
  qu'une fois connecté à mon compte Google.

Fichiers :
- `index.html` : la page publiée (porte d'entrée + contenu chiffré)
- `porte.html` : le modèle de la porte d'entrée
- `chiffrer.py` : le script qui chiffre la page avant publication
