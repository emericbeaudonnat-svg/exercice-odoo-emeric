**à chaque mofif dans mon journal il faut dabord indexer (staging area) <git add JOURNAL.md> puis valider dans l'historique Git <git commit -m "message court"> et si je veut que la modif soit éffective sur GitHub <git push>

_1.1 > 

_1.2 > -Ajout de mon prénom sur mon dépôt. Settings/General/Repository name
-.gitignore indique à Git quels fichiers et dossiers ignorer et ne pas les envoyer sur GitHub.
On ne versionne jamais: secrets & mots de passes les dépendances installées, les fichiers générés automatiquement, les configurations locales ni les fichiers temporaires ou systèmes. 

_1.3 > J'ai choisi l'authentification par clé SSH plutôt que par jeton HTTPS, car elle offre une sécurité plus haute et elle s'intègre nativement dans mon environnement WSL Ubuntu et VS Code.(j'avoue je l'avais déja fait ...)
cheminement>
-Trouver les infos de ma clé SSH sur UBUNTU <ls -la ~/.ssh>
-Afficher l'empreint de ma clé publique <cat ~/.ssh/id_ed25519.pub> ( Remplacez d_ed25519.pub par le nom de votre clé si elle est différente)
-Vérifier si votre clé SSH fonctionne avec Git <ssh -T git@github.com>
-Si tout est ok on recois un message type "Hi username! You've successfully authenticated"
-Vérifier la config de mon dépot Git local <git remote -v>
Si l'URL commence par https:// : Git utilise mes identifiants classiques.
• Si l'URL commence par git@ : Git utilise ma clé SSH

_1.4 > Le dossier que le conteneur odoo19 peut lire est :
volumes:
  - ./test-repo:/mnt/extra-addons
- Vérifier le docker-compose.yml <cat docker-compose.yml>
- Se placer dans le dossier monté <cd ~/projet/git-odoo-docker/test-repo>
- Cloner le dépôt distant en le renommant kerbi_product_extra <git clone git@github.com:emericbeaudonnat-svg/exercice-odoo-emeric.git kerbi_product_extra>
- Valider la visibilité depuis l'intérieur du conteneur <docker exec odoo19 ls -la /mnt/extra-addons/kerbi_product_extra>

_1.5 > Différence entre les trois zones de Git :
-Le répertoire de travail (Working Directory) : c'est ton dossier visible sur le disque où tu crées, modifies et supprimes tes fichiers concrètement dans VS Code.
-L'index (Staging Area) : c'est une zone tampon de préparation (alimentée par git add) qui liste uniquement les modifications que tu as sélectionnées pour figurer dans le prochain instantané.
-L'historique (Repository / .git) : c'est la base de données permanente (alimentée par git commit) qui enregistre de façon immuable chaque instantané validé avec son auteur, sa date, son message et un identifiant unique (hash).
- Que se passe-t-il si tu modifies un fichier après l'avoir indexé (git add) ?
Git prend une photo du fichier au moment exact du git add. Si tu le modifies ensuite sans refaire git add, le fichier apparaît deux fois dans git status : une version prête à être validée en vert (dans l'index) et une modification plus récente en rouge (dans le répertoire de travail) qui ne sera pas incluse dans le commit tant que tu n'auras pas relancé git add.
- Déplacement des notes de README.md à JOURNAL.md suivi de <git add README.md JOURNAL.md> (ajout dans l'index Git "Staging Area")
- Validation du commit avec commentaire <git commit -m "ajout JOURNAL.md"> et envoi sur GitHub <git push>
