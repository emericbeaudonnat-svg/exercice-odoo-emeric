questions/pas clair:

_ class Carpooling(models.Model): # models.Model ?
_ quand j ajoute le champ "Taken Seat" il ne se met pas à jour dans odoo (module carpooling) Résolue j'ai restart odoo19 une deuxieme fois et mis a niveau le module
_ Pourquoi je ne vois pas mon module sur la page d'acceuil odoo
_ En appuyant sur le nuage (enregistrer) j'ai eu un message oups. The above server error caused the following client error:
RPC_ERROR: Odoo Server Error
    RPC_ERROR
        at makeErrorFromResponse (http://localhost:8089/web/assets/deefbc5/web.assets_web.min.js:3198:165)
        at XMLHttpRequest.<anonymous> (http://localhost:8089/web/assets/deefbc5/web.assets_web.min.js:3205:13)
il fallait restart odoo19 & DB ...        
_ Aprés avoir basculé le bloc <record> depuis carpooling_menus.xml vers carpooling_views.xml error odoo (ne trouve pas "carpool action"),dans __manifest__.py il fallait changer l'ordre 'data' basculer 'views/carpooling_menus.xml' en dessous de 'views/carpooling_views.xml' + faute de frappe (oubli du "s" à "states" dans carpooling.py).
_ * **Erreur :** `View types not defined tree found in act_window action 571`.
* **Cause :** Sur **Odoo 19**, le type de vue `tree` (utilisé dans les anciennes versions du tutoriel) n'existe plus et a été remplacé par `list`. L'action `Find Carpool` avait conservé `tree,form` en base de données.
* **Correction :** Remplacement de `tree,form` par `list,form` dans `<field name="view_mode">` (fichier XML + fiche de l'action dans *Technique → Actions de fenêtre*).
_<t t-name="kanban-box"> s'appel à présent         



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



# Module Odoo 19 — Mémo de création (`carpooling`)

Guide rapide pour recréer un module Odoo de zéro (modèle, droits d'accès, vues, menus et mise à jour Docker) adapté à **Odoo 19**.

---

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

Mettre à niveau le module et recharger le navigateur (`Ctrl + F5`) :
```bash
docker exec odoo19 odoo --no-http -d kerbi_test -u carpooling --stop-after-init && docker restart odoo19
```

---

## 3. Points d'attention Odoo 19 (vs anciens tutoriels)

| Élément | Ancienne syntaxe (Odoo 16/17) | Syntaxe Odoo 19 |
| :--- | :--- | :--- |
| **Vue Liste** | `<tree>` et `view_mode` = `tree,form` | **`<list>`** et `view_mode` = **`list,form`** |
| **Carte Kanban** | `<t t-name="kanban-box">` | **`<t t-name="card">`** dans **`<templates>`** (au pluriel) |
| **Icône menu** | `web_icon="module,static/description/..."` | Séparateur **virgule `,`** obligatoire après le nom du module |


<?xml version="1.0" encoding="utf-8"?> <!-- Déclaration standard du format XML et de l'encodage UTF-8 -->
<odoo> <!-- Balise racine obligatoire pour tout fichier de données Odoo -->

    <!-- ==================== 1. VUE FORMULAIRE (FORM) ==================== -->
    <record id="carpooling_form_view" model="ir.ui.view"> <!-- Enregistre une nouvelle vue dans la table ir.ui.view -->
        <field name="name">carpooling.carpooling.form</field> <!-- Nom technique interne de la vue -->
        <field name="model">carpooling.carpooling</field> <!-- Modèle Python lié à cette vue -->
        <field name="arch" type="xml"> <!-- Contient la structure visuelle de la vue au format XML -->
            <form> <!-- Définit une vue de type formulaire (fiche détaillée) -->
                <h1> Mon super form </h1> <!-- Titre HTML affiché en gros en haut du formulaire -->
                <group> <!-- Conteneur qui aligne les champs en colonnes et affiche leur libellé (label) -->
                    <field name="name" /> <!-- Affiche le champ 'name' avec son libellé -->
                    <field name="taken_seats" /> <!-- Affiche le champ 'taken_seats' avec son libellé -->
                </group>
                <notebook> <!-- Crée un système d'onglets en bas du formulaire -->
                    <page name="details" string="Détails"> <!-- Premier onglet nommé "Détails" -->
                        <group>
                            <field name="departure_time" /> <!-- Champ heure de départ (avec libellé grâce au <group>) -->
                            <field name="departure_date" /> <!-- Champ date de départ (avec libellé grâce au <group>) -->
                        </group>
                    </page>
                    <page name="other_information" string="Autres informations"> <!-- Deuxième onglet nommé "Autres informations" -->
                        <field name="note" /> <!-- Champ 'note' sans <group> : affiche la zone de texte seule sans libellé -->
                    </page>
                </notebook>
            </form>
        </field>
    </record>

    <!-- ==================== 2. VUE LISTE (LIST) ==================== -->
    <record id="carpooling_list_view" model="ir.ui.view"> <!-- Enregistre la vue liste (remplace <tree> sur Odoo 19) -->
        <field name="name">carpooling.carpooling.list</field> <!-- Nom technique de la vue liste -->
        <field name="model">carpooling.carpooling</field>
        <field name="arch" type="xml">
            <list> <!-- Définit un tableau en colonnes (une colonne par <field>) -->
                <field name="name" /> <!-- Première colonne du tableau -->
                <field name="taken_seats" /> <!-- Deuxième colonne du tableau -->
            </list>
        </field>
    </record>

    <!-- ==================== 3. VUE KANBAN (CARTES) ==================== -->
    <record id="carpooling_view_kanban" model="ir.ui.view"> <!-- Enregistre la vue Kanban -->
        <field name="name">carpooling.carpooling.kanban</field> <!-- Nom technique de la vue Kanban -->
        <field name="model">carpooling.carpooling</field>
        <field name="arch" type="xml">
            <kanban> <!-- Définit un affichage sous forme de cartes -->
                <field name="name" /> <!-- Précharge la donnée 'name' pour pouvoir l'utiliser dans le template -->
                <field name="taken_seats" /> <!-- Précharge la donnée 'taken_seats' -->
                <templates> <!-- Conteneur obligatoire des modèles de rendu QWeb -->
                    <t t-name="card"> <!-- Modèle principal d'une carte Kanban (obligatoire sur Odoo 19) -->
                        <div t-attf-class="oe_kanban_global_click"> <!-- Rend toute la carte cliquable pour ouvrir la fiche -->
                            <div class="oe_kanban_content"> <!-- Conteneur interne avec les marges standard d'une carte -->
                                <div> <!-- Bloc HTML pour la première ligne de la carte -->
                                    <strong class="o_kanban_record_title"><span><field name="name"/></span></strong> <!-- Titre en gras de la carte -->
                                </div>
                                <div> <!-- Bloc HTML pour la deuxième ligne de la carte -->
                                    <span class="text-muted o_kanban_record_subtitle"><field name="taken_seats"/></span> <!-- Sous-titre en gris atténué -->
                                </div>
                            </div>
                        </div>
                    </t>
                </templates>
            </kanban>
        </field>
    </record>

    <!-- ==================== 4. ACTION DE FENÊTRE ==================== -->
    <record id="carpool_action" model="ir.actions.act_window"> <!-- Définit l'action déclenchée lorsqu'on clique sur le menu -->
        <field name="name">Find Carpool</field> <!-- Titre affiché en haut de la fenêtre dans Odoo -->
        <field name="res_model">carpooling.carpooling</field> <!-- Modèle dont les enregistrements doivent être chargés -->
        <field name="view_mode">list,form,kanban</field> <!-- Modes d'affichage autorisés et leur ordre (liste par défaut) -->
        <field name="help" type="html"> <!-- Message d'aide affiché quand la base ne contient encore aucun trajet -->
            <p class="o_view_nocontent_smiling_face"> <!-- Affiche l'illustration avec le visage souriant d'Odoo -->
                Create new asset model <!-- Texte d'invitation à créer le premier enregistrement -->
            </p>
        </field>
    </record>

</odoo> <!-- Fermeture obligatoire de la balise racine Odoo -->
