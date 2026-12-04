**à chaque modif dans mon journal il faut d'abord indexer (staging area) <git add JOURNAL.md> puis valider dans l'historique Git <git commit -m "message court"> et si je veux que la modif soit effective sur GitHub <git push>

_MEMO COMMANDES >

- Navigation & fichiers (Ubuntu) :
  - <pwd> : affiche le chemin complet du dossier actuel
  - <cd ~/projet/git-odoo-docker/addons/kerbi_product_extra> : change de dossier (<cd ..> pour remonter d'un cran)
  - <ls -la> : liste tous les fichiers et dossiers y compris les cachés (.git, .gitignore)
  - <t> (ou <tree>) : affiche l'arborescence visuelle des dossiers et fichiers
  - <mkdir -p addons> : crée un dossier (et ses dossiers parents si besoin)
  - <mv source destination> : déplace ou renomme un fichier ou un dossier
  - <cp source destination> : copie un fichier d'un endroit à un autre
  - <rm -rf nom_dossier> : supprime définitivement un dossier et tout son contenu
  - <cat docker-compose.yml> : affiche tout le contenu d'un fichier (<head -n 10 JOURNAL.md> pour les 10 premières lignes)
  - <nano docker-compose.yml> : ouvre l'éditeur dans le terminal (Ctrl+O sauvegarder, Ctrl+X quitter)
  - <code .> : ouvre le dossier actuel dans VS Code
  - <find ~ -maxdepth 4 -name "test-repo" -type d> : cherche un dossier précis dans mon répertoire perso

- SSH (GitHub) :
  - <ls -la ~/.ssh> : vérifie mes clés SSH présentes sur Ubuntu
  - <cat ~/.ssh/id_ed25519.pub> : affiche ma clé publique à copier sur GitHub
  - <ssh -T git@github.com> : teste la connexion SSH avec GitHub

- Docker & Odoo 19 :
  - <docker compose up -d> : démarre ou recharge les conteneurs en arrière-plan
  - <docker ps> : liste les conteneurs actifs et leurs ports
  - <docker logs -f odoo19> : affiche les logs d'Odoo en direct (Ctrl+C pour quitter)
  - <docker exec odoo19 ls -la /mnt/extra-addons/kerbi_product_extra> : vérifie que le conteneur voit bien mon module

- Git (config, zones & historique) :
  - <git config --list> : affiche ma config Git (nom, email)
  - <git remote -v> : vérifie l'URL du dépôt distant
  - <git remote set-url origin git@github.com:emericbeaudonnat-svg/exercice-odoo-emeric.git> : modifie l'URL du dépôt distant
  - <git clone git@github.com:emericbeaudonnat-svg/exercice-odoo-emeric.git kerbi_product_extra> : clone un dépôt en le renommant
  - <git status> : affiche l'état des fichiers (rouge = modifié, vert = indexé)
  - <git diff> : affiche les lignes modifiées non indexées (<git diff --staged> si indexées, <git diff HEAD~1> par rapport au commit précédent)
  - <git add JOURNAL.md> : ajoute un fichier dans l'index (Staging Area) (<git add .> pour tout ajouter)
  - <git commit -m "message court"> : valide l'instantané dans l'historique local
  - <git log -n 2> : consulte l'historique détaillé des 2 derniers commits (<git log --oneline -n 10> en résumé)

- Git (GitHub & branches) :
  - <git push> : envoie mes commits locaux sur GitHub
  - <git branch -a> : liste toutes les branches locales et distantes
  - <git switch -c feature/readme> : crée une branche et bascule directement dessus
  - <git push -u origin feature/readme> : publie une nouvelle branche locale sur GitHub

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
-Vérifier l'état Git et la liaison distante <git status && git remote -v && git log -n 3 --oneline>
-Vérifier la visibilité côté Odoo 19 et l'état des conteneurs <docker ps && docker exec odoo19 ls -la /mnt/extra-addons/kerbi_product_extra>
(Verification: Les deux conteneurs apparaissent en Up et ls -la liste .gitignore, JOURNAL.md, README.md et .git)

_1.7 > branches :
- a. Lister les branches locales et distantes : <git branch -a>
- b. Créer une branche <git branch "nom-de-la-branche"> ; dans mon cas <git switch -c feature/readme> pour créer et basculer directement sur la branche
- c. Modifier <README.md> (me présenter en 3 lignes) et commiter (rédaction dans VS Code puis <git add README.md> et <git commit -m "description modif"> dans le terminal)
- d. Exécution de <git push> -> message d'erreur "fatal" car la branche n'existe pas encore sur GitHub
  - <upstream> est le lien de suivi permanent entre ma branche locale et sa branche distante sur GitHub
  - Commande pour créer la branche sur GitHub et lier les deux : <git push -u origin feature/readme> -> push OK
- e. Vérification en revenant sur <main> (<git switch main>) puis sur <feature/readme> (<git switch feature/readme>) : les modifs ne sont visibles que sur la branche où elles ont été commitées, car chaque branche pointe vers son propre historique de commits (tant qu'on n'a pas fusionné <feature/readme> dans <main>, le dossier de travail affiche uniquement l'état de la branche active)

_1.8 > Pull Request: description de PR utile (quoi, pourquoi, comment tester):
- <QUOI> : ajout d'une présentation en 3 lignes dans <README.md> sur la branche <feature/readme>
- <POURQUOI> : respecter l'étape 1.7c de l'exercice tout en isolant la modification de la branche <main>
- <Comment tester> :
  - Vérifier la branche active avec <git branch> (<* feature/readme>)
  - Consulter les lignes ajoutées dans <README.md> ou via <git diff main..feature/readme>
  - Revenir sur <main> avec <git switch main> et vérifier que la présentation n'y est pas encore avant fusion

- types de fusion: 
- <Merge Commit> : crée un nouveau commit spécial reliant les deux branches (historique parallèle conservé)
  - (+) Préserve l'historique complet et réel + contexte intact (début/fin de branche visibles)
  - (-) Historique vite illisible ("plat de nouilles") + multiplie les petits commits inutiles ("fix typo")

- <Squash> : combine tous les commits de la branche en un seul commit unique ajouté sur la branche cible
  - (+) Historique de main extrêmement propre + facile à annuler (<git revert>)
  - (-) Perte du détail chronologique des étapes + perd les auteurs d'origine si plusieurs devs

- <Rebase> : déplace la base de la branche pour rejouer ses commits un par un tout en haut de la branche cible
  - (+) Historique parfaitement linéaire (une seule ligne droite) + aucun commit de fusion parasite
  - (-) Réécrit l'historique (interdit sur les branches partagées) + conflits à régler commit par commit

_1.9 > provoquer des accidents (volontairement) :
- 1. Conflit :
  - Création de deux branches (<test-a> et <test-b>) qui modifient chacune la même dernière ligne de <README.md>
  - Retour sur <main> (<git switch main>), fusion de la première branche (<git merge test-a> -> OK), puis fusion de la seconde (<git merge test-b> -> déclenche CONFLICT in README.md)
  - Résolution du conflit dans VS Code (suppression des marqueurs <<<<<<< / ======= / >>>>>>> et choix du contenu final), puis validation de la fusion (<git add README.md> puis <git commit -m "fix: resolution conflit fusion README">) et nettoyage des branches (<git branch -d test-a test-b>)

- 2. Mauvaise branche :
  - Commit effectué par erreur directement sur <main> au lieu d'une branche dédiée
  - Création d'une nouvelle branche à cet endroit exact pour sauvegarder le commit (<git branch feature/sauvetage>), annulation du commit sur <main> (<git reset --hard HEAD~1>), puis bascule sur la nouvelle branche (<git switch feature/sauvetage>) où le travail est intact

- 3. Message raté :
  - Correction du message du dernier commit local avant un push avec <git commit --amend -m "nouveau message propre">
  - Pourquoi on évite <--amend> après un <git push> : cela réécrit l'historique en créant un nouveau commit avec un identifiant (hash) différent, ce qui fait diverger le dépôt local et GitHub (obligeant à forcer avec <--force> et risquant de casser le travail des collègues)

- Bonus :
  - Mettre du travail en cours de côté sans commiter : <git stash> (pour ranger) et <git stash pop> (pour le récupérer)
  - Afficher l'historique sous forme de graphe : <git log --oneline --graph --all>
  - Annuler un commit déjà poussé proprement sans réécrire l'historique : <git revert HEAD>

