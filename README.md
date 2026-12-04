\# Application To-Do avec Docker Compose



Application web de liste de tâches (Flask + PostgreSQL) conteneurisée avec Docker Compose. Les données sont conservées grâce à un volume Docker.



\## Fonctionnalités



\- Ajouter une tâche

\- Marquer une tâche comme terminée (et annuler)

\- Supprimer une tâche

\- Route de contrôle de santé : `/health`



\## Prérequis



\- Windows avec Docker Desktop installé et démarré

\- Virtualisation activée (WSL 2)

\- Aucun besoin d'installer Python ni PostgreSQL



\## Structure du projet



\- `app/app.py` : code de l'application Flask

\- `app/requirements.txt` : dépendances Python

\- `app/Dockerfile` : recette de l'image de l'application

\- `docker-compose.yml` : description des services (app et db) et du volume

\- `.env` : variables d'environnement (nom de la base, utilisateur, mot de passe)



\## Configuration (variables d'environnement)



Le fichier `.env` à la racine contient :



```

DB\_NAME=todo

DB\_USER=admin

DB\_PASSWORD=Isima2026

```



Le code ne contient aucun mot de passe : il lit ces valeurs via les variables d'environnement (`DB\_HOST`, `DB\_NAME`, `DB\_USER`, `DB\_PASSWORD`).



\## Installation



1\. Installer Docker Desktop et vérifier qu'il fonctionne :



```

docker --version

```



2\. Placer le projet dans un dossier, par exemple `D:\\projet-docker`.

3\. Créer le fichier `.env` comme décrit ci-dessus.



\## Lancement



Depuis le dossier du projet :



```

docker compose up -d --build

```



Vérifier l'état des conteneurs :



```

docker compose ps

```



\## Accès à l'application



\- Application : http://localhost:5000

\- Contrôle de santé : http://localhost:5000/health



\## Arrêt



\- Arrêter en gardant les données : `docker compose down`

\- Arrêter et supprimer aussi les données : `docker compose down -v`



\## Test de persistance des données



Objectif : prouver que les données survivent à la suppression des conteneurs.



1\. Lancer l'application et ajouter 3 tâches, dont une terminée.

&#x20;  Capture : `05-avant-redemarrage.png`

2\. Supprimer les conteneurs en gardant le volume :



```

docker compose down

```



3\. Vérifier que le volume existe toujours :



```

docker volume ls

```



&#x20;  Résultat attendu : `projet-docker\_db\_data`

&#x20;  Capture : `07-volume-existe.png`

4\. Relancer :



```

docker compose up -d

```



5\. Ouvrir http://localhost:5000 : les 3 tâches sont toujours présentes.

&#x20;  Capture : `08-apres-redemarrage.png`



\### Contre-preuve



1\. Supprimer les conteneurs et le volume :



```

docker compose down -v

```



2\. Relancer avec `docker compose up -d` : la liste est vide.

&#x20;  Capture : `10-liste-vide.png`



Conclusion : les données sont conservées par le volume `db\_data`, et non par les conteneurs.



\## Explication du rôle des fichiers



| Fichier | Rôle |

|---|---|

| `Dockerfile` | Construit l'image de l'application (Python, dépendances, code) |

| `docker-compose.yml` | Lance et relie les services `app` et `db`, et déclare le volume |

| `.env` | Stocke la configuration hors du code |

| Volume `db\_data` | Conserve les données PostgreSQL en dehors des conteneurs |

