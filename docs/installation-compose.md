\# Installation et lancement avec Docker Compose



\## 1. Prérequis

\- Docker Desktop (ou Docker Engine + plugin Compose)

\- Port 5000 libre sur la machine



\## 2. Configuration

```bash

copy .env.example .env      # Windows

\# cp .env.example .env      # Linux / macOS

```

Ouvrir `.env` et remplacer `change\_me` par un vrai mot de passe.

Le fichier `.env` est ignoré par Git (`.gitignore`) : il ne doit jamais être versionné.



\## 3. Lancement (T1)

```bash

docker compose up -d --build

docker compose ps

```

Attendu : 2 conteneurs `Up`, la base en `healthy`.



\## 4. Accès

Ouvrir http://localhost:5000 dans le navigateur.

La base de données n'est pas exposée sur l'hôte (réseau interne uniquement).



\## 5. Test de persistance (T2, T3, L5)

```bash

bash scripts/test-persistance.sh

```

Le script ajoute une tâche, fait `docker compose down` puis `up`, vérifie que

la tâche existe encore, puis supprime le volume (`down -v`) pour prouver que

le volume `db\_data` est la source de persistance.



\## 6. Arrêt

```bash

docker compose down        # garde les données

docker compose down -v     # supprime aussi le volume

```

