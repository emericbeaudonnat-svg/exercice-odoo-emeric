

      Notes:

_<field name="res_model">carpooling.carpooling</field> = nom du model dans models/capooling.py

_Création du menu (icone) de l'application et ses sous-menus:
<menuitem
        id="root_menu"       <!-- id unique à chaque menu pour éviter les écrasement
        name="Carpooling"/>  <!-- nom donné au module

<menuitem
        id="carpooling_menu"
        name="Carpools and Poolers"
        parent="carpooling.root_menu"  <!-- enfants du menu root_menu (sous-dossiers)
        action="carpool_action"
        sequence="10"/>                <!- ordre d'affichage
_Ajout icone sur le nouveau module:
<menuitem
        id="root_menu"
        name="Carpooling"
        web_icon="carpooling,static/description/car-8316057_640.png"/>


## 1. Structure des fichiers

```text
carpooling/
├── __init__.py                  # from . import models
├── __manifest__.py              # Métadonnées + liste des fichiers chargés ('data')
├── models/
│   ├── __init__.py              # from . import carpooling
│   └── carpooling.py            # Définition du modèle et des champs
├── security/
│   └── ir.model.access.csv      # Droits d'accès (indispensable pour afficher les menus)
├── static/description/
│   └── icon.png                 # Icône du module et du menu principal
└── views/
    ├── carpooling_views.xml     # Vues (form, list, kanban) + Action (ir.actions.act_window)
    └── carpooling_menus.xml     # Menus (<menuitem>)
```

---

## 2. Les 5 étapes de création

### 1. Modèle et champs (`models/carpooling.py`)
* Hériter de `models.Model` et définir `_name = 'carpooling.carpooling'` (crée la table `carpooling_carpooling` dans PostgreSQL).
* Types de champs courants : `fields.Char()` (texte court), `fields.Text()` (multiligne), `fields.Integer()` (entier), `fields.Float()` (décimal), `fields.Date()` (date), `fields.Boolean()` (case à cocher), `fields.Selection(selection=[...], default='...')`.
* Toujours importer le fichier dans `models/__init__.py` et `models` dans le `__init__.py` racine.

### 2. Sécurité (`security/ir.model.access.csv`)
Sans règle d'accès, Odoo masque automatiquement le menu de l'application.
```csv
id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
access_carpooling,access_carpooling,model_carpooling_carpooling,,1,1,1,1
```

### 3. Vues et Action (`views/carpooling_views.xml`)
* **Formulaire (`<form>`) :** utiliser `<group>` pour afficher label + valeur côte à côte, et `<notebook>` / `<page>` pour les onglets.
* **Liste (`<list>`) :** remplace `<tree>` depuis Odoo 18/19.
* **Kanban (`<kanban>`) :** déclarer les champs utilisés puis le bloc `<templates><t t-name="card">...</t></templates>`.
* **Action (`ir.actions.act_window`) :** relier le modèle via `res_model` et lister les modes dans `<field name="view_mode">list,form,kanban</field>`.

### 4. Menus (`views/carpooling_menus.xml`)
* **Menu racine (sans `parent`) :** s'affiche sur l'écran d'accueil. Utiliser une **virgule** pour l'icône : `web_icon="carpooling,static/description/icon.png"`.
* **Sous-menus (avec `parent`) :** s'affichent dans la barre supérieure, triés par `sequence` croissante (plus petit = plus à gauche).

### 5. Déclaration et mise à jour (`__manifest__.py` + Docker)
Charger les fichiers dans l'ordre **sécurité → vues/actions → menus** dans `'data'` :
```python
'data': [
    'security/ir.model.access.csv',
    'views/carpooling_views.xml',
    'views/carpooling_menus.xml',
],
```

## 3. Points d'attention Odoo 19 (vs anciens tutoriels)

| Élément | Ancienne syntaxe (Odoo 16/17) | Syntaxe Odoo 19 |
| :--- | :--- | :--- |
| **Vue Liste** | `<tree>` et `view_mode` = `tree,form` | **`<list>`** et `view_mode` = **`list,form`** |
| **Carte Kanban** | `<t t-name="kanban-box">` | **`<t t-name="card">`** dans **`<templates>`** (au pluriel) |
| **Icône menu** | `web_icon="module,static/description/..."` | Séparateur **virgule `,`** obligatoire après le nom du module |

______________________________________________________________________________________________

## Exemple de mise en page views.xml


<?xml version="1.0" encoding="utf-8"?>
<odoo>
    <record id="carpooling_form_view" model="ir.ui.view">
        <field name="name">carpooling.carpooling.form</field>
        <field name="model">carpooling.carpooling</field>
        <field name="arch" type="xml">
            <form>
                <h1> Mon super form </h1>
                <group>
                    <field name="name" />
                    <field name="taken_seats" />
                    <field name="company_currency" invisible="1" />
                    <field name="amount_per_km" options="{'currency_field': 'company_currency'}" />
                    <field name="image" />
                    <field name="car_id" />
                </group>
                <notebook>
                    <page name="details" string="Détails">
                        <group>
                            <field name="departure_time" />
                            <field name="departure_date" />
                        </group>
                    </page>        
                    <page name="other_information" string="Autres informations">
                        <field name="note" />
                        <field name="resume" />
                    </page>
                </notebook>
            </form>
        </field>
    </record>
    
    <record id="carpooling_list_view" model="ir.ui.view">
        <field name="name">carpooling.carpooling.list</field>
        <field name="model">carpooling.carpooling</field>
        <field name="arch" type="xml">
            <list>
                <field name="name" />
                <field name="taken_seats" />           
            </list>
        </field>
    </record>

    <record id="carpooling_view_kanban" model="ir.ui.view">
        <field name="name">carpooling.carpooling.kanban</field>
        <field name="model">carpooling.carpooling</field>
        <field name="arch" type="xml">
            <kanban>
                <field name="name" />
                <field name="taken_seats" />
                <templates>
                    <t t-name="card">
                        <div t-attf-class="oe_kanban_global_click">
                            <div class="oe_kanban_content">
                                <div>
                                    <strong class="o_kanban_record_title"><span><field name="name"/></span></strong>
                                </div>
                                <div>
                                    <span class="text-muted o_kanban_record_subtitle"><field name="taken_seats"/></span>
                                </div>
                            </div>
                        </div>
                    </t>
                </templates>
                           
            </kanban>
        </field>
    </record>



    <record id="carpool_action" model="ir.actions.act_window">   <!-- ajout d'une vue style kanban -->
        <field name="name">Find Carpool</field>
        <field name="res_model">carpooling.carpooling</field>
        <field name="view_mode">list,form,kanban</field>
        <field name="help" type="html">
                <p class="o_view_nocontent_smiling_face">
                    Create new asset model
                </p>
        </field>
    </record>

    <record model="ir.actions.act_url" id="action_nalios_site">   <!-- commande action pour inserer un lien url -->
            <field name="name">Nalios</field>
            <field name="url">http://www.nalios.com/</field>
    </record>

    <record model="ir.actions.server" id="action_increment_departure_time">   <!-- commande action pour pouvoir rajouter une heure -->
            <field name="name">Add 1 hour for departure</field>
            <field name="model_id" ref="model_carpooling_carpooling" />
            <field name="binding_model_id" ref="model_carpooling_carpooling" />
            <field name="state">code</field>
            <field name="code">
if records:
    records.increment_departure_time()
            </field>
    </record>                            
</odoo>


## Mémo : Ajouter un nouveau modèle relationnel (`car.car`, `tag.tag`, etc.)

Lorsqu'on crée un nouveau fichier de modèle dans `models/` (comme `car_car.py` pour un champ `Many2one`), trois étapes obligatoires ne sont pas montrées dans la vidéo :

1. **Importer le fichier dans `models/__init__.py` :**
   ```python
   from . import carpooling
   from . import car_car
   ```
   *Pourquoi :* Sans cet import, Python ignore le fichier `car_car.py`, Odoo ne crée pas la table `car_car` en base de données et le module plante en `Internal Server Error (500)` dès qu'un champ pointe vers ce modèle.

2. **Ajouter les droits d'accès dans `security/ir.model.access.csv` :**
   ```csv
   id,name,model_id:id,group_id:id,perm_read,perm_write,perm_create,perm_unlink
   carpooling.access_carpooling_carpooling,access_carpooling_carpooling,carpooling.model_carpooling_carpooling,base.group_user,1,1,1,1
   access_car_car,access_car_car,model_car_car,base.group_user,1,1,1,1
   ```
   *Pourquoi :* Tout nouveau modèle créé dans Odoo est verrouillé par défaut. Sans sa ligne dédiée (`model_car_car`), il est impossible d'afficher ou de créer des enregistrements dans la liste déroulante `Many2one`.
   *Attention :* Garder **une seule ligne d'en-tête** tout en haut du fichier CSV et aucune ligne vide entre les règles.

3. **Sauvegarder (`Ctrl + K` puis `S`) et redémarrer Odoo :**
   ```bash
   docker exec odoo19 odoo --no-http -d kerbi_test -u carpooling --stop-after-init && docker restart odoo19
   ```
   *Pourquoi :* Toute modification ou création d'un fichier Python (`.py`) nécessite un redémarrage complet du conteneur Docker pour être chargée en mémoire, suivi d'un `Ctrl + F5` dans le navigateur.

## Mémo Odoo 19 — Champs avancés et relationnels (`#11`)

Résumé de la vidéo **Odoo Tuto Développement #11 : Champs avancés** (http://www.youtube.com/watch?v=C_ZWx1gAAts) pour savoir déclarer et afficher chaque type de champ avancé dans un module Odoo 19.

---

### 1. Champs utilitaires (Monétaire, HTML, Image)

* **Monétaire (`fields.Monetary`) :** fonctionne comme un `Float`, mais affiche la devise. Nécessite un champ `Many2one` vers `res.currency` (invisible dans la vue).
  ```python
  company_currency = fields.Many2one('res.currency', string="Currency", compute="_compute_company_currency")
  amount_per_km = fields.Monetary(string="Amount per km", currency_field="company_currency")

  def _compute_company_currency(self):
      for rec in self:
          rec.company_currency = self.env.company.currency_id.id
  ```
  ```xml
  <field name="company_currency" invisible="1"/>
  <field name="amount_per_km" options="{'currency_field': 'company_currency'}"/>
  ```

* **HTML (`fields.Html`) :** texte enrichi avec éditeur intégré (titres, tableaux, mise en forme).
  ```python
  resume = fields.Html(string="Resume")
  ```

* **Binaire / Image (`fields.Binary`) :** permet d'envoyer un fichier (PDF, PNG, JPEG). Ajouter `widget="image"` dans le XML pour afficher l'aperçu photo au lieu du bouton de téléchargement.
  ```python
  image = fields.Binary(string="Image")
  ```
  ```xml
  <field name="image" widget="image"/>
  ```

---

### 2. Champs relationnels (à partir de `[00:05:00]`)

| Champ | Usage concret | Syntaxe Python | Particularité |
| :--- | :--- | :--- | :--- |
| **`Many2one`** | 1 trajet → 1 voiture (`car.car`) | `car_id = fields.Many2one('car.car', string="Car")` | Liste déroulante vers un autre modèle. |
| **`One2many`** | 1 voiture → plusieurs trajets | `carpooling_ids = fields.One2many('carpooling.carpooling', 'car_id', string="Carpoolings")` | **Exige** le `Many2one` inverse (`car_id`) sur l'autre modèle. |
| **`Many2many`** | Plusieurs trajets ↔ plusieurs tags | `tag_ids = fields.Many2many('tag.tag', string="Tags")` | Un même tag peut être partagé entre plusieurs trajets. |

* **Astuce vue XML pour `Many2many` :** ajouter le widget `many2many_tags` pour afficher de vraies étiquettes cliquables plutôt qu'un tableau :
  ```xml
  <field name="tag_ids" widget="many2many_tags"/>
  ```
* **Rappel obligatoire :** pour chaque nouveau modèle créé (`car.car`, `tag.tag`), penser à l'importer dans `models/__init__.py` et à lui donner des droits d'accès dans `security/ir.model.access.csv` avant de redémarrer Docker.

---

### 3. Champs calculés (`compute`) et liés (`related`)

* **Champ calculé (`compute`) :** valeur calculée automatiquement par une méthode Python (non modifiable par l'utilisateur). **Toujours boucler avec `for rec in self:`** pour éviter les erreurs sur plusieurs enregistrements.
  ```python
  kilometers = fields.Float(string="Kilometers")
  cost = fields.Monetary(string="Cost", currency_field="company_currency", compute="_compute_cost")

  def _compute_cost(self):
      for rec in self:
          rec.cost = rec.amount_per_km * rec.kilometers
  ```

* **Champ lié (`related`) :** affiche directement un champ provenant d'un autre modèle via un `Many2one` (ex. afficher la marque de la voiture sur le trajet).
  ```python
  # Dans carpooling.carpooling (si car.car possède un champ 'brand')
  brand = fields.Char(string="Brand", related="car_id.brand")
  ```
  * *En lecture seule par défaut.* Si on ajoute `readonly=False`, modifier le champ sur le trajet modifiera aussi la fiche de la voiture d'origine.

---

### 4. Commandes de mise à jour (Docker / Odoo 19)

Après toute modification dans un fichier Python (`.py`) :
```bash
docker exec odoo19 odoo --no-http -d kerbi_test -u carpooling --stop-after-init && docker restart odoo19
```
Puis recharger le navigateur avec `Ctrl + F5`.

## Mémo Architecture — Dépendances entre fichiers & Rôle des commandes

Ce guide résume **quel fichier dépend de quel autre** et **quelle commande lancer** selon ce que tu viens de modifier dans `addons/carpooling/`.

---

### 1. Si je modifie X, que dois-je mettre à jour ailleurs ?

| Ce que je fais / modifie | Fichiers impactés à mettre à jour | Action obligatoire ensuite |
| :--- | :--- | :--- |
| **Créer un nouveau fichier modèle** (ex. `models/tag_tag.py`) | 1. `models/__init__.py` → ajouter `from . import tag_tag`<br>2. `security/ir.model.access.csv` → ajouter les droits `access_tag_tag` (`model_tag_tag`) | Mettre à jour `-u carpooling` + `docker restart odoo19` + `Ctrl + F5` |
| **Ajouter ou renommer un champ dans un `.py`** (ex. `tag_ids`, `resume`) | `views/carpooling_views.xml` → utiliser le **même nom exact** (sensible à la casse) | Mettre à jour `-u carpooling` + `docker restart odoo19` + `Ctrl + F5` |
| **Ajouter un `One2many` sur le modèle B** (ex. `car.car`) | Le modèle A (`carpooling.py`) doit obligatoirement avoir le **`Many2one` inverse** (`car_id`) | Mettre à jour `-u carpooling` + `docker restart odoo19` |
| **Créer un nouveau fichier XML de vue ou de menu** | `__manifest__.py` → ajouter le chemin dans la liste `'data': [...]` | Mettre à jour `-u carpooling` + `docker restart odoo19` |
| **Modifier uniquement un fichier XML** (vue, widget, libellé, icône) | Aucun autre fichier (sauf si tu appelles un nouveau champ absent du `.py`) | Mettre à jour `-u carpooling` + `Ctrl + F5` |
| **Modifier `security/ir.model.access.csv`** | Vérifier qu'il n'y a **qu'un seul en-tête** en ligne 1 et que le modèle existe bien dans `models/` | Mettre à jour `-u carpooling` + `docker restart odoo19` |
| **Modifier `__manifest__.py`** | Vérifier la syntaxe (virgules, guillemets, ordre de chargement dans `'data'`) | Mettre à jour `-u carpooling` + `docker restart odoo19` |

> **Règle d'or d'Odoo :** le code **Python (`.py`)** définit la structure en base de données. Le **XML** et le **CSV** s'appuient dessus. Si un nom diffère d'une majuscule (`Resume` vs `resume`, `one2many` vs `One2many`), le module plante au chargement.

---

### 2. Rôle de chaque fichier clé du module

* `__init__.py` *(racine du module)* : point d'entrée du module, importe le dossier `models` (`from . import models`).
* `__manifest__.py` : carte d'identité du module (nom, version, dépendances `'depends'`, et liste des fichiers XML/CSV à charger dans `'data'`).
* `models/__init__.py` : liste tous les fichiers Python du dossier `models/` qu'Odoo doit charger au démarrage.
* `models/*.py` : déclarent les tables PostgreSQL (`_name`), leurs colonnes (`fields.*`) et leur logique métier (méthodes `def`).
* `security/ir.model.access.csv` : ouvre les droits (`read`, `write`, `create`, `unlink`) sur chaque modèle. Sans ligne ici, un nouveau modèle est inaccessible.
* `views/carpooling_views.xml` : définit l'affichage des données (`<form>`, `<list>`, `<kanban>`) et les actions (`ir.actions.act_window`).
* `views/carpooling_menus.xml` : crée les menus et sous-menus dans la barre Odoo et les relie aux actions XML.
* `docker-compose.yml` *(à la racine `git-odoo-docker/`)* : décrit les conteneurs (`odoo19` et `pg15_shared`), leurs ports (`8089`), volumes et réseau Docker.

---

### 3. Rôle des commandes (Docker, Odoo et Git)

#### Docker & Odoo *(à lancer depuis `~/projet/git-odoo-docker`)*
* **`docker compose up -d`**
  Démarre en arrière-plan (`-d`) les conteneurs `odoo19` et `pg15_shared` définis dans `docker-compose.yml`.
* **`docker restart odoo19`**
  Redémarre uniquement le serveur Odoo pour recharger les fichiers Python (`.py`) modifiés en mémoire. *(Ne suffit pas à créer de nouvelles tables ou mettre à jour le XML.)*
* **`docker exec odoo19 odoo --no-http --db_host=pg15_shared --db_port=5432 --db_user=odoo --db_password=odoo -d kerbi_test -u carpooling --stop-after-init && docker restart odoo19`**
  La commande complète à retenir. Décomposition :
  * `docker exec odoo19 odoo` : exécute Odoo à l'intérieur du conteneur.
  * `--no-http` : évite un conflit sur le port `8089` pendant qu'Odoo tourne déjà.
  * `--db_host=pg15_shared --db_port=5432 --db_user=odoo --db_password=odoo` : indique comment joindre le conteneur PostgreSQL.
  * `-d kerbi_test` : cible la base de données `kerbi_test`.
  * `-u carpooling` : met à jour le module (tables SQL, fichiers XML et CSV).
  * `--stop-after-init` : arrête cette commande temporaire dès que la mise à jour est finie.
  * `&& docker restart odoo19` : si la mise à jour réussit, redémarre le vrai serveur Odoo pour prendre en compte les changements.
* **`docker logs odoo19 --tail 40`**
  Affiche les 40 dernières lignes du journal d'Odoo pour repérer l'erreur exacte (ex. `AttributeError`, `ParseError`, `KeyError`) en cas de page blanche ou d'erreur `500` / `ERR_TOO_MANY_REDIRECTS`.

#### Git *(à lancer obligatoirement depuis `~/projet/git-odoo-docker/addons`)*
* **`cd addons`** : entre dans le dossier où se trouve le fichier caché `.git` (sinon Git renvoie `not a git repository`).
* **`git branch`** : vérifie sur quelle branche tu travailles (ex. `feature/carpooling`).
* **`git status`** : montre quels fichiers sont modifiés, ajoutés ou non suivis avant de sauvegarder.
* **`git add .`** : prépare tous les fichiers modifiés dans la zone d'attente (staging).
* **`git commit -m "message"`** : enregistre localement un point de sauvegarde nommé.
* **`git push`** : envoie tes commits sur GitHub sur la branche active.

---

### 4. Ordre réflexe quand quelque chose plante

1. **Enregistrer tous les fichiers** dans VS Code (`Ctrl + K` puis `S`).
2. **Lancer la commande de mise à jour complète** (`docker exec ... -u carpooling ... && docker restart odoo19`).
3. **Lire la dernière erreur** dans le terminal (souvent le nom exact du champ ou la ligne fautive).
4. **Recharger le navigateur** avec `Ctrl + F5` (ou tester en navigation privée en cas de boucle de cookies).
