# Notice d'architecture : projet `git-odoo-docker` & module `kerbi_product_extra`

**Rappel : ce fichier `README.md` sert de notice pour comprendre comment les dossiers, Docker, Git et Odoo 19 communiquent entre eux. Mon suivi étape par étape se trouve dans `JOURNAL.md`.**

---

### 1. Vue d'ensemble des dossiers sur ma machine (WSL Ubuntu)

Tout mon environnement est rangé dans `~/projet/git-odoo-docker/` :

```text
~/projet/git-odoo-docker/
├── docker-compose.yml              <-- Chef d'orchestre Docker (lance PostgreSQL + Odoo 19)
├── config/
│   └── odoo.conf                   <-- Fichier de configuration d'Odoo (dont addons_path)
└── addons/                         <-- Dossier local monté dans le conteneur Odoo
    └── kerbi_product_extra/        <-- MON DÉPÔT GIT + MON FUTUR MODULE ODOO 19
        ├── .git/                   <-- Historique Git local (relié à GitHub en SSH)
        ├── README.md               <-- Cette notice d'architecture
        └── JOURNAL.md              <-- Mon journal de bord (étapes, erreurs, commandes)
```[cite: 2, 18, 21]

---

### 2. Comment Docker relie mes fichiers à Odoo 19

Le fichier `docker-compose.yml` fait tourner deux conteneurs qui discutent ensemble :
- **`pg15_shared` (`db`) :** la base de données PostgreSQL 15 (stocke les données dans le volume `pg15_data`)[cite: 18].
- **`odoo19` (`odoo19`) :** le serveur Odoo 19 Enterprise (image `kerbi/odoo19e-202604`)[cite: 18].

**Les passerelles (Volumes & Ports) :**
- **Dossier des modules :** `./addons` (sur mon Ubuntu) $\longleftrightarrow$ `/mnt/extra-addons` (dans le conteneur `odoo19`)[cite: 18].
  - *Conséquence :* tout ce que je modifie dans `~/projet/git-odoo-docker/addons/kerbi_product_extra/` est immédiatement visible dans `/mnt/extra-addons/kerbi_product_extra/` à l'intérieur d'Odoo[cite: 18].
- **Configuration Odoo :** `./config/odoo.conf` $\longleftrightarrow$ `/etc/odoo/odoo.conf`[cite: 18].
- **Accès navigateur :** `http://127.0.0.1:8089` (port local `8089` relié au port `8069` d'Odoo, et `8070` relié au `8072`)[cite: 18].

---

### 3. Comment Git et GitHub sont branchés

- **Emplacement du dépôt Git :** uniquement dans `~/projet/git-odoo-docker/addons/kerbi_product_extra/` (pas dans le dossier parent `git-odoo-docker`)[cite: 18, 21].
- **Dépôt distant (`origin`) :** `git@github.com:emericbeaudonnat-svg/exercice-odoo-emeric.git` (connexion sécurisée via clé SSH Ed25519)[cite: 17].
- **Règle d'or :** le dossier `kerbi_product_extra` est directement la racine du module Odoo (`__manifest__.py` et `__init__.py` seront placés directement dedans à l'étape 2.2)[cite: 5, 7].

---

### 4. Commandes réflexes de l'environnement

- **Démarrer / recharger Docker :** `cd ~/projet/git-odoo-docker && docker compose up -d`[cite: 18]
- **Vérifier les conteneurs actifs :** `docker ps`
- **Lire les journaux (logs) d'Odoo :** `docker logs -f odoo19` (Ctrl+C pour quitter)
- **Vérifier ce que voit le conteneur dans mon dossier :** `docker exec odoo19 ls -la /mnt/extra-addons/kerbi_product_extra`[cite: 18]
- **Aller dans mon dépôt Git :** `cd ~/projet/git-odoo-docker/addons/kerbi_product_extra`[cite: 18]
- **Sauvegarder une modif (index $\rightarrow$ commit $\rightarrow$ GitHub) :** `git add <fichier>` puis `git commit -m "message"` puis `git push`

Présentation: Je suis en stage chez Ker-bi, j'apprend le fonctionnement de docker, Git, et odooModification branche B
