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
  - Résolution du conflit dans VS Code (suppression des marqueurs <<<<<<< / ======= / >>>>>>> et choix du contenu final(a)), puis validation de la fusion (<git add README.md> puis <git commit -m "resolution conflit fusion README">) et nettoyage des branches (<git branch -d test-a test-b>)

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


_2.0 > explorer avant de coder :
- a. Conteneurs actifs et lecture des journaux (logs) :
  - Lister les conteneurs actifs et leurs ports <docker ps> -> deux conteneurs tournent : `odoo19` (ports `127.0.0.1:8089->8069/tcp`, `127.0.0.1:8070->8072/tcp`) et `pg15_shared` (`5432/tcp`)
  - Lire les logs via Compose <docker compose logs --tail=50 odoo19> (ou en direct via Docker <docker logs -f odoo19> et <docker logs -f pg15_shared>)
  - Incident observé : <docker compose logs web> et <docker compose logs pg15_shared> renvoient `no such service` car Compose attend le nom du service défini dans `docker-compose.yml` et non le nom du conteneur affiché par `docker ps`
  -Commande logs coté db rèctifié : <docker compose logs --tail=50 db>
- b. Configuration Odoo et option `addons_path` :
  - Vérifier la configuration dans le conteneur <docker exec odoo19 cat /etc/odoo/odoo.conf> (et en local dans `config/odoo.conf`)
  - Les logs au démarrage indiquent le fichier actif `/etc/odoo/odoo.conf` et les chemins chargés (`addons_path`) : `/usr/lib/python3/dist-packages/odoo/addons`, `/var/lib/odoo/.local/share/Odoo/addons/19.0`, `/usr/lib/python3/dist-packages/addons`
  - Point de vigilance repéré dans les logs : `WARNING odoo.tools.config: option addons_path, invalid addons directory '/mnt/extra-addons', skipped` (il faudra vérifier le montage/chemin du volume dans `docker-compose.yml` et `odoo.conf` avant l'étape 2.3)
- c. Code source d'Odoo et modèle `product.template` :
  - Le code source des modules natifs d'Odoo se trouve dans le conteneur sous `/usr/lib/python3/dist-packages/odoo/addons/`
  - Localiser le fichier définissant `default_code` dans le module `product` <docker exec odoo19 grep -rn "default_code" /usr/lib/python3/dist-packages/odoo/addons/product/models/> -> trouvé dans `/usr/lib/python3/dist-packages/odoo/addons/product/models/product_template.py`
  - Lire la définition du champ <docker exec odoo19 grep -n -A 5 "default_code =" /usr/lib/python3/dist-packages/odoo/addons/product/models/product_template.py> (`default_code = fields.Char('Internal Reference', ...)` sur le modèle `_name = "product.template"`)

_2.1 > une base de données de test :
- Création d'une base dédiée aux tests via le gestionnaire de bases d'Odoo (`http://localhost:8089/web/database/manager`) pour ne jamais expérimenter sur une base existante
- Activation du mode développeur (Paramètres -> Activer le mode développeur)
- Installation de l'application `Inventaire` (ou `Ventes`) pour accéder au menu Produits
- Validation : création d'un produit de test depuis l'interface Odoo
- Vérification préalable des bases dans PostgreSQL <docker exec -it pg15_shared psql -U odoo -l> -> aucune base Odoo présente (`postgres`, `template0`, `template1`)
  - Création de la base `kerbi_test` (en français, pays France) depuis l'écran d'initialisation (`localhost:8089/web/database/selector`), en notant le Master Password affiché
  - Activation du mode développeur (icône de bug visible dans la barre supérieure) et installation de l'application `Inventaire`
  - Création et enregistrement de `Produit Test` (via *Inventaire -> Produits -> Produits -> Nouveau*, puis clic sur l'icône d'enregistrement nuage/flèche) ; le champ `Référence` (libellé français de `default_code`) est bien visible sur la fiche produit

_2.2 > Création du squelette du module kerbi_product_extra sur la branche feature/etape-2-2 :
- __init__.py (point d'entrée Python du module)
- __manifest__.py (métadonnées Odoo 19 et dépendance product)
- models/__init__.py et dossier views/ (arborescence prête pour la suite)

_2.3 > Détection et installation du module kerbi_product_extra sur la base kerbi_test :
- Vérification de la visibilité du module via le montage Docker et l'addons_path d'Odoo
- Redémarrage du conteneur odoo19 et connexion à l'interface sur localhost:8089
- Mise à jour de la liste des applications en mode développeur et suppression du filtre Applications dans la barre de recherche
- Activation/installation de Ker-bi Product Extra (kerbi_product_extra) sans erreur : le module est bien affiché comme installé

_2.4 > Ajout du champ Code de rangement (x_storage_code) sur les produits :
- Création de models/product_template.py pour ajouter le champ texte court x_storage_code sur product.template, puis import dans models/__init__.py
- Redémarrage du conteneur odoo19 et mise à jour du module kerbi_product_extra pour appliquer le changement en base
- Question a (product.template ou product.product) : j'ai pris product.template parce qu'un code de rangement correspond à l'article en général (son emplacement), pas à chaque déclinaison/variante ; product.product, c'est pour les variantes précises qui héritent du modèle principal
- Question b (préfixer le nom technique) : mettre un préfixe (comme x_) évite qu'un autre module ou Odoo lui-même ait déjà un champ avec le même nom et écrase ou fasse planter le truc, et ça permet de repérer tout de suite que c'est un champ maison
- Vérification : le champ x_storage_code (type caractère, bien enregistré) apparaît bien sur product.template dans Odoo et dans la base

_2.5 > Affichage du champ Code de rangement (x_storage_code) sur la fiche produit :
- Travail sur la branche <feature/view-code> pour isoler l'ajout de la vue XML sans toucher à <main>
- Repérage de la vue parente et du champ d'ancrage dans Odoo (mode développeur actif) :
  - Ouverture de `Produit Test` (*Inventaire -> Produits -> Produits -> Produit Test*)
  - Survol du champ `Référence` -> confirmation du nom technique <default_code> sur le modèle <product.template>
  - Clic sur l'icône de bug -> *Modifier la vue : Formulaire* -> récupération de l'ID externe de la vue à hériter : <product.product_template_only_form_view>
- Création de <views/product_template_views.xml> : héritage de <product.product_template_only_form_view> et utilisation de `<xpath expr="//field[@name='default_code']" position="after">` pour afficher <x_storage_code> juste après la référence interne
- Déclaration du fichier XML dans la liste `'data'` de <__manifest__.py> (`'views/product_template_views.xml'`) pour qu'Odoo le charge
- Incidents observés et résolus :
  - Blocage 1 : impossible de retrouver les produits car j'étais resté bloqué dans le menu *Apps* -> retour au menu principal en haut à gauche puis ouverture de *Inventaire -> Produits*
  - Blocage 2 : après avoir cliqué sur *Mettre à niveau* dans *Apps*, le champ n'apparaissait toujours pas (je me suis demandé s'il fallait faire <git add> et <git commit> pour qu'Odoo le voie)
  - Cause et solution : Git ne sert qu'à sauvegarder l'historique (Odoo lit directement les fichiers du disque via le montage Docker), mais Odoo gardait l'ancien <__manifest__.py> en mémoire -> exécution de <docker restart odoo19> pour recharger le manifeste, puis nouveau clic sur *Mettre à niveau* dans *Apps* -> le champ est apparu
- Vérification : saisie d'une valeur dans `Code de rangement` sur `Produit Test`, sauvegarde puis rechargement de la page (<F5>) -> la valeur est bien conservée en base
- Sauvegarde Git : <git add views/product_template_views.xml __manifest__.py JOURNAL.md> puis <git commit -m "feat(views): affichage du code de rangement sur la fiche produit">

_2.6 > Mettre à jour le module en ligne de commande (sans cliquer dans Apps) :
- Création d'une branche dédiée pour isoler cette étape <git switch -c feature/cli-update>
- Modification du libellé du champ `x_storage_code` dans <models/product_template.py> (`string="Code d'emplacement"`) et sauvegarde dans VS Code
- Incidents observés et résolus :
  - Point de vigilance 1 (conflit de ports) : le serveur Odoo principal tourne déjà dans `odoo19` sur les ports `8069` et `8072` -> si on lance une seconde commande `odoo` sans précaution, elle plante avec `Address already in use` -> ajout des options <--stop-after-init> (arrête le processus juste après la mise à jour) et <--no-http> (n'ouvre pas de port web)
  - Blocage 2 (erreur de connexion à PostgreSQL) : l'exécution de <docker exec -it odoo19 odoo -c /etc/odoo/odoo.conf -d kerbi_test -u kerbi_product_extra --stop-after-init --no-http> a planté avec `psycopg2.OperationalError: connection to server on socket "/var/run/postgresql/.s.PGSQL.5432" failed` et `database: default@default:default`
  - Cause et solution : dans Docker, PostgreSQL tourne dans un conteneur séparé (`db` / `pg15_shared`) et les identifiants ne sont pas écrits en dur dans `odoo.conf` (ils passent par des variables d'environnement au démarrage) -> vérification avec <docker exec odoo19 env | grep -E "HOST|USER|PASSWORD|PG"> puis ajout explicite de <--db_host=db --db_port=5432 -r odoo -w odoo> dans la commande
- Commande complète validée : <docker exec -it odoo19 odoo -c /etc/odoo/odoo.conf --db_host=db --db_port=5432 -r odoo -w odoo -d kerbi_test -u kerbi_product_extra --stop-after-init --no-http> suivie de <docker restart odoo19> pour que le serveur web actif recharge le nouveau libellé
- Comparaison CLI vs Interface (*Apps -> Mettre à niveau*) :
  - Interface web : pratique pour un test rapide à la souris, mais plus lent et oblige quand même à faire <docker restart odoo19> dès qu'on touche à un fichier Python
  - Ligne de commande (CLI) : beaucoup plus rapide en développement, automatisable et affiche directement les logs/erreurs dans le terminal
- Vérification : rechargement (<F5>) de `Produit Test` sur `http://localhost:8089` -> le champ affiche bien le nouveau libellé `Code d'emplacement`
- Sauvegarde Git : <git add .> puis <git commit -m "feat(model): mise a jour du libelle du champ en ligne de commande"> et <git push -u origin feature/cli-update>

_2.7 > Casser pour comprendre (provoquer et analyser 4 erreurs classiques dans Odoo) :
- Création de la branche <feature/break-to-learn> directement depuis <feature/cli-update> (sans repasser par <main>, sinon mes fichiers Python et XML auraient disparu)
- Méthode de test utilisée : modification dans VS Code (<Ctrl + S>), déclenchement via <docker restart odoo19> (pour le Python) ou *Apps -> Mettre à niveau* (pour le XML), puis lecture des erreurs avec <docker logs --tail=25 odoo19>
- Erreur 1 — Faute de syntaxe Python dans <models/product_template.py> :
  - Ce que j'ai cassé : suppression de la parenthèse fermante `)` à la fin de `x_storage_code = fields.Char(string="Code d'emplacement"`
  - Incident observé au début : juste après <docker restart odoo19>, aucune erreur n'apparaissait dans les logs car Odoo utilise le chargement différé (*lazy loading* : il ne lit pas le code Python de `kerbi_test` tant que personne n'ouvre une page dans le navigateur) -> il a fallu faire <F5> sur `http://localhost:8089` pour déclencher l'erreur 500
  - Phrase clé dans les logs : `SyntaxError` avec le chemin exact `/mnt/extra-addons/kerbi_product_extra/models/product_template.py` et le numéro de ligne
  - Correction : remise de la parenthèse `)`, sauvegarde, <docker restart odoo19> et <F5> -> le site refonctionne
- Erreur 2 — XML mal formé dans <views/product_template_views.xml> :
  - Ce que j'ai cassé : suppression du `/` final de `<field name="x_storage_code"/>` (balise ouverte jamais fermée)
  - Phrase clé dans les logs (après clic sur *Mettre à niveau*) : `lxml.etree.XMLSyntaxError: Opening and ending tag mismatch` en pointant vers `views/product_template_views.xml`
  - Correction : remise du `/` dans `<field name="x_storage_code"/>`, sauvegarde et nouveau clic sur *Mettre à niveau* -> la mise à jour repasse
- Erreur 3 — XPath introuvable dans <views/product_template_views.xml> :
  - Ce que j'ai cassé : remplacement de `default_code` par `champ_inexistant` dans `<xpath expr="//field[@name='champ_inexistant']" position="after">`
  - Phrase clé dans les logs : le XML est bien écrit, mais Odoo bloque avec `Element '<xpath ...>' cannot be located in parent view` (il ne trouve pas ce champ dans la vue parente)
  - Correction : remise de `default_code`, sauvegarde et clic sur *Mettre à niveau* -> retour à la normale
- Erreur 4 — Dépendance manquante dans <__manifest__.py> :
  - Ce que j'ai cassé : remplacement temporaire de `ref="product.product_template_only_form_view"` par `ref="sale.view_order_form"` sur la ligne 6 de <views/product_template_views.xml> sans déclarer `'sale'` dans `'depends'`
  - Incident observé au premier essai : une petite faute de guillemets sur la ligne 6 a d'abord déclenché `lxml.etree.XMLSyntaxError: attributes construct error, line 6` (Odoo vérifie toujours la syntaxe XML avant de chercher les IDs) -> après correction des guillemets, le vrai test a bien déclenché l'erreur attendue
  - Phrase clé dans les logs : `ValueError: External ID not found in the system: sale.view_order_form` (encapsulée dans `odoo.tools.convert.ParseError: while parsing .../product_template_views.xml:3`) car Odoo ne connaît pas cette vue sans la dépendance `sale`
  - Correction : remise de `ref="product.product_template_only_form_view"`, sauvegarde et clic sur *Mettre à niveau*
- Vérification finale : ouverture de `Produit Test` sur `http://localhost:8089` -> le champ `Code d'emplacement` est toujours affiché et fonctionnel
- Sauvegarde Git : <git add .> puis <git commit -m "docs(journal): tests et analyse des 4 erreurs classiques Odoo (etape 2.7)"> et <git push -u origin feature/break-to-learn>
