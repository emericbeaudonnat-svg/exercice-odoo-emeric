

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
