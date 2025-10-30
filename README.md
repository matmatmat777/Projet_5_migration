# 🧬 MED Mongo Migration

## 📘 Description

Ce projet migre des **données médicales CSV** vers **MongoDB**, en les nettoyant, normalisant et regroupant par patient.  
Le pipeline fonctionne entièrement dans Docker Compose.

**Fonctionnalités :**
- Lecture et nettoyage des CSV (`data/input/`)
- Normalisation des noms de patients
- Regroupement des admissions par patient
- Insertion dans MongoDB (schéma validé)
- Création automatique des index
- Rapport JSON de validation

---

## ⚙️ Architecture

```
Projet_5_migration/
│
├── data/
│   ├── input/                                    # Contient les fichiers CSV source
│   └── reports/                                  # Contient les rapports de validation
│
├── src/
│   └── ingest/
│       ├── app.py                                # Script principal de migration (ETL)
│       └── Dockerfile                            # Dockerfile du service ingest
│
├── mongo-init/
│   └── init.js                                   # Script d’initialisation de la base et des utilisateurs MongoDB
│
├── tests/
│   ├── test_normalisation_nom.py                 # Tests de la normalisation des noms
│   └── test_regroupement_admissions.py           # Tests du regroupement patient/admissions
│
├── docs/
│   └── architecture/
│       └── med_mongo_architecture.png            # Schéma architectural du projet
│
├── .env                                          # Variables d'environnement (MongoDB & configuration)
├── docker-compose.yml                            # Configuration des services Docker
├── requirements.txt                              # Dépendances Python nécessaires à l'ETL
└── README.md                                     # Documentation du projet
```

![MED Mongo Migration Architecture](docs/architecture/med_mongo_architecture.png)
---

---

## 🐳 Exécution du pipeline

### 1️⃣ Démarrage des conteneurs

```bash
docker compose up -d
```

### 2️⃣ Lancer la migration

```bash
docker compose exec ingest python /app/app.py migrate
```

### 3️⃣ Vérifier les résultats

- Données insérées dans `meddb.patients`
- Rapport généré dans :
  ```
  data/reports/migration/
  ```

---

## 🔐 Authentification & sécurité

MongoDB fonctionne en **mode authentifié**.

- Compte **root** : créé via `.env`  
  ```bash
  MONGO_INITDB_ROOT_USERNAME=root
  MONGO_INITDB_ROOT_PASSWORD=example
  MONGO_INITDB_DATABASE=meddb
  ```

- Compte **applicatif `ingest_user`** : créé automatiquement par `init.js`, avec rôle `readWrite` sur `meddb`
- Compte **`analyst_read`** : lecture seule pour la visualisation

MongoDB hache tous les mots de passe via **SCRAM-SHA-256**.  
Le `.env` contenant les secrets n’est **pas versionné** et reste local.

---

## 🧪 Tests

Les tests unitaires valident :
- la **normalisation des noms** (ex. `"mcdonald"` → `"McDonald"`, `"o'neil"` → `"O'Neil"`)
- le **regroupement d’admissions** pour un même patient

Exécution :

```bash
pytest -v
```

---

## 🧠 Vue d’ensemble du pipeline

1. 📥 Chargement du CSV  
2. 🧹 Nettoyage et normalisation (`normalize_name`)
3. 🔁 Regroupement des admissions (`group_patients`)
4. 🗄️ Insertion dans MongoDB (`patients`)
5. 📊 Génération du rapport de validation

Ce pipeline est **automatisé**, **reproductible** et **portable** : il peut être relancé sur n’importe quel environnement Docker.

---

## 🧭 Visualisation

MongoDB Compass ou Mongo Express (`http://localhost:8081`) permettent d’explorer :
- les patients regroupés
- les admissions (sous-documents)
- les index et statistiques

---

## 🧱 Commandes utiles

```bash
# Supprimer tous les patients
docker compose exec mongo mongosh -u root -p example --authenticationDatabase admin   --eval "db = db.getSiblingDB('meddb'); db.patients.deleteMany({});"

# Vérifier le nombre de documents
docker compose exec mongo mongosh -u root -p example --authenticationDatabase admin   --eval "db = db.getSiblingDB('meddb'); print(db.patients.countDocuments());"
```

---

## 📋 Licence

Projet pédagogique — Formation **OpenClassrooms – DA Python**
