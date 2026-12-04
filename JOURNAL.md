**à chaque modif dans mon journal il faut d'abord indexer (staging area) <git add JOURNAL.md> puis valider dans l'historique Git <git commit -m "message court"> et si je veux que la modif soit effective sur GitHub <git push>

_1.1 > -Vérifier mon identité Git <git config --list> (ou <git config user.name> et <git config user.email>)
-La configuration globale (valable pour tous mes projets) est stockée dans `~/.gitconfig`
-La configuration locale (spécifique à un seul dépôt) est stockée dans `.git/config`

_1.2 > -Ajout de mon prénom sur mon dépôt (`exercice-odoo-emeric`). Settings/General/Repository name
-Ajout du formateur comme collaborateur sur le dépôt. Settings/Collaborators
-.gitignore indique à Git quels fichiers et dossiers ignorer et ne pas les envoyer sur GitHub.
On ne versionne jamais : secrets & mots de passe, les dépendances installées, les fichiers générés automatiquement (`__pycache__`, `*.pyc`), les configurations locales ni les fichiers temporaires ou systèmes.

_1.3 > J'ai choisi l'authentification par clé SSH plutôt que par jeton HTTPS, car elle offre une sécurité plus haute et elle s'intègre nativement dans mon environnement WSL Ubuntu et VS Code. (j'avoue je l'avais déjà fait ...)
cheminement>
-Trouver les infos de ma clé SSH sur UBUNTU <ls -la ~/.ssh>
-Afficher l'empreinte de ma clé publique <cat ~/.ssh/id_ed25519.pub> (Remplacez id_ed25519.pub par le nom de votre clé si elle est différente)
-Vérifier si votre clé SSH fonctionne avec Git <ssh -T git@github.com>
-Si tout est ok on reçoit un message type "Hi username! You've successfully authenticated"
-Vérifier la config de mon dépôt Git local <git remote -v>
-Mettre à jour l'adresse du dépôt distant suite au renommage sur GitHub <git remote set-url origin git@github.com:emericbeaudonnat-svg/exercice-odoo-emeric.git>
Si l'URL commence par https:// : Git utilise mes identifiants classiques.
- Si l'URL commence par git@ : Git utilise ma clé SSH

_1.4 > Le dossier que le conteneur odoo19 peut lire est :
volumes:
- ./addons:/mnt/extra-addons
- Vérifier le docker-compose.yml <cat docker-compose.yml> et relancer les conteneurs si modifié <docker compose up -d>
- Créer le dossier addons et y placer le dépôt sous le nom kerbi_product_extra dans `~/projet/git-odoo-docker/addons/kerbi_product_extra` (ou cloner directement avec <git clone git@github.com:emericbeaudonnat-svg/exercice-odoo-emeric.git kerbi_product_extra>)
- Nettoyer le sous-dossier en double créé par erreur lors du premier test <rm -rf kerbi_product_extra> et vérifier l'arborescence <ls -la>
- Valider la visibilité depuis l'intérieur du conteneur <docker exec odoo19 ls -la /mnt/extra-addons/kerbi_product_extra>

_1.5 > Différence entre les trois zones de Git :
-Le répertoire de travail (Working Directory) : c'est ton dossier visible sur le disque où tu crées, modifies et supprimes tes fichiers concrètement dans VS Code.
-L'index (Staging Area) : c'est une zone tampon de préparation (alimentée par git add) qui liste uniquement les modifications que tu as sélectionnées pour figurer dans le prochain instantané.
-L'historique (Repository / .git) : c'est la base de données permanente (alimentée par git commit) qui enregistre de façon immuable chaque instantané validé avec son auteur, sa date, son message et un identifiant unique (hash).
- Que se passe-t-il si tu modifies un fichier après l'avoir indexé (git add) ?
Git prend une photo du fichier au moment exact du git add. Si tu le modifies ensuite sans refaire git add, le fichier apparaît deux fois dans git status : une version prête à être validée en vert (dans l'index) et une modification plus récente en rouge (dans le répertoire de travail) qui ne sera pas incluse dans le commit tant que tu n'auras pas relancé git add.
- Commandes pour suivre où j'en suis et voir mes modifs :
  - Voir l'état des fichiers (modifiés, indexés, non suivis) <git status>
  - Voir les lignes modifiées non indexées <git diff>, indexées <git diff --staged>, ou par rapport au commit précédent <git diff HEAD~1>
  - Consulter l'historique des commits avec auteur et email <git log -n 2> (ou en résumé <git log --oneline -n 10>)
- Séparation entre README.md (présentation du projet) et JOURNAL.md (suivi des étapes) : déplacement des notes de README.md à JOURNAL.md suivi de <git add README.md JOURNAL.md> (ajout dans l'index Git "Staging Area")
- Validation du commit avec commentaire <git commit -m "ajout JOURNAL.md"> et envoi sur GitHub <git push>

_1.6 > Création d'un fichier .gitignore oublié dans le point 1.2. Je met dedans pour l'instant: __pycache__/ & .env & .vscode (lourdeur dépot, infos sensbibles, fichiers de configuration de l'IDE)
- 