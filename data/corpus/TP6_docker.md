# TP6 — Docker
## Image et conteneur
Une image est un ensemble de couches en lecture seule. Un conteneur est une instance de cette image avec une couche inscriptible.
## Construction
Le Dockerfile copie requirements-docker.txt avant le code pour réutiliser le cache des dépendances. Le serveur écoute sur 0.0.0.0 dans le conteneur.
## Compose
Dans Compose, l'interface appelle http://api:8000. Le service ui attend que le contrôle de santé de api réussisse. Le profil tracking démarre MLflow avec un volume persistant.
