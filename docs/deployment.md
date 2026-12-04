# Déploiement Cloud — Render

## 1. Objectif

Rendre Task Manager API accessible en ligne dans un environnement Cloud sécurisé et supervisé.

## 2. Choix de la plateforme

Azure était initialement envisagé. Cependant, des difficultés d'authentification liées à Microsoft Entra ID ont empêché l'accès au portail.

Render a été retenu pour les raisons suivantes :

- Simplicité de déploiement.
- Intégration avec GitHub.
- Compatibilité avec Python et FastAPI.
- Offre gratuite adaptée à la démonstration du MVP.
- Disponibilité des logs et des outils de supervision.
- Accès sécurisé via HTTPS.

## 3. Configuration du déploiement

| Paramètre | Configuration |
|---|---|
| Plateforme | Render |
| Type de service | Web Service |
| Runtime | Python 3 |
| Branche Git | main |
| Région | Frankfurt (EU Central) |
| Offre | Free |
| Mémoire | 512 MB |
| Base de données | SQLite |
| Serveur | Uvicorn |

### Build Command

`pip install -r requirements.txt`

### Start Command

`alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port $PORT`

Les migrations Alembic sont exécutées avant le démarrage de l'application afin de garantir la présence du schéma de base de données.

## 4. Architecture Cloud

```mermaid
flowchart TD
    U[Utilisateur / Swagger] -->|HTTPS| R[Render Web Service]
    G[GitHub - main] -->|Déploiement| R
    R --> A[FastAPI / Uvicorn]
    A --> S[Services métier]
    S --> P[Repositories / SQLAlchemy]
    P --> D[(SQLite)]
    A --> L[Logs et monitoring Render]
```

## 5. Sécurité

- Communications sécurisées via HTTPS.
- Authentification par JWT.
- Hachage des mots de passe avec Argon2.
- Isolation des données par utilisateur.
- Configuration de SECRET_KEY dans les variables d'environnement Render.
- Absence de secrets dans le repository GitHub.
- Validation des données avec Pydantic.

## 6. Monitoring et observabilité

Render fournit une interface de consultation des logs et des métriques.

L'application dispose également d'un middleware de journalisation permettant de suivre :

- Les méthodes HTTP.
- Les chemins des requêtes.
- Les codes de réponse HTTP.
- Les temps de réponse en millisecondes.
- Les erreurs internes.

L'endpoint /health permet de vérifier que l'application répond correctement. Il ne vérifie pas directement la disponibilité de la base de données.

## 7. Disponibilité et résilience

L'application est hébergée sur une instance unique.

Des scripts locaux de sauvegarde et de test de restauration SQLite ont été développés :

- app/scripts/backup.py
- app/scripts/restore_test.py

Les sauvegardes sont exclues du repository GitHub.

La mise en place de sauvegardes automatisées et externalisées reste une évolution future.

## 8. Limites de l'offre gratuite

- Mise en veille automatique après une période d'inactivité.
- Temps de redémarrage pouvant dépasser 50 secondes.
- Ressources CPU et mémoire limitées.
- Absence de stockage persistant pour SQLite.
- Risque de perte des données lors des redémarrages et redéploiements.
- Absence de garantie de haute disponibilité.

La base de données locale et la base de données hébergée sont indépendantes. Les utilisateurs créés localement ne sont pas automatiquement transférés vers Render.

## 9. Évolutions possibles

Pour un environnement de production, les améliorations suivantes sont envisageables :

- Utilisation d'un stockage persistant ou d'une base PostgreSQL managée.
- Sauvegardes automatiques et externalisées.
- Configuration d'alertes de disponibilité.
- Réplication et redondance des services.
- Mise à l'échelle selon le nombre d'utilisateurs.

## 10. Numérique responsable

- Utilisation d'une infrastructure adaptée aux besoins du MVP.
- Mise en veille automatique en période d'inactivité.
- Architecture monolithique modulaire.
- Pagination et filtrage des résultats.
- Optimisation des requêtes par les index.
- Absence de services supplémentaires inutiles.

## 11. Résultats du déploiement

| Vérification | Résultat |
|---|---|
| Déploiement Render | Réussi |
| Migration Alembic | Réussie |
| Démarrage FastAPI | Réussi |
| Health Check | Réussi |
| Accessibilité Swagger | Confirmée |
| Journalisation HTTP | Confirmée |
| Authentification en ligne | À valider |
| CRUD en ligne | À valider |

## 12. Liens utiles

- API : https://taskmanager-hibm.onrender.com/
- Swagger : https://taskmanager-hibm.onrender.com/docs
- Health Check : https://taskmanager-hibm.onrender.com/health
- OpenAPI : https://taskmanager-hibm.onrender.com/openapi.json

## Conclusion

Task Manager API a été déployée avec succès sur Render. Cette infrastructure répond aux besoins de démonstration du MVP, tout en présentant des limites de persistance et de disponibilité qui devront être traitées avant une utilisation en production.